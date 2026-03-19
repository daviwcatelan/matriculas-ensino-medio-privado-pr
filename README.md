# 📊 Determinantes do Ensino Médio Privado no Paraná

## 📌 Visão Geral

Este projeto tem como objetivo analisar os fatores que influenciam a expansão do ensino médio privado nos municípios do Paraná, utilizando dados anuais no período de 2015 a 2024.

A análise combina variáveis econômicas, demográficas e estruturais do mercado educacional, com aplicação de modelos econométricos de dados em painel.

---

## 🎯 Objetivo

Investigar os principais determinantes das matrículas no ensino médio privado, com foco em três dimensões:

- Capacidade econômica (PIB per capita)
- Demografia (população jovem)
- Estrutura do mercado educacional (participação prévia do ensino privado)

---

## 🧠 Metodologia

Foram estimados modelos econométricos com dados em painel municipal:

### 🔹 Modelos utilizados

- Regressão linear (OLS)
- OLS com erros robustos (HC1)
- Efeitos fixos por município
- Efeitos fixos por município e ano

### 🔹 Variável dependente

- ln_QT_MAT_MED_PRIVADO: logaritmo das matrículas no ensino médio privado

### 🔹 Variáveis explicativas

- ln_PIBpc_lag: log do PIB per capita (defasado)
- Pop15_19: população de 15 a 19 anos
- share_privado_med_lag1: participação do ensino privado no período anterior

---

## 🧪 Testes Econométricos

Foram realizados testes para validação do modelo:

- Heterocedasticidade (Breusch-Pagan)  
  → Evidência de heterocedasticidade, corrigida com erros robustos

- Multicolinearidade (VIF)  
  → Não foi identificada colinearidade relevante entre as variáveis

- Poolability test  
  → Rejeição do modelo pooled, indicando a necessidade de efeitos fixos

---

## 📈 Principais Resultados

O modelo final com efeitos fixos por município e ano indica que:

- Renda (PIB per capita) possui efeito positivo e estatisticamente significativo  
  → Municípios que se tornam mais ricos tendem a apresentar crescimento no ensino privado

- População jovem (15–19 anos) influencia positivamente as matrículas  
  → A dinâmica demográfica é determinante para a demanda educacional

- Estrutura prévia do ensino privado é o principal fator associado  
  → Municípios com maior presença do ensino privado tendem a manter e expandir esse padrão

---

## 🧠 Interpretação

Os resultados sugerem que a expansão do ensino médio privado não depende apenas do crescimento econômico.

Além da renda, fatores como a estrutura já existente do mercado educacional e a evolução da população jovem desempenham papel central.

> O ensino privado não cresce do zero — ele cresce onde já é forte.

---

## 📊 Considerações Metodológicas

- O uso de efeitos fixos permite controlar características não observadas dos municípios
- A inclusão de efeitos fixos de tempo controla choques macroeconômicos e institucionais
- A utilização de variáveis defasadas reduz problemas de simultaneidade

---

## 📦 Dados

A base de dados utilizada neste projeto não está disponibilizada neste repositório, pois envolve trabalho próprio de coleta, consolidação e tratamento de múltiplas fontes.

O script completo de preparação, modelagem e análise foi mantido para fins de transparência metodológica.

---

## ⚙️ Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Statsmodels
- Linearmodels

---

## 🚀 Observações Finais

Este projeto faz parte de um estudo mais amplo sobre a dinâmica do ensino privado e suas perspectivas futuras, incluindo análises de cenários e previsões.
