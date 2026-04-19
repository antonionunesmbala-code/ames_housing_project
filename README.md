# Projeto Ames Housing

Entrega academica autonoma dedicada ao caso Ames Housing, alinhada com a progressao metodologica trabalhada ao longo das semanas da unidade curricular. Este projeto nao replica o `final_project/` nem assume o escopo de um projeto final com PCA; concentra-se no que foi efetivamente desenvolvido entre as Weeks 1 e 6, usando a Week 7 apenas como referencia metodologica transferivel para um primeiro modelo de regressao.

**Autor:** Antonio Nunes Mbala  
**Student ID:** a22505308

## Objetivo da entrega

Esta entrega organiza, de forma reproduzivel, uma analise do dataset Ames Housing com foco em:

- contexto e natureza observacional dos dados;
- tipagem analitica das variaveis;
- analise de missing data;
- analise univariada;
- relacoes entre variaveis com foco em `SalePrice`;
- estrategia de split treino-validacao-teste;
- baselines simples de regressao;
- primeiro modelo de regressao com pipeline justificavel.

O objetivo nao e esgotar todas as possibilidades do caso, mas construir uma narrativa coerente, metodologicamente honesta e consistente com o trabalho semanal da disciplina.

## Progressao Metodologica do Projeto ao Longo das Semanas

Este projeto segue a sequencia metodologica apresentada ao longo das semanas da unidade curricular de Advanced Data Science. Cada etapa do trabalho corresponde as tecnicas e conceitos introduzidos nas aulas.

### Week 1 - Estrutura do Projeto e Reprodutibilidade

Na primeira semana foi definida a estrutura do projeto para garantir organizacao e reprodutibilidade. Foram criadas pastas separadas para dados, codigo, notebooks e relatorio.

Tambem foram definidos:

- ficheiro `requirements.txt` para dependencias;
- separacao entre `data/raw` e `data/processed`;
- estrutura modular em `src/`.

O objetivo desta etapa foi garantir que a analise pode ser reproduzida de forma consistente.

### Week 2 - Compreensao do Dataset

Nesta fase foi feita uma exploracao inicial do dataset Ames Housing.

Foram analisados:

- numero de observacoes;
- numero de variaveis;
- tipos de dados, incluindo variaveis numericas e categoricas;
- definicao da variavel-alvo `SalePrice`.

Tambem foi discutido o contexto do dataset, que representa propriedades residenciais vendidas na cidade de Ames, Iowa.

Esta etapa permitiu compreender a estrutura geral dos dados antes de iniciar analises mais profundas.

### Week 3 - Analise de Missing Data

Nesta semana foi realizada a analise de valores em falta no dataset.

Foram identificadas:

- variaveis com missing values;
- proporcao de missing por variavel;
- possiveis interpretacoes para os missing values.

Alguns valores em falta nao representam ausencia de dados, mas sim ausencia de determinadas caracteristicas, por exemplo casas sem piscina ou sem garagem.

Foi tambem produzida uma visualizacao das variaveis com maior numero de missing values.

### Week 4 - Analise Univariada

Nesta etapa foi realizada uma analise individual das variaveis.

Para variaveis numericas foram analisados:

- distribuicao;
- assimetria;
- presenca de outliers.

Para variaveis categoricas foram analisadas:

- frequencias;
- categorias dominantes.

Tambem foi analisada a distribuicao da variavel-alvo `SalePrice`, incluindo assimetria e a eventual necessidade de transformacoes.

### Week 5 - Relacoes entre Variaveis

Nesta semana foram estudadas as relacoes entre variaveis do dataset.

Foram utilizadas:

- correlacoes entre variaveis numericas;
- heatmaps de correlacao;
- analise da relacao entre variaveis explicativas e `SalePrice`.

Esta analise permitiu identificar variaveis com maior poder explicativo para o preco das casas.

Tambem foram observadas possiveis situacoes de multicolinearidade entre variaveis explicativas.

### Week 6 - Divisao Treino / Validacao / Teste

