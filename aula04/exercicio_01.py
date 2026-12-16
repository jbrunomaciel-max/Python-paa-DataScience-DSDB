# Exercício 1 - Importação e exploração dos dados
# SENAI - Python para Data Science - Aula 04

from pathlib import Path
import pandas as pd

arquivo = Path(__file__).resolve().parent / "usinagem.csv"
df = pd.read_csv(arquivo)

print("DEZ PRIMEIROS REGISTROS:")
print(df.head(10).to_string(index=False))

linhas, colunas = df.shape
print(f"\nQuantidade de linhas: {linhas}")
print(f"Quantidade de colunas: {colunas}")

print("\nTIPOS DE DADOS E INFORMAÇÕES DO DATAFRAME:")
df.info()

print("\nVALORES NULOS POR COLUNA:")
print(df.isnull().sum())
print(f"Total de valores nulos: {df.isnull().sum().sum()}")

print("\nRESUMO ESTATÍSTICO:")
print(df.describe().to_string())
