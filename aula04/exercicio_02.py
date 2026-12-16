# Exercício 2 - Indicadores de produção industrial

from pathlib import Path
import pandas as pd

arquivo = Path(__file__).resolve().parent / "usinagem.csv"
df = pd.read_csv(arquivo)

temperatura_media = df["temperatura_c"].mean()
rotacao_media = df["rotacao_rpm"].mean()
tempo_medio = df["tempo_ciclo_min"].mean()
temperatura_maxima = df["temperatura_c"].max()

total_produzidas = df["pecas_produzidas"].sum()
total_defeituosas = df["pecas_defeituosas"].sum()
total_aprovadas = total_produzidas - total_defeituosas

# Percentual geral = total de defeitos dividido pelo total produzido.
if total_produzidas > 0:
    taxa_defeitos = total_defeituosas / total_produzidas * 100
else:
    taxa_defeitos = float("nan")

print("=" * 48)
print("INDICADORES DE PRODUÇÃO INDUSTRIAL")
print("=" * 48)
print(f"Temperatura média de operação: {temperatura_media:.2f} °C")
print(f"Velocidade média de rotação: {rotacao_media:.2f} RPM")
print(f"Tempo médio de ciclo: {tempo_medio:.2f} min")
print(f"Temperatura máxima registrada: {temperatura_maxima:.2f} °C")
print(f"Total de peças produzidas: {total_produzidas}")
print(f"Total de peças defeituosas: {total_defeituosas}")
print(f"Total de peças aprovadas: {total_aprovadas}")
print(f"Percentual geral de peças defeituosas: {taxa_defeitos:.2f}%")
