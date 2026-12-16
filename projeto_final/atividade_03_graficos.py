"""Atividade 03 — Seis gráficos interativos, usando Plotly Express."""
import plotly.express as px
from atividade_02_indicadores import producao_por_turno, quantidade_por_status

CORES_STATUS = {"Não defeituosa": "#168477", "Defeituosa": "#D64B48"}
CORES_TURNO = {"Manhã": "#6BA6D8", "Tarde": "#235D9E", "Noite": "#514F88"}
ORDEM_TURNOS = ["Manhã", "Tarde", "Noite"]
ROTULOS = {
    "maquina": "Máquina", "turno": "Turno", "status": "Status",
    "producao_unidades": "Produção (unidades)",
    "vibracao_mm_s": "Vibração (mm/s)", "temperatura_c": "Temperatura (°C)",
    "corrente_a": "Corrente elétrica (A)", "quantidade": "Máquinas",
    "cluster_nome": "Cluster",
}


def configurar(fig):
    fig.update_layout(
        template="plotly_white", height=390,
        margin=dict(l=45, r=20, t=55, b=88),
        font=dict(family="Arial", size=13, color="#243447"),
        legend=dict(orientation="h", yanchor="top", y=-0.23, x=0),
        title=dict(y=0.97, x=0.03, font=dict(size=16)),
    )
    return fig


def grafico_status(df):
    dados = df["status"].value_counts().rename_axis("status").reset_index(name="quantidade")
    fig = px.pie(
        dados, names="status", values="quantidade", color="status",
        color_discrete_map=CORES_STATUS, title="Distribuição por status",
        labels=ROTULOS,
    )
    fig.update_traces(textinfo="label+percent", textposition="inside")
    fig.update_layout(showlegend=False)
    return configurar(fig)


def grafico_producao_turno(df):
    dados = producao_por_turno(df)
    fig = px.bar(
        dados, x="turno", y="producao_unidades", color="turno",
        text_auto=True, title="Produção total por turno", labels=ROTULOS,
        color_discrete_map=CORES_TURNO, category_orders={"turno": ORDEM_TURNOS},
    )
    fig.update_layout(showlegend=False)
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_yaxes(rangemode="tozero", range=[0, max(1, dados["producao_unidades"].max()) * 1.16])
    return configurar(fig)


def grafico_turno_status(df):
    dados = quantidade_por_status(df, "turno")
    fig = px.bar(
        dados, x="turno", y="quantidade", color="status", barmode="group",
        text_auto=True, title="Máquinas por turno e status", labels=ROTULOS,
        color_discrete_map=CORES_STATUS,
        category_orders={"turno": ORDEM_TURNOS, "status": list(CORES_STATUS)},
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_yaxes(range=[0, max(1, dados["quantidade"].max()) * 1.20])
    return configurar(fig)


def grafico_dispersao_status(df):
    fig = px.scatter(
        df, x="vibracao_mm_s", y="temperatura_c", color="status",
        hover_name="maquina", hover_data=["turno", "producao_unidades", "corrente_a"],
        color_discrete_map=CORES_STATUS, title="Vibração × temperatura por status",
        labels=ROTULOS, category_orders={"status": list(CORES_STATUS)},
    )
    fig.update_traces(marker=dict(size=9, opacity=0.8, line=dict(width=0.5, color="white")))
    return configurar(fig)


def grafico_dispersao_cluster(df):
    dados = df.assign(cluster_nome="Cluster " + df["cluster"].astype(str))
    fig = px.scatter(
        dados, x="vibracao_mm_s", y="temperatura_c", color="cluster_nome",
        hover_name="maquina", hover_data=["status", "producao_unidades", "corrente_a", "turno"],
        title="Vibração × temperatura por cluster", labels=ROTULOS,
        color_discrete_sequence=px.colors.qualitative.Safe,
        category_orders={"cluster_nome": sorted(dados["cluster_nome"].unique())},
    )
    fig.update_traces(marker=dict(size=9, opacity=0.83, line=dict(width=0.5, color="white")))
    return configurar(fig)


def grafico_cluster_status(df):
    dados = quantidade_por_status(df, "cluster")
    dados["cluster_nome"] = "Cluster " + dados["cluster"].astype(str)
    fig = px.bar(
        dados, x="cluster_nome", y="quantidade", color="status", barmode="group",
        text_auto=True, title="Máquinas defeituosas e não defeituosas por cluster",
        labels=ROTULOS, color_discrete_map=CORES_STATUS,
        category_orders={"status": list(CORES_STATUS),
                         "cluster_nome": sorted(dados["cluster_nome"].unique())},
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_yaxes(range=[0, max(1, dados["quantidade"].max()) * 1.20])
    return configurar(fig)
