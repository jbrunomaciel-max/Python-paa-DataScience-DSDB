# Exercício 3 - Produtividade por máquina CNC

from pathlib import Path
import sys
import pandas as pd
import plotly.express as px

pasta = Path(__file__).resolve().parent
df = pd.read_csv(pasta / "usinagem.csv")

# Agrupa por equipamento e soma todas as peças produzidas.
producao = (
    df.groupby("maquina", as_index=False)["pecas_produzidas"]
    .sum()
    .sort_values("pecas_produzidas", ascending=False)
)

print("PRODUÇÃO TOTAL POR MÁQUINA:")
print(producao.to_string(index=False))

# Identifica todas as máquinas empatadas no maior total, caso haja empate.
maior_total = producao["pecas_produzidas"].max()
maquinas = producao.loc[producao["pecas_produzidas"] == maior_total, "maquina"]
print(f"\nMaior produção: {', '.join(maquinas)} - {maior_total} peças.")

fig = px.bar(
    producao,
    x="maquina",
    y="pecas_produzidas",
    color="maquina",
    text="pecas_produzidas",
    title="Produção total por máquina CNC",
    labels={"maquina": "Máquina CNC", "pecas_produzidas": "Peças produzidas"},
    color_discrete_sequence=px.colors.qualitative.Plotly,
)
fig.update_traces(textposition="outside", cliponaxis=False)
fig.update_layout(template="plotly_white", showlegend=False)
fig.update_yaxes(rangemode="tozero", range=[0, maior_total * 1.15])

# Salva uma versão interativa que pode ser aberta no navegador.
saida = pasta / "resultados"
saida.mkdir(exist_ok=True)
fig.write_html(saida / "03_producao_por_maquina.html")

if "--sem-exibir" not in sys.argv:
    fig.show()
