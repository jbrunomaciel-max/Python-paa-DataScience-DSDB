"""S&M Analytics — Dashboard de máquinas industriais (Aula 05)."""
from io import BytesIO
import pandas as pd
import streamlit as st

from atividade_01_dados import ARQUIVO_PADRAO, carregar_dados, VARIAVEIS
from atividade_02_indicadores import calcular_indicadores
from atividade_03_graficos import (
    grafico_status, grafico_producao_turno, grafico_turno_status,
    grafico_dispersao_status, grafico_dispersao_cluster, grafico_cluster_status,
)
from atividade_04_kmeans import aplicar_kmeans, perfil_clusters
from atividade_05_analise import comparar_k, analisar_perfil

st.set_page_config(page_title="S&M Analytics | Máquinas industriais", layout="wide")


def numero(valor, casas=0):
    """Formatação numérica brasileira somente para exibição."""
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


@st.cache_data(show_spinner=False)
def ler_base(conteudo):
    return carregar_dados(BytesIO(conteudo))


@st.cache_data(show_spinner=False)
def treinar(df, k):
    return aplicar_kmeans(df, k)


@st.cache_data(show_spinner=False)
def comparar(df):
    return comparar_k(df)


# Barra lateral: entrada de dados e parâmetro do algoritmo.
st.sidebar.header("Configuração da análise")
arquivo = st.sidebar.file_uploader("Carregue a base de máquinas (CSV)", type=["csv"])
nome_arquivo = arquivo.name if arquivo is not None else ARQUIVO_PADRAO.name
try:
    conteudo = arquivo.getvalue() if arquivo is not None else ARQUIVO_PADRAO.read_bytes()
    df = ler_base(conteudo)
except (ValueError, OSError, UnicodeError, pd.errors.ParserError) as erro:
    st.error(f"Não foi possível carregar a base: {erro}")
    st.stop()

st.sidebar.success("Base carregada com sucesso")
st.sidebar.caption(f"Arquivo: {nome_arquivo}")
st.sidebar.caption(f"{len(df)} registros · {len(df.columns)} colunas")
st.sidebar.divider()
k = st.sidebar.slider("Número de clusters (K)", min_value=2, max_value=6, value=3, step=1)
st.sidebar.caption("Variáveis de treino: produção, vibração, corrente e temperatura.")
st.sidebar.caption("Status é utilizado apenas após o agrupamento.")
st.sidebar.divider()
st.sidebar.caption("SENAI · Python para Data Science · Bruno Cornelio")

st.title("S&M Analytics")
st.subheader("Monitoramento de máquinas industriais")
st.caption("Indicadores operacionais e análise de agrupamentos para apoiar a manutenção.")

# 2. Indicadores de desempenho
kpis = calcular_indicadores(df)
linha1 = st.columns(3)
linha1[0].metric("Máquinas", numero(kpis["total_maquinas"]), border=True)
linha1[1].metric("Máquinas defeituosas", numero(kpis["maquinas_defeituosas"]), border=True)
linha1[2].metric("Percentual de defeituosas", numero(kpis["percentual_defeituosas"], 2) + "%", border=True)
linha2 = st.columns(3)
linha2[0].metric("Temperatura média", numero(kpis["temperatura_media"], 2) + " °C", border=True)
linha2[1].metric("Corrente elétrica média", numero(kpis["corrente_media"], 2) + " A", border=True)
linha2[2].metric("Vibração média", numero(kpis["vibracao_media"], 2) + " mm/s", border=True)

visao, agrupamentos, interpretacao, registros = st.tabs([
    "Visão geral", "Agrupamentos K-Means", "Interpretação e comparação", "Base de dados"
])

# 3. Gráficos exploratórios (4)
with visao:
    st.header("Análise exploratória")
    c1, c2 = st.columns(2)
    c1.plotly_chart(grafico_status(df), width="stretch", key="status")
    c2.plotly_chart(grafico_producao_turno(df), width="stretch", key="producao")
    c3, c4 = st.columns(2)
    c3.plotly_chart(grafico_turno_status(df), width="stretch", key="turno")
    c4.plotly_chart(grafico_dispersao_status(df), width="stretch", key="dispersao_status")

# 4. K-Means e gráficos dos clusters (2)
try:
    dados_cluster, inercia, silhouette = treinar(df, k)
    perfil = perfil_clusters(dados_cluster)
except ValueError as erro:
    dados_cluster = None
    perfil = None
    erro_modelo = str(erro)

colunas_perfil = {
    "cluster": "Cluster", "total": "Máquinas", "defeituosas": "Defeituosas",
    "nao_defeituosas": "Não defeituosas", "taxa_defeitos_pct": "Defeituosas (%)",
    "producao_unidades": "Produção média (un.)", "vibracao_mm_s": "Vibração média (mm/s)",
    "corrente_a": "Corrente média (A)", "temperatura_c": "Temperatura média (°C)",
}

