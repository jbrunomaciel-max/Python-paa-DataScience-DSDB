# Exercício 5 - Análise dos parâmetros de usinagem

from pathlib import Path
import sys
import pandas as pd
import plotly.express as px

pasta = Path(__file__).resolve().parent
df = pd.read_csv(pasta / "usinagem.csv")

fig = px.scatter(
    df,
    x="rotacao_rpm",
    y="temperatura_c",
    color="maquina",
    hover_data=["id_lote", "turno", "material"],
    title="Relação entre velocidade de rotação e temperatura",
    labels={
        "rotacao_rpm": "Velocidade de rotação (RPM)",
        "temperatura_c": "Temperatura de operação (°C)",
        "maquina": "Máquina CNC",
    },
    color_discrete_sequence=px.colors.qualitative.Plotly,
)
fig.update_layout(template="plotly_white")
fig.update_traces(marker={"size": 9, "opacity": 0.75})

# A correlação de Pearson complementa a interpretação visual.
# É uma medida descritiva da associação linear, não de causalidade.
correlacao = df["rotacao_rpm"].corr(df["temperatura_c"])
print(f"Correlação de Pearson: {correlacao:.4f}")

if pd.isna(correlacao):
    print("Não foi possível calcular a correlação.")
elif abs(correlacao) < 0.2:
    print("Não se observa uma relação linear aparente relevante entre rotação e temperatura.")
elif correlacao > 0:
    print("Observa-se uma associação linear positiva entre rotação e temperatura.")
else:
    print("Observa-se uma associação linear negativa entre rotação e temperatura.")

print("A análise descreve os dados observados e não comprova uma relação causal.")

saida = pasta / "resultados"
saida.mkdir(exist_ok=True)
fig.write_html(saida / "05_rotacao_temperatura.html")

if "--sem-exibir" not in sys.argv:
    fig.show()
