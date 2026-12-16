# S&M Analytics — Máquinas industriais

**SENAI — Pós-graduação em Data Science e Big Data na Indústria**  
**Disciplina:** Python para Data Science — Projeto final (Aula 05)  
**Professor:** Me. Daniel Vieira  
**Aluno:** Bruno Cornelio

## Objetivo

Desenvolver um dashboard interativo em Streamlit para explorar uma base de máquinas industriais, analisar o desempenho, comparar máquinas defeituosas e não defeituosas e aplicar K-Means para identificar agrupamentos de equipamentos com características operacionais semelhantes. O projeto oferece subsídios à manutenção industrial, sem pretender prever falhas individuais.

## Estrutura do projeto

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Interface Streamlit, upload de CSV, seleção de K, KPIs, gráficos e tabelas |
| `atividade_01_dados.py` | Leitura e validação do CSV |
| `atividade_02_indicadores.py` | Indicadores de desempenho e agregações por turno e status |
| `atividade_03_graficos.py` | Seis visualizações interativas com Plotly Express |
| `atividade_04_kmeans.py` | StandardScaler, K-Means, silhouette, inércia e perfil dos clusters |
| `atividade_05_analise.py` | Interpretação dos agrupamentos e comparação entre K = 2, 3 e 4 |
| `maquinas_industriais_100.csv` | Base de dados fornecida pelo professor |
| `requirements.txt` | Dependências e versões efetivamente utilizadas |
| `tests/test_projeto.py` | Testes automatizados de dados, indicadores, agrupamentos e interface |
| `.streamlit/config.toml` | Tema visual |
| `.gitignore` | Exclusões de arquivos locais do Git |

## Como executar

Abra o terminal na pasta `projeto_final` do repositório. O projeto foi testado no Python 3.12.

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

O dashboard abre em http://localhost:8501. A base fornecida é carregada automaticamente; o menu lateral também permite carregar outro CSV com as mesmas colunas e escolher K de 2 a 6.

As abas organizam os quatro gráficos exploratórios, os dois gráficos de agrupamento, a tabela de perfil médio, a interpretação, a comparação entre K e a visualização/exportação dos registros.

## Base e indicadores

A base contém 100 máquinas distintas, sete colunas e nenhum valor ausente. Há 75 máquinas não defeituosas e 25 defeituosas.

| KPI | Valor |
|---|---:|
| Quantidade total de máquinas | 100 |
| Quantidade de máquinas defeituosas | 25 |
| Percentual de máquinas defeituosas | 25,00% |
| Temperatura média | 56,02 °C |
| Corrente elétrica média | 13,48 A |
| Vibração média | 3,14 mm/s |

### Produção por turno

| Turno | Produção (unidades) | Não defeituosas | Defeituosas |
|---|---:|---:|---:|
| Manhã | 17.971 | 21 | 7 |
| Tarde | 25.980 | 27 | 13 |
| Noite | 21.953 | 27 | 5 |
| **Total** | **65.904** | **75** | **25** |

### Gráficos implementados

1. Distribuição de máquinas por status — pizza.
2. Produção total por turno — barras.
3. Quantidade de máquinas por turno e status — barras agrupadas.
4. Vibração × temperatura por status — dispersão.
5. Vibração × temperatura por cluster — dispersão.
6. Quantidade de máquinas defeituosas e não defeituosas por cluster — barras agrupadas.

## Metodologia de Machine Learning

São utilizadas as quatro variáveis solicitadas: produção em unidades, vibração em mm/s, corrente elétrica em A e temperatura em °C. O StandardScaler padroniza as quatro colunas, de forma que diferenças de unidade/escala não dominem a distância euclidiana. O K-Means agrupa as observações sem utilizar o status, que apenas serve à interpretação posterior.

O modelo utiliza `random_state=42` e `n_init=10` para reprodutibilidade na versão de Scikit-learn indicada. A seleção padrão é K = 3. A tabela apresenta médias observadas nas unidades originais, não nos valores padronizados. Os números dos clusters são identificadores arbitrários e podem mudar conforme K, inicialização ou versão da biblioteca.

### Perfil dos clusters — K = 3

| Cluster | Máquinas | Defeituosas | Não defeituosas | Taxa de defeitos | Produção média (un.) | Vibração média (mm/s) | Corrente média (A) | Temperatura média (°C) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 39 | 0 | 39 | 0,00% | 796,23 | 2,74 | 15,33 | 59,06 |
| 1 | 24 | 24 | 0 | 100,00% | 530,25 | 5,67 | 16,43 | 67,28 |
| 2 | 37 | 1 | 36 | 2,70% | 597,97 | 1,93 | 9,63 | 45,50 |