with agrupamentos:
    st.header(f"Agrupamentos operacionais · K = {k}")
    if dados_cluster is None:
        st.warning(erro_modelo)
    else:
        m1, m2, m3 = st.columns(3)
        m1.metric("Clusters encontrados", str(dados_cluster["cluster"].nunique()))
        m2.metric("Silhouette", numero(silhouette, 3) if pd.notna(silhouette) else "N/D",
                  help="Quanto maior, maior tende a ser a separação e coesão dos clusters.")
        m3.metric("Inércia", numero(inercia, 2),
                  help="Soma das distâncias quadráticas aos centroides em escala padronizada.")
        g1, g2 = st.columns(2)
        g1.plotly_chart(grafico_dispersao_cluster(dados_cluster), width="stretch", key="cluster")
        g2.plotly_chart(grafico_cluster_status(dados_cluster), width="stretch", key="cluster_status")
        st.subheader("Perfil operacional médio por cluster")
        st.dataframe(perfil.rename(columns=colunas_perfil).round(2), hide_index=True, width="stretch")
        st.caption("Médias nas unidades originais. A taxa usa as máquinas defeituosas divididas pelo total do cluster.")

# 5. Interpretação e comparação dinâmica
with interpretacao:
    st.header("Interpretação dos resultados")
    if perfil is not None:
        analise = analisar_perfil(perfil)
        maior = analise["maior_taxa"]
        maior_abs = analise["maior_numero"]
        st.subheader("1. Concentração de defeitos")
        if analise["total_defeituosas"] == 0:
            st.info("Não há máquinas classificadas como defeituosas na base.")
        else:
            for _, grupo in maior.iterrows():
                st.write(
                    f"Cluster {int(grupo['cluster'])}: {int(grupo['defeituosas'])} de "
                    f"{int(grupo['total'])} máquinas defeituosas ({numero(grupo['taxa_defeitos_pct'], 2)}%)."
                )
            st.write("Maior quantidade absoluta de defeitos: " + ", ".join(
                f"Cluster {int(g['cluster'])} ({int(g['defeituosas'])})"
                for _, g in maior_abs.iterrows()
            ))
        st.subheader("2. Características operacionais predominantes")
        if analise["total_defeituosas"] > 0:
            tabela = maior[["cluster", *VARIAVEIS]].rename(columns=colunas_perfil)
            st.dataframe(tabela.round(2), hide_index=True, width="stretch")
            st.caption("Compare essas médias com o perfil de todos os clusters na aba Agrupamentos.")
        else:
            st.caption("Sem defeitos observados, não há grupo de risco identificado pelo status.")
        st.subheader("3. Máquinas com comportamento semelhante")
        mistos = analise["mistos"]
        if mistos.empty:
            st.write("Não há clusters mistos para esse K. Isso não demonstra que as classes sejam sempre separáveis.")
        else:
            for _, grupo in mistos.iterrows():
                st.write(
                    f"Cluster {int(grupo['cluster'])}: {int(grupo['nao_defeituosas'])} não defeituosas e "
                    f"{int(grupo['defeituosas'])} defeituosas compartilham um agrupamento operacional."
                )
            st.caption("A proximidade no espaço das variáveis sugere semelhança, mas não prediz uma falha individual.")

    st.subheader("4. Comparação entre K = 2, K = 3 e K = 4")
    comparacao = comparar(df)
    if comparacao.empty:
        st.info("Dados insuficientes para comparar esses valores de K.")
    else:
        st.dataframe(comparacao.round(3), hide_index=True, width="stretch")
        metricas_validas = comparacao.dropna(subset=["Silhouette"])
        if not metricas_validas.empty:
            melhor = metricas_validas.loc[metricas_validas["Silhouette"].idxmax()]
            st.info(f"K = {int(melhor['K'])} obteve o maior silhouette entre os valores avaliados "
                    f"({numero(melhor['Silhouette'], 3)}). Considere também a utilidade operacional dos grupos.")
        st.caption("A inércia tende a diminuir quando K aumenta; ela não comprova, sozinha, melhor interpretação. "
                   "Os números dos clusters podem mudar entre execuções com K diferentes.")
    st.subheader("5. Estratégia de manutenção preditiva")
    st.write(
        "Priorizar inspeção dos grupos com elevada proporção de defeitos; investigar vibração, temperatura "
        "e corrente em conjunto; acompanhar mudanças no perfil operacional com novas medições e validar "
        "o modelo com histórico de falhas antes de automatizar decisões de manutenção."
    )
    st.caption("K-Means é uma análise não supervisionada de padrões, não um modelo validado de previsão de falhas.")

# Visualização e exportação dos registros
with registros:
    st.header("Registros da base")
    st.dataframe(df, hide_index=True, width="stretch")
    if dados_cluster is not None:
        st.subheader("Registros com cluster atribuído")
        st.dataframe(dados_cluster, hide_index=True, width="stretch")
        st.download_button("Baixar base com clusters (CSV)",
                           dados_cluster.to_csv(index=False).encode("utf-8-sig"),
                           file_name="maquinas_com_clusters.csv", mime="text/csv")
