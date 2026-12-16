"""Atividade 01 — Carregamento e validação da base de máquinas."""
from pathlib import Path
import numpy as np
import pandas as pd

VARIAVEIS = [
    "producao_unidades", "vibracao_mm_s", "corrente_a", "temperatura_c"
]
COLUNAS = ["maquina", "turno", *VARIAVEIS, "status"]
STATUS = ["Não defeituosa", "Defeituosa"]
ARQUIVO_PADRAO = Path(__file__).resolve().parent / "maquinas_industriais_100.csv"


def carregar_dados(arquivo=ARQUIVO_PADRAO):
    """Lê o CSV original ou um arquivo enviado pela interface."""
    df = pd.read_csv(arquivo, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()
    if df.columns.duplicated().any():
        raise ValueError("O CSV contém nomes de colunas duplicados.")

    faltantes = [coluna for coluna in COLUNAS if coluna not in df.columns]
    if faltantes:
        raise ValueError("Colunas obrigatórias ausentes: " + ", ".join(faltantes))
    df = df[COLUNAS].copy()
    if df.empty:
        raise ValueError("O CSV está vazio.")

    for coluna in ["maquina", "turno", "status"]:
        df[coluna] = df[coluna].astype("string").str.strip()
        if df[coluna].isna().any() or df[coluna].eq("").any():
            raise ValueError(f"Coluna {coluna}: há valores ausentes ou vazios.")

    if df["maquina"].duplicated().any():
        raise ValueError("A base deve ter somente um registro por máquina.")
    if not df["status"].isin(STATUS).all():
        raise ValueError("Status aceitos: Não defeituosa e Defeituosa.")

    for coluna in VARIAVEIS:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")
        if not np.isfinite(df[coluna]).all():
            raise ValueError(f"Coluna {coluna}: há valores inválidos ou ausentes.")
    for coluna in ["producao_unidades", "vibracao_mm_s", "corrente_a"]:
        if (df[coluna] < 0).any():
            raise ValueError(f"Coluna {coluna}: não são aceitos valores negativos.")
    if (df["producao_unidades"] % 1 != 0).any():
        raise ValueError("A produção de unidades deve ser um número inteiro.")

    return df