## Respostas às cinco perguntas do projeto

### 1. Qual cluster apresenta a maior concentração de máquinas defeituosas?

Para K = 3, o **Cluster 1** apresenta a maior concentração tanto em número absoluto (24 máquinas defeituosas) como em proporção (100% de suas 24 máquinas). Esse grupo contém 24 das 25 máquinas defeituosas da base, ou 96% dos defeitos observados. O Cluster 2 contém a máquina defeituosa restante, M10, e o Cluster 0 não possui defeitos observados.

### 2. Quais características operacionais são predominantes nesse grupo?

Em K = 3, o Cluster 1 apresenta vibração média de 5,67 mm/s, temperatura média de 67,28 °C e corrente média de 16,43 A — as maiores médias entre os clusters. A produção média é de 530,25 unidades, a menor entre os três grupos. O padrão corresponde a equipamentos com vibração e temperatura elevadas, maior corrente e menor produção, em comparação aos demais agrupamentos. Trata-se de associação descritiva, não de diagnóstico de causa.

### 3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas? Justifiquem.

Sim. Em K = 3, o Cluster 2 reúne 36 máquinas não defeituosas e uma máquina defeituosa, M10. Apesar dos diferentes status, essas máquinas compartilham um agrupamento operacional formado apenas pelas quatro variáveis numéricas. Em K = 2, ambos os agrupamentos também contêm os dois status. O resultado mostra que equipamentos com características operacionais semelhantes podem ter estados diferentes. Não significa que as 36 máquinas venham a falhar nem que cada uma seja igualmente próxima de M10; é necessário avaliar seu comportamento individual e histórico.

### 4. Alterar o número de clusters melhora a interpretação dos dados? Comparem K = 2, K = 3 e K = 4.

| K | Silhouette (maior é melhor) | Inércia | Clusters mistos | Distribuição dos defeitos |
|---:|---:|---:|---:|---|
| 2 | 0,332 | 244,33 | 2 | 20/55 (36,36%) no Cluster 0; 5/45 (11,11%) no Cluster 1 |
| 3 | **0,386** | 149,21 | 1 | 24/24 (100%) no Cluster 1; 1/37 (2,70%) no Cluster 2 |
| 4 | 0,382 | 120,72 | 0 | 14/14 (100%) no Cluster 0; 11/11 (100%) no Cluster 3 |

K = 2 gera uma visão geral, porém mistura os status em ambos os agrupamentos e tem silhouette menor. K = 3 oferece o maior silhouette entre os três valores estudados e identifica três perfis operacionais com uma interpretação simples. É a configuração padrão recomendada para explorar esta base. K = 4, por sua vez, separa os 25 casos defeituosos em dois grupos inteiramente defeituosos: um de 14 máquinas, com vibração de 5,83 mm/s, corrente de 19,05 A e temperatura de 71,11 °C em média, e outro de 11 máquinas, com produção média de 411,55 unidades, vibração de 5,19 mm/s, corrente de 12,52 A e temperatura de 61,52 °C. Essa segmentação pode ser útil para diferenciar inspeções, mesmo com silhouette ligeiramente menor. A inércia diminui com K, mas isso não garante que cada novo grupo seja útil. A escolha deve equilibrar qualidade interna do agrupamento e necessidade operacional.

### 5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva?

A empresa pode utilizar os perfis de maior incidência de defeitos como critério adicional de priorização, direcionando inspeções de vibração, temperatura e corrente às máquinas com características de maior risco. Os grupos de K = 4 permitem distinguir dois perfis de defeitos e planejar investigações específicas. Também é possível acompanhar novas medições, monitorar mudanças de perfil e revisar o agrupamento periodicamente. Antes de usar o resultado para prever falhas, deve-se coletar histórico temporal, validar a estabilidade dos clusters, investigar causas com a equipe de manutenção e avaliar desempenho em dados independentes. K-Means não é um classificador de defeitos e a separação observada na base atual não comprova capacidade preditiva futura.

## Validação

Execute na pasta do projeto:

```bash
python -m unittest discover -s tests -v
```

Os testes conferem a base, os KPIs, a consistência dos seis gráficos e dos agrupamentos de K = 2 a 6, a ausência de status no treinamento e a interação do dashboard com a seleção de clusters.

## Tecnologias

Python, Pandas, NumPy, Plotly, Streamlit, Scikit-learn, Git e GitHub.

**Limitação:** os resultados representam a base fornecida de 100 registros, sem validação temporal ou externa. Constituem apoio à análise exploratória, não um modelo de previsão de falhas validado.
