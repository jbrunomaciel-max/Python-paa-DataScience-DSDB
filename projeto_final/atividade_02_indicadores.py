"""Atividade 02 — Indicadores de desempenho industrial."""
import pandas as pd


def calcular_indicadores(df):
    total = len(df)
    defeituosas = int(df["status"].eq("Defeituosa").sum())

    return {
        "total_maquinas": total,
        "maquinas_defeituosas": defeituosas,
        "percentual_defeituosas": 100 * defeituosas / total if total else 0,
        "temperatura_media": df["temperatura_c"].mean(),
        "corrente_media": df["corrente_a"].mean(),
        "vibracao_media": df["vibracao_mm_s"].mean(),
    }


def producao_por_turno(df):
    return df.groupby("turno", as_index=False)["producao_unidades"].sum()


def quantidade_por_status(df, agrupamento):
    """Contagem por turno ou cluster, inclusive categorias com zero registros."""
    categorias = df[agrupamento].drop_duplicates().sort_values().tolist()
    status = ["Não defeituosa", "Defeituosa"]
    indice = pd.MultiIndex.from_product(
        [categorias, status], names=[agrupamento, "status"]
    )
    return (
        df.groupby([agrupamento, "status"]).size()
        .reindex(indice, fill_value=0)
        .rename("quantidade").reset_index()
    )
