"""Revisa de qué depende la etiqueta riesgo_hipertension (viene en el CSV de origen).

Uso (desde la raíz del repositorio):
    python src/auditoria_etiqueta.py
"""
import pandas as pd
from sklearn.metrics import roc_auc_score

from utils import CLEAN_FILE, TARGET

df = pd.read_csv(CLEAN_FILE)
y = df[TARGET]
print(f"Registros: {len(df)} | clase 1 (con riesgo): {y.mean():.1%}")
for col in ["imc", "peso", "cintura", "tension_arterial"]:
    print(f"ROC AUC de {col} sola: {roc_auc_score(y, df[col]):.3f}")
imc25 = df["imc"] >= 25
print(f"IMC >= 25: {y[imc25].mean():.1%} con riesgo (n = {imc25.sum()})")
print("Tension arterial media por clase:", df.groupby(TARGET)["tension_arterial"].mean().round(1).to_dict())
