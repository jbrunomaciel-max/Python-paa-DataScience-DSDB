"""Atividade 05 — Interpretação e comparação dos resultados."""
import pandas as pd
from atividade_04_kmeans import aplicar_kmeans, perfil_clusters


def comparar_k(df):
    resultados = []
    for k in [2, 3, 4]:
        try:
            dados, inercia, silhouette = aplicar_kmeans(df, k)
        except ValueError:
            continue
        perfil = perfil_clusters(dados)
        maior_taxa = perfil["taxa_defeitos_pct"].max()
        grupos = perfil.loc[perfil["taxa_defeitos_pct"].eq(maior_taxa), "cluster"]
        resultados.append({
            "K": k, "Silhouette": silhouette, "Inércia": inercia,
            "Maior taxa de defeitos (%)": maior_taxa,
            "Cluster(s) de maior taxa": ", ".join(grupos.astype(str)),
            "Clusters mistos": int(
                ((perfil["defeituosas"] > 0) & (perfil["nao_defeituosas"] > 0)).sum()
            ),
        })
    return pd.DataFrame(resultados)


def analisar_perfil(perfil):
    """Identifica concentração em número absoluto e proporção dentro de cada cluster."""
    maior_taxa = perfil["taxa_defeitos_pct"].max()
    maior_numero = perfil["defeituosas"].max()
    return {
        "maior_taxa": perfil.loc[perfil["taxa_defeitos_pct"].eq(maior_taxa)],
        "maior_numero": perfil.loc[perfil["defeituosas"].eq(maior_numero)],
        "mistos": perfil.loc[
            (perfil["defeituosas"] > 0) & (perfil["nao_defeituosas"] > 0)
        ],
        "total_defeituosas": int(perfil["defeituosas"].sum()),
    }