Para evitar data leakage, foi definida uma estrategia de divisao do dataset em tres subconjuntos:

- training set, utilizado para treinar os modelos;
- validation set, utilizado para selecionar modelos e ajustar hiperparametros;
- test set, utilizado para avaliar o desempenho final.

Esta divisao garante que a avaliacao do modelo e feita em dados nunca vistos durante o treino.

### Week 7 - Modelacao Preditiva Inicial

Finalmente foi implementado um primeiro modelo de regressao para prever `SalePrice`.

Foram utilizadas tecnicas de:

- pre-processamento de dados;
- normalizacao de variaveis numericas;
- codificacao de variaveis categoricas;
- regressao regularizada com Ridge Regression.

O desempenho do modelo foi comparado com um baseline simples baseado na media do preco das casas.

As metricas utilizadas foram:

- MAE, Mean Absolute Error;
- RMSE, Root Mean Squared Error;
- R², coeficiente de determinacao.

Os resultados mostram uma melhoria substancial em relacao ao baseline, indicando que o modelo consegue capturar padroes relevantes no dataset.

## Estrutura do repositorio

```text
ames_housing_project/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── 01_ames_housing_analysis.ipynb
├── src/
│   ├── data_loader.py
│   ├── eda.py
│   ├── evaluation.py
│   └── preprocessing.py
└── reports/
    ├── report.md
    └── figures/
```

## Relacao com o caso Ames Housing

O dataset Ames Housing reune vendas residenciais em Ames, Iowa, e e amplamente usado em analise preditiva de preco de habitacao. Cada linha representa uma venda residencial individual, com `SalePrice` como variavel-alvo. Trata-se de dados observacionais; por isso, associacoes estatisticas nao devem ser interpretadas como relacoes causais sem desenho de investigacao adicional.

## Secoes analiticas desenvolvidas

O notebook principal cobre as seguintes secoes:

1. carregamento e enquadramento do dataset;
2. visao geral da estrutura dos dados;
3. tipagem de variaveis e decisoes analiticas;
4. missing data e sua interpretacao semantica;
5. analise univariada numerica e categorica;
6. associacoes numeric-numeric, categorical-numeric e categorical-categorical;
7. split treino-validacao-teste e baselines;
8. primeiro modelo de regressao com pipeline simples.

## Como reproduzir

1. Criar ou ativar um ambiente virtual Python.
2. Instalar as dependencias:

```bash
pip install -r requirements.txt
```

3. Abrir e executar o notebook `notebooks/01_ames_housing_analysis.ipynb`.

Em alternativa, os modulos em `src/` podem ser reutilizados para repetir a analise em scripts Python.

## Estado dos artefactos

- O notebook contem codigo executavel e foi validado no ambiente local para carregamento do CSV, analise de missing data, split, baseline e pipeline de regressao.
- O relatorio em `reports/report.md` resume os principais resultados e limitacoes, sem introduzir resultados nao calculados.
- As figuras exportadas durante a analise ficam em `reports/figures/`, incluindo distribuicao de `SalePrice`, missing values e heatmap de correlacoes.

## Resultados principais desta entrega

- O dataset usado nesta pasta contem 2930 observacoes, 82 colunas totais e 81 variaveis explicativas mais `SalePrice`.
- Foram identificadas 27 variaveis com missing values e 15749 celulas em falta no total.
- `SalePrice` apresenta assimetria positiva relevante, com mediana de 160000 e 137 outliers pelo criterio do IQR.
- No conjunto de validacao, a baseline da media obteve MAE de 61420.271 e RMSE de 82974.175.
- O primeiro modelo Ridge obteve MAE de 15374.810, RMSE de 22292.938 e R² de 0.927 em validacao; em teste obteve MAE de 16731.808, RMSE de 30442.654 e R² de 0.871.

## Nota de escopo

Esta pasta corresponde a uma entrega Ames Housing para o momento atual da disciplina. Nao assume linguagem de "projeto final" e nao introduz PCA como eixo central, porque esse tema nao e necessario para o escopo desta entrega.