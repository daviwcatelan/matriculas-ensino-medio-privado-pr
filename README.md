# Determinantes das Matrículas do Ensino Médio Privado no Paraná

## Visão Geral

Este projeto tem como objetivo analisar os fatores que influenciam a expansão do ensino médio privado nos municípios do Paraná, utilizando dados anuais no período de 2015 a 2024.

A análise combina variáveis econômicas, demográficas e estruturais do mercado educacional, com aplicação de modelos econométricos de dados em painel.

---

## Objetivo

Investigar os principais determinantes das matrículas no ensino médio privado, com foco em três dimensões:

- Capacidade econômica (PIB per capita)
- Demografia (população de 15 a 19 anos)
- Estrutura do mercado educacional (participação prévia do ensino médio privado)

---

## Metodologia

Foram estimados modelos econométricos com dados em painel municipal.

### Modelos utilizados

- Regressão linear (OLS)
- OLS com erros robustos (HC1)
- Efeitos fixos por município
- Efeitos fixos por município e ano

### Variável dependente

- ln_QT_MAT_MED_PRIVADO: logaritmo das matrículas no ensino médio privado

### Variáveis explicativas

- ln_PIBpc_lag: log do PIB per capita (defasado)
- Pop15_19: população de 15 a 19 anos
- share_privado_med_lag1: participação do ensino médio privado no período anterior

---

## Testes Econométricos

Foram realizados testes para validação do modelo:

- Heterocedasticidade (Breusch-Pagan)  
  → Evidência de heterocedasticidade, corrigida com erros robustos

- Multicolinearidade (VIF)  
  → Não foi identificada colinearidade relevante entre as variáveis

- Poolability test  
  → Rejeição do modelo pooled, indicando a necessidade de efeitos fixos

---

## Resultados do Modelo de Efeitos Fixos

O modelo com efeitos fixos por município e ano apresentou os seguintes resultados principais:

- ln_PIBpc_lag: 0.1592 (p-valor = 0.0046)  
- Pop15_19: 0.0000209 (p-valor = 0.0148)  
- share_privado_med_lag1: 12.927 (p-valor < 0.001)  

O modelo apresenta R² within de 0.284, indicando capacidade explicativa relevante considerando a estrutura de dados em painel.

### Interpretação dos Coeficientes

- PIB per capita (log)  
  Um aumento de 1% no PIB per capita está associado a um aumento de aproximadamente 0.16% nas matrículas privadas, indicando que a renda exerce influência positiva sobre a demanda por ensino privado.

- População de 15 a 19 anos  
  A população jovem apresenta efeito positivo e estatisticamente significativo, refletindo o impacto direto da base demográfica sobre o volume de matrículas.

- Share privado defasado  
  O coeficiente elevado e altamente significativo indica forte persistência estrutural: municípios com maior presença prévia do ensino privado tendem a manter e expandir essa participação ao longo do tempo.

---

## Interpretação Geral

Os resultados sugerem que a expansão do ensino médio privado não depende apenas do crescimento econômico.

Além da renda, fatores como a estrutura já existente do mercado educacional e a evolução da população jovem desempenham papel central.

> O ensino privado não cresce do zero — ele cresce onde já é forte.

---

## Considerações Metodológicas

- O uso de efeitos fixos permite controlar características não observadas dos municípios
- A inclusão de efeitos fixos de tempo controla choques macroeconômicos e institucionais
- A utilização de variáveis defasadas reduz problemas de simultaneidade

---

## Dados

As variáveis utilizadas foram construídas a partir de diferentes fontes oficiais:

- Matrículas escolares: Microdados do Censo Escolar (INEP)
- PIB municipal: Contas Regionais do IBGE (valores deflacionados a preços de 2010)
- População: Estimativas populacionais do DATASUS 

O PIB per capita foi calculado a partir do PIB municipal em termos reais, garantindo comparabilidade ao longo do tempo.

A base final resulta de um processo próprio de coleta, integração e tratamento dos dados.

Por esse motivo, os dados não estão disponibilizados neste repositório.

---

## Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Statsmodels
- Linearmodels

---

## Observações Finais

Este projeto faz parte de um estudo mais amplo sobre a dinâmica do ensino privado e suas perspectivas futuras, incluindo análises de cenários e previsões.
