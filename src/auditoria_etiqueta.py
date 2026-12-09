"""Revisa de qué depende la etiqueta riesgo_hipertension.

El autor del dataset publicó en Kaggle la regla con la que la creó:
https://www.kaggle.com/datasets/frederickfelix/hipertensin-arterial-mxico/discussion/467520

Uso (desde la raíz del repositorio):
    python src/auditoria_etiqueta.py
"""
import pandas as pd
from sklearn.metrics import roc_auc_score

from utils import CLEAN_FILE, RAW_FILE, TARGET

# Datos limpios: cuánto separa cada variable las clases por sí sola
df = pd.read_csv(CLEAN_FILE)
y = df[TARGET]
print(f"Registros: {len(df)} | clase 1 (con riesgo): {y.mean():.1%}")
for col in ["imc", "peso", "cintura", "tension_arterial"]:
    print(f"ROC AUC de {col} sola: {roc_auc_score(y, df[col]):.3f}")

# CSV original: la regla publicada, con los nombres de columna de este CSV
d = pd.read_csv(RAW_FILE, encoding="latin1")
y = d[TARGET]
tension_imc = (d.tension_arterial > 100) & (d.masa_corporal > 24)
otros = (
    (d.sexo == 1) & (d.valor_colesterol_hdl < 50) & (d.valor_colesterol_ldl > 100) & (d.valor_colesterol_total > 200)
    | (d.resultado_glucosa > 100) & (d.valor_hemoglobina_glucosilada > 6.5) & (d.concentracion_hemoglobina > 15.5)
    | (d.valor_acido_urico > 6.0) & (d.valor_creatina > 1.1) & (d.valor_insulina > 10)
    & (d.valor_proteinac_reactiva > 1) & (d.valor_trigliceridos > 130)
    | (d.valor_albumina < 3.5) & (d.valor_transferrina < 2.1) & (d.valor_vitamina_bdoce < 200) & (d.valor_vitamina_d < 30)
    & (d.valor_ferritina < 25) & (d.valor_folato < 15) & (d.valor_homocisteina < 15)
    | (d.sueno_horas < 100) & (d.segundamedicion_cintura > 98) & (d.actividad_total < 180)
)
for nombre, regla in [
    ("Regla publicada", (d.edad > 40) & tension_imc | otros),
    ("Solo tension > 100 e IMC > 24, sin edad", tension_imc),
]:
    print(f"{nombre}: coincide en {(regla == y).mean():.1%} | marca 1 donde la etiqueta dice 0: {(regla & (y == 0)).sum()}"
          f" | casos con riesgo que no explica: {(~regla & (y == 1)).sum()}")
print(f"Tension arterial > 100: {(d.tension_arterial > 100).mean():.1%} de los registros")
imc1 = d.masa_corporal == 1
print(f"IMC = 1: {imc1.sum()} registros ({imc1.mean():.1%}), {(y[imc1] == 0).mean():.0%} con etiqueta 0")
