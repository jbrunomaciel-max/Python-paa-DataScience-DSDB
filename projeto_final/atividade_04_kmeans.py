"""Atividade 04 — Padronização, K-Means e perfil dos agrupamentos."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from atividade_01_dados import VARIAVEIS


def aplicar_kmeans(df, k=3):
    if k not in range(2, 7):
        raise ValueError("Selecione K entre 2 e 6.")
    if len(df) < k or len(df[VARIAVEIS].drop_duplicates()) < k:
        raise ValueError(f"São necessários pelo menos {k} registros operacionais distintos.")

    # Somente as quatro variáveis operacionais entram no treinamento.
    # A coluna status é mantida exclusivamente para análise posterior.
    x = df[VARIAVEIS]
    scaler = StandardScaler()
    x_padronizado = scaler.fit_transform(x)
    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    dados = df.copy()
    dados["cluster"] = modelo.fit_predict(x_padronizado)

    # Métricas não supervisionadas: silhouette mede coesão e separação;
    # a inércia mede a soma das distâncias quadráticas aos centroides.
    n_grupos = dados["cluster"].nunique()
    silhouette = (
        float(silhouette_score(x_padronizado, dados["cluster"]))
        if 1 < n_grupos < len(dados) else float("nan")
    )

    return dados, float(modelo.inertia_), silhouette


def perfil_clusters(dados):
    """Características operacionais médias em unidades originais."""
    medias = dados.groupby("cluster")[VARIAVEIS].mean()
    quantidades = dados.groupby("cluster")["maquina"].size().rename("total")
    defeitos = (
        dados["status"].eq("Defeituosa").groupby(dados["cluster"])
        .sum().rename("defeituosas")
    )
    perfil = pd.concat([quantidades, defeitos, medias], axis=1)
    perfil["nao_defeituosas"] = perfil["total"] - perfil["defeituosas"]
    perfil["taxa_defeitos_pct"] = 100 * perfil["defeituosas"] / perfil["total"]
    return perfil[
        ["total", "defeituosas", "nao_defeituosas", "taxa_defeitos_pct", *VARIAVEIS]
    ].reset_index()
