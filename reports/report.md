# Relatorio da Entrega Ames Housing

**Autor:** Antonio Nunes Mbala  
**Student ID:** a22505308

## 1. Introducao ao dataset

O dataset Ames Housing descreve vendas residenciais em Ames, Iowa, e e frequentemente utilizado como caso de estudo em analise preditiva de preco de habitacao. A unidade de analise e a venda residencial individual. Nesta entrega, `SalePrice` e a variavel-alvo de regressao. O ficheiro local utilizado contem 2930 observacoes, 82 colunas no total e 81 variaveis explicativas. Por se tratar de dados observacionais, as relacoes encontradas devem ser interpretadas como associacoes estatisticas e nao como evidencia causal.

## 2. Reprodutibilidade e organizacao

O projeto foi organizado numa pasta autonoma, com separacao entre dados brutos, notebook, codigo reutilizavel e relatorio. O ficheiro `requirements.txt` documenta as dependencias necessarias e o notebook constitui o artefacto principal de reproducao da analise.

Ao mesmo tempo, a estrutura da entrega respeita a progressao metodologica apresentada ao longo das semanas da unidade curricular. Primeiro consolidou-se a estrutura reprodutivel do projeto; depois aprofundou-se a compreensao do dataset, a analise de missing data, a analise univariada, o estudo das relacoes entre variaveis, a disciplina de divisao treino-validacao-teste e, por fim, a modelacao preditiva inicial com regressao Ridge. Esta sequencia nao e apenas cronologica: organiza tambem a logica da analise, passando da compreensao dos dados para a avaliacao preditiva de forma gradual e metodologicamente coerente.

## 3. Tipos de variaveis e logica de medicao

A tipagem das variaveis foi tratada como decisao analitica e nao como mera leitura do tipo Python. Em particular:

- `Order` e `PID` foram classificados como identificadores e retirados do modelo;
- `MS SubClass`, `Mo Sold` e `Yr Sold` foram discutidos como variaveis codificadas numericamente, mas nao necessariamente metricas;
- `Overall Qual` e `Overall Cond` foram tratados como ordinais codificadas numericamente;
- varias variaveis textuais, como `Exter Qual` ou `Kitchen Qual`, foram consideradas ordinais.

## 4. Analise de missing data

A analise de missing data quantifica a extensao do problema e discute o seu significado substantivo. Foram identificadas 27 variaveis com missing values, totalizando 15749 celulas em falta. As maiores percentagens observadas ocorreram em `Pool QC` (99.56%), `Misc Feature` (96.38%), `Alley` (93.24%), `Fence` (80.48%) e `Mas Vnr Type` (60.58%). No caso Ames Housing, varias ausencias parecem representar inexistencia do atributo, como sucede com `Pool QC`, `Alley`, `Fence` e varias variaveis de garagem e cave. Ainda assim, a classificacao MCAR, MAR ou MNAR deve ser vista como hipotese analitica e nao como certeza empirica sem estudo adicional.

## 5. Analise univariada

Foram analisadas distribuicoes numericas com recurso a mediana, IQR, assimetria e deteccao de outliers pelo criterio do IQR. A variavel `SalePrice` revelou mediana de 160000, IQR de 84000, assimetria de 1.7435 e 137 outliers pelo criterio do IQR. `Lot Area` apresentou assimetria muito elevada (12.8209) e 127 outliers, o que confirma uma forte cauda direita. `Gr Liv Area` tambem mostrou assimetria positiva (1.2741). Nas variaveis categoricas, `Neighborhood` foi a de maior cardinalidade (28 categorias), com `NAmes` como categoria mais frequente e sete categorias raras com frequencia ate 1%.

## 6. Associacoes e dependencias

As relacoes foram estudadas por tipo de variavel:

- numeric-numeric: correlacoes de Pearson e Spearman com foco em `SalePrice`;
- categorical-numeric: comparacao de medianas de `SalePrice` por categoria;
- categorical-categorical: matriz de associacao com V de Cramer.

A discussao distingue correlacao, associacao e dependencia, e inclui uma verificacao simples de multicolinearidade entre preditores numericos relevantes. Em termos numeric-numeric, as maiores correlacoes de Pearson com `SalePrice` foram observadas em `Overall Qual` (0.7993), `Gr Liv Area` (0.7068), `Garage Cars` (0.6479), `Garage Area` (0.6404) e `Total Bsmt SF` (0.6323). Em Spearman, `Overall Qual` manteve-se como a relacao monotona mais forte (0.8088). No plano categorical-numeric, bairros como `StoneBr`, `NridgHt` e `NoRidge` apresentaram medianas de `SalePrice` particularmente elevadas. Na associacao categorical-categorical, o V de Cramer indicou associacao moderada entre `MS Zoning` e `Neighborhood` (0.536). A verificacao de multicolinearidade mostrou VIF mais alto em `1st Flr SF` (3.325) e `Total Bsmt SF` (3.176), sem sinal de colinearidade extrema nesta selecao.

## 7. Estrategia de divisao e baseline

Foi adotada uma divisao treino-validacao-teste para separar ajuste, comparacao metodologica e avaliacao final, com 2051 observacoes em treino, 439 em validacao e 440 em teste. As baselines de regressao usam previsoes constantes baseadas na media e na mediana de `SalePrice` no treino, permitindo interpretar MAE, RMSE e R² como referencias minimas. Na validacao, a baseline da media obteve MAE de 61420.271, RMSE de 82974.175 e R² de -0.005; a baseline da mediana obteve MAE de 60259.923, RMSE de 86364.453 e R² de -0.089.

## 8. Primeiro modelo de regressao

O primeiro modelo utiliza uma pipeline com:

- imputacao mediana para variaveis numericas;
- imputacao da categoria `Missing` para variaveis categoricas;
- one-hot encoding para categoricas;
- standardizacao nas numericas;
- regressao Ridge como primeira opcao linear regularizada.

Esta escolha e coerente com o objetivo da entrega: um modelo simples, justificavel e avaliado de forma honesta, sem introduzir PCA. O modelo Ridge alcançou, em validacao, MAE de 15374.810, RMSE de 22292.938 e R² de 0.927. No conjunto de teste, obteve MAE de 16731.808, RMSE de 30442.654 e R² de 0.871. Face a baseline da media, a melhoria e substantiva e confirma que mesmo uma pipeline linear simples produz um primeiro referencial forte para o caso Ames Housing.

## 9. Limitacoes

Esta entrega nao pretende esgotar o potencial do caso Ames Housing. Permanecem limitacoes importantes:

- o tratamento dos missing values e introdutorio e nao exaustivo;
- nao ha estudo causal;
- nao ha exploracao extensa de engenharia de features;
- a modelacao permanece num primeiro nivel metodologico;
- alguns bairros com medianas muito elevadas possuem baixo numero de observacoes, pelo que a leitura descritiva deve ser prudente.

## 10. Conclusao

O trabalho organiza uma primeira entrega academica coerente para o caso Ames Housing, respeitando a sequencia pedagogica do curso: compreensao do dataset, qualidade dos dados, distribuicoes, associacoes, disciplina de avaliacao e primeiro modelo de regressao.