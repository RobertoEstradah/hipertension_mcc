"""
Funciones de limpieza y preprocesamiento.
Extraídas del notebook 02_Limpieza_de_datos.ipynb.
"""
import numpy as np
import pandas as pd
import joblib
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import PowerTransformer

from utils import RENAME_MAP, COLS_NO_ZERO, DATA_NEW_DIR

# Variables con sesgo > 2 — candidatas a transformación Yeo-Johnson
COLS_TRANSFORMAR = [
    "glucosa", "insulina", "ferritina", "trigliceridos",
    "glucosa_promedio", "hba1c", "homocisteina", "pcr",
    "transferrina", "vitamina_b12", "creatina",
    "colesterol_hdl", "colesterol_total", "colesterol_ldl",
    "vitamina_d", "actividad_total",
]

# Variables con distribución simétrica → imputar por media
COLS_MEDIA = [
    "edad", "estatura", "estatura_2",
    "tension_arterial", "imc", "peso", "cintura",
]


def renombrar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica el diccionario de renombrado estándar del proyecto."""
    return df.rename(columns=RENAME_MAP)


def reemplazar_ceros_invalidos(df: pd.DataFrame) -> pd.DataFrame:
    """Reemplaza 0 por NaN en columnas donde ese valor es físicamente imposible."""
    df = df.copy()
    for col in COLS_NO_ZERO:
        if col in df.columns:
            df[col] = df[col].replace(0, np.nan)
    return df


def imputar(df: pd.DataFrame) -> pd.DataFrame:
    """
    Imputa valores faltantes:
      - Media    → variables simétricas (COLS_MEDIA)
      - Mediana  → resto de variables numéricas continuas
    """
    df = df.copy()
    cols_numericas = df.select_dtypes(include="number").columns.tolist()
    cols_mediana = [c for c in cols_numericas if c not in COLS_MEDIA]

    imp_media   = SimpleImputer(strategy="mean")
    imp_mediana = SimpleImputer(strategy="median")

    df[COLS_MEDIA]   = imp_media.fit_transform(df[COLS_MEDIA])
    df[cols_mediana] = imp_mediana.fit_transform(df[cols_mediana])
    return df


def winsorizar_iqr(df: pd.DataFrame, columna: str) -> pd.DataFrame:
    """Recorta outliers al límite IQR × 1.5 sin eliminar filas."""
    df = df.copy()
    Q1, Q3 = df[columna].quantile(0.25), df[columna].quantile(0.75)
    IQR = Q3 - Q1
    df[columna] = df[columna].clip(Q1 - 1.5 * IQR, Q3 + 1.5 * IQR)
    return df


def winsorizar_todo(df: pd.DataFrame, excluir: list = None) -> pd.DataFrame:
    """Aplica winsorización IQR a todas las variables numéricas continuas."""
    excluir = excluir or ["genero", "riesgo_hipertension"]
    cols = [c for c in df.select_dtypes(include="number").columns if c not in excluir]
    for col in cols:
        df = winsorizar_iqr(df, col)
    return df


def aplicar_yeo_johnson(df: pd.DataFrame, guardar: bool = True) -> pd.DataFrame:
    """
    Transforma las variables con sesgo fuerte usando Yeo-Johnson.
    Si guardar=True, serializa el transformer en Data_new/.
    """
    df = df.copy()
    cols = [c for c in COLS_TRANSFORMAR if c in df.columns]
    pt = PowerTransformer(method="yeo-johnson")
    df[cols] = pt.fit_transform(df[cols])
    if guardar:
        joblib.dump(pt, str(DATA_NEW_DIR / "transformer_yeo_johnson.pkl"))
    return df


def pipeline_completo(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ejecuta el pipeline de limpieza completo en orden:
      renombrar → ceros→NaN → imputar → winsorizar → Yeo-Johnson
    """
    df = renombrar_columnas(df)
    df = reemplazar_ceros_invalidos(df)
    df = imputar(df)
    df = winsorizar_todo(df)
    df = aplicar_yeo_johnson(df)
    return df
