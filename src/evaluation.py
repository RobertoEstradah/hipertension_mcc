"""
Funciones de evaluación de modelos y generación de gráficas.
Extraído del notebook 08_evaluacion_de_modelos.ipynb.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score,
    confusion_matrix, ConfusionMatrixDisplay,
    RocCurveDisplay, PrecisionRecallDisplay,
)

COLORES = ["steelblue", "darkorange", "seagreen", "tomato"]


def tabla_metricas(modelos: dict, X_test, y_test) -> pd.DataFrame:
    """
    Calcula Accuracy, Precision, Recall, F1 y ROC-AUC para cada modelo.

    Parameters
    ----------
    modelos : dict {nombre: pipeline ya entrenado}
    """
    filas = []
    for nombre, modelo in modelos.items():
        y_pred = modelo.predict(X_test)
        y_prob = modelo.predict_proba(X_test)[:, 1]
        filas.append({
            "Modelo":    nombre,
            "Accuracy":  round(accuracy_score(y_test, y_pred),  4),
            "Precision": round(precision_score(y_test, y_pred), 4),
            "Recall":    round(recall_score(y_test, y_pred),    4),
            "F1":        round(f1_score(y_test, y_pred),        4),
            "ROC_AUC":   round(roc_auc_score(y_test, y_prob),   4),
        })
    return pd.DataFrame(filas).sort_values("ROC_AUC", ascending=False)


def plot_matrices_confusion(modelos: dict, X_test, y_test) -> plt.Figure:
    """Retorna figura 2×2 con las matrices de confusión de todos los modelos."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    for ax, (nombre, modelo) in zip(axes.flatten(), modelos.items()):
        cm = confusion_matrix(y_test, modelo.predict(X_test))
        ConfusionMatrixDisplay(
            confusion_matrix=cm,
            display_labels=["Sin riesgo", "Con riesgo"]
        ).plot(ax=ax, colorbar=False, cmap="Blues")
        ax.set_title(nombre, fontsize=12)
    fig.suptitle("Matrices de Confusión — Conjunto de Test", fontsize=14, y=1.02)
    fig.tight_layout()
    return fig


def plot_curvas_roc(modelos: dict, X_test, y_test) -> plt.Figure:
    """Retorna figura con curvas ROC superpuestas para todos los modelos."""
    fig, ax = plt.subplots(figsize=(9, 7))
    for (nombre, modelo), color in zip(modelos.items(), COLORES):
        y_prob = modelo.predict_proba(X_test)[:, 1]
        RocCurveDisplay.from_predictions(y_test, y_prob, name=nombre, color=color, ax=ax)
    ax.plot([0, 1], [0, 1], "k--", label="Aleatorio (AUC=0.50)")
    ax.set_title("Curvas ROC — Comparativa de Modelos", fontsize=13)
    ax.legend(loc="lower right")
    fig.tight_layout()
    return fig


def plot_importancia_features(modelos: dict, feature_names: list) -> plt.Figure:
    """
    Retorna figura con importancia de features para los modelos basados en árboles.
    Solo funciona con Arbol_Decision y Random_Forest.
    """
    modelos_arbol = {k: v for k, v in modelos.items()
                     if k in ("Arbol_Decision", "Random_Forest")}
    fig, axes = plt.subplots(1, len(modelos_arbol), figsize=(16, 6))
    if len(modelos_arbol) == 1:
        axes = [axes]
    for ax, (nombre, modelo) in zip(axes, modelos_arbol.items()):
        imp = pd.Series(
            modelo.named_steps["clf"].feature_importances_, index=feature_names
        ).sort_values(ascending=True)
        imp.tail(15).plot(kind="barh", ax=ax, color="steelblue", edgecolor="black")
        ax.set_title(f"Importancia de Features\n{nombre}", fontsize=12)
        ax.set_xlabel("Importancia (Gini)")
    fig.tight_layout()
    return fig
