# Aula 04 — Python para Data Science

**SENAI — Pós-graduação em Data Science e Big Data na Indústria**  
**Professor:** Me. Daniel Vieira  
**Aluno:** Bruno Cornelio

## Objetivo

Aplicar Pandas e Plotly Express à análise de dados de usinagem industrial, seguindo os enunciados dos exercícios 1 a 5 do material da Aula 04.

## Arquivos

| Arquivo | Atividade |
|---|---|
| `exercicio_01.py` | Importação e exploração dos dados |
| `exercicio_02.py` | Indicadores de produção industrial |
| `exercicio_03.py` | Produtividade por máquina CNC — gráfico de barras |
| `exercicio_04.py` | Produção por turno e taxa de defeitos — gráfico de setores |
| `exercicio_05.py` | Rotação e temperatura de operação — gráfico de dispersão |
| `usinagem.csv` | Base de dados original fornecida para os exercícios |
| `requirements.txt` | Bibliotecas utilizadas |

## Instalação e execução

Abra esta pasta no VS Code e, no terminal, crie um ambiente virtual Python (testado com Python 3.12):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

No Windows (PowerShell), crie o ambiente com `python -m venv .venv` e ative com `.venv\Scripts\Activate.ps1`; use `python` em vez de `python3`.

Execute cada atividade separadamente:

```bash
python3 exercicio_01.py
python3 exercicio_02.py
python3 exercicio_03.py
python3 exercicio_04.py
python3 exercicio_05.py
```

Os exercícios 3, 4 e 5 abrem o gráfico interativo no navegador e salvam a versão HTML na pasta `resultados/`. Caso queira apenas gerar o HTML sem abrir uma janela, utilize, por exemplo, `python3 exercicio_03.py --sem-exibir`.

## Resultados de referência

### Exercício 1 — Exploração

- 100 registros e 10 colunas.
- Nenhum valor nulo encontrado.
- O script apresenta os dez primeiros registros, os tipos de dados e as estatísticas descritivas das colunas numéricas.

### Exercício 2 — Indicadores de produção

| Indicador | Resultado |
|---|---:|
| Temperatura média | 61,69 °C |
| Rotação média | 2.192,00 RPM |
| Tempo médio de ciclo | 5,39 min |
| Temperatura máxima | 84,40 °C |
| Peças produzidas | 7.832 |
| Peças defeituosas | 363 |
| Peças aprovadas | 7.469 |
| Taxa geral de defeitos | 4,63% |

A taxa geral utiliza a soma das peças defeituosas dividida pela soma das peças produzidas, multiplicada por 100.

### Exercício 3 — Qual máquina apresentou a maior produção?

A CNC-02 apresentou o maior total: 3.233 peças, seguida pela CNC-01 (2.346) e CNC-03 (2.253). Cada máquina possui uma cor diferente no gráfico.

### Exercício 4 — Qual turno apresentou a menor taxa de defeitos?

| Turno | Peças produzidas | Peças defeituosas | Taxa de defeitos |
|---|---:|---:|---:|
| Manhã | 2.421 | 113 | 4,67% |
| Tarde | 3.563 | 156 | 4,38% |
| Noite | 1.848 | 94 | 5,09% |

O turno da tarde apresentou a menor taxa de defeitos (4,38%). O gráfico de setores representa a participação de cada turno na produção total, não a taxa de defeitos.

### Exercício 5 — Existe relação aparente entre rotação e temperatura?

A correlação de Pearson é aproximadamente -0,0465, muito próxima de zero. Portanto, não se observa uma relação linear relevante na base analisada. O gráfico utiliza cores por máquina CNC e permite explorar os lotes individualmente. A análise é descritiva e não comprova causalidade.

## Escopo

Os cinco exercícios utilizam exclusivamente a base `usinagem.csv`, como solicitado no PDF. As bases de vendas em CSV e JSON servem aos exemplos de formatos e gráficos da aula, mas não são necessárias para os cinco enunciados.
