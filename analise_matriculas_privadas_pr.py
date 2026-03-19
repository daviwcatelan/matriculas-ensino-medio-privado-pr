# ============================================================
# PROJETO: MATRÍCULAS PRIVADAS NO ENSINO MÉDIO - PARANÁ
# Etapa 1 - Preparação da base e estimação dos modelos
# ============================================================

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import statsmodels.stats.api as sms

from linearmodels.panel import PanelOLS
from statsmodels.stats.outliers_influence import variance_inflation_factor


# ------------------------------------------------------------
# 1. Leitura da base
# ------------------------------------------------------------

base_completa = pd.read_excel("data/BaseFinal.xlsx")

# ------------------------------------------------------------
# 2. Seleção e organização inicial da base
# ------------------------------------------------------------

colunas = [
    "ANO",
    "CO_MUNICIPIO",
    "NO_MUNICIPIO",
    "QT_MAT_MED_PRIVADO",
    "PIBpc_lag",
    "Pop15_19",
    "share_privado_med_lag1",
    "QT_MAT_FUND_AF_PRIVADO"
]

base = (
    base_completa[colunas]
    .copy()
    .sort_values(["CO_MUNICIPIO", "ANO"])
    .reset_index(drop=True)
)

duplicados = base.duplicated(subset=["CO_MUNICIPIO", "ANO"]).sum()
print(f"Número de duplicidades município-ano: {duplicados}")


# ------------------------------------------------------------
# 3. Construção das variáveis
# ------------------------------------------------------------

base["QT_MAT_FUND_AF_PRIVADO_lag1"] = (
    base.groupby("CO_MUNICIPIO")["QT_MAT_FUND_AF_PRIVADO"].shift(1)
)

base["ln_QT_MAT_MED_PRIVADO"] = np.log(base["QT_MAT_MED_PRIVADO"] + 1)
base["ln_PIBpc_lag"] = np.log(base["PIBpc_lag"])


# ------------------------------------------------------------
# 4. Base analítica
# ------------------------------------------------------------

base = base[
    [
        "ANO",
        "CO_MUNICIPIO",
        "NO_MUNICIPIO",
        "QT_MAT_MED_PRIVADO",
        "ln_QT_MAT_MED_PRIVADO",
        "PIBpc_lag",
        "ln_PIBpc_lag",
        "Pop15_19",
        "share_privado_med_lag1",
        "QT_MAT_FUND_AF_PRIVADO",
        "QT_MAT_FUND_AF_PRIVADO_lag1"
    ]
].copy()

print(f"\nDimensões da base analítica: {base.shape}")

print("\nValores ausentes por coluna:")
print(base.isna().sum())

print("\nEstatísticas descritivas:")
print(
    base[
        [
            "QT_MAT_MED_PRIVADO",
            "ln_QT_MAT_MED_PRIVADO",
            "PIBpc_lag",
            "ln_PIBpc_lag",
            "Pop15_19",
            "share_privado_med_lag1",
            "QT_MAT_FUND_AF_PRIVADO_lag1"
        ]
    ].describe()
)


# ------------------------------------------------------------
# 5. Remoção de valores ausentes
# ------------------------------------------------------------

base_modelo = base.dropna().copy()

print(f"\nDimensões após remoção de missings: {base_modelo.shape}")

print("\nValores ausentes após limpeza:")
print(base_modelo.isna().sum())


# ------------------------------------------------------------
# 6. Modelo OLS
# ------------------------------------------------------------

formula_ols = """
ln_QT_MAT_MED_PRIVADO ~ ln_PIBpc_lag + Pop15_19 + share_privado_med_lag1
"""

modelo_ols = smf.ols(formula=formula_ols, data=base_modelo).fit()

print("\n" + "=" * 70)
print("RESULTADOS DO MODELO OLS")
print("=" * 70)
print(modelo_ols.summary())


# ------------------------------------------------------------
# 7. Teste de heterocedasticidade
# ------------------------------------------------------------

teste_bp = sms.het_breuschpagan(modelo_ols.resid, modelo_ols.model.exog)
nomes_bp = ["LM Statistic", "LM-Test p-value", "F-Statistic", "F-Test p-value"]

print("\nTeste de Breusch-Pagan:")
for nome, valor in zip(nomes_bp, teste_bp):
    print(f"{nome}: {valor}")


# ------------------------------------------------------------
# 8. OLS com erros robustos
# ------------------------------------------------------------

modelo_ols_robusto = smf.ols(formula=formula_ols, data=base_modelo).fit(cov_type="HC1")

print("\n" + "=" * 70)
print("RESULTADOS DO OLS COM ERROS ROBUSTOS (HC1)")
print("=" * 70)
print(modelo_ols_robusto.summary())


# ------------------------------------------------------------
# 9. Multicolinearidade
# ------------------------------------------------------------

X_ols = modelo_ols.model.exog
nomes_variaveis = modelo_ols.model.exog_names

vif = pd.DataFrame({
    "Variável": nomes_variaveis,
    "VIF": [variance_inflation_factor(X_ols, i) for i in range(X_ols.shape[1])]
})

print("\nFatores de inflação da variância (VIF):")
print(vif)


# ------------------------------------------------------------
# 10. Modelo com efeitos fixos
# ------------------------------------------------------------

base_painel = base_modelo.set_index(["CO_MUNICIPIO", "ANO"])

y = base_painel["ln_QT_MAT_MED_PRIVADO"]
X_fe = base_painel[["ln_PIBpc_lag", "Pop15_19", "share_privado_med_lag1"]]
X_fe = sm.add_constant(X_fe)

modelo_fe = PanelOLS(
    y,
    X_fe,
    entity_effects=True,
    time_effects=True
)

resultado_fe = modelo_fe.fit(cov_type="robust")

print("\n" + "=" * 70)
print("RESULTADOS DO MODELO DE EFEITOS FIXOS")
print("=" * 70)
print(resultado_fe.summary)