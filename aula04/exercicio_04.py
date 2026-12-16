# Exercício 4 - Análise da produção por turno

from pathlib import Path
import sys
import pandas as pd
import plotly.express as px

pasta = Path(__file__).resolve().parent
df = pd.read_csv(pasta / "usinagem.csv")

producao = df.groupby("turno", as_index=False)[
    ["pecas_produzidas", "pecas_defeituosas"]
].sum()

# Taxa de defeitos por turno = defeituosas / produzidas * 100.
# Um turno sem produção não possui uma taxa definida.
producao["percentual_defeitos"] = (
    producao["pecas_defeituosas"]
    / producao["pecas_produzidas"].where(producao["pecas_produzidas"] > 0)
    * 100
)

print("PRODUÇÃO E DEFEITOS POR TURNO:")
print(producao.to_string(index=False, formatters={
    "percentual_defeitos": lambda valor: f"{valor:.2f}%"
}))

menor_taxa = producao["percentual_defeitos"].min()
turnos = producao.loc[producao["percentual_defeitos"] == menor_taxa, "turno"]
if pd.isna(menor_taxa):
    print("\nNão há produção suficiente para calcular as taxas.")
else:
    print(f"\nMenor taxa de defeitos: {', '.join(turnos)} - {menor_taxa:.2f}%.")

fig = px.pie(
    producao,
    names="turno",
    values="pecas_produzidas",
    color="turno",
    title="Distribuição da produção por turno",
    labels={"turno": "Turno", "pecas_produzidas": "Peças produzidas"},
    hover_data=["pecas_defeituosas", "percentual_defeitos"],
    color_discrete_map={"Manhã": "#2E86C1", "Tarde": "#F39C12", "Noite": "#5B4B8A"},
)
fig.update_traces(textinfo="label+percent")
fig.update_layout(template="plotly_white")

saida = pasta / "resultados"
saida.mkdir(exist_ok=True)
fig.write_html(saida / "04_producao_por_turno.html")

if "--sem-exibir" not in sys.argv:
    fig.show()
