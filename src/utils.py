"""
Utilidades compartidas: rutas del proyecto, constantes y helpers de visualización.
"""
from pathlib import Path

# ── Rutas ─────────────────────────────────────────────────────────────────────
BASE_DIR     = Path("D:/MAESTRIA - EVIDENCIAS/Segundo semestre/Estadistica computacional/Proyectos/Hipertension")
DATA_DIR     = BASE_DIR / "Data" / "raw" / "raw"
DATA_NEW_DIR = BASE_DIR / "Data" / "raw" / "cleaned"
MODELS_DIR   = DATA_NEW_DIR / "modelos"
RESULTS_DIR  = BASE_DIR / "results"
FIGURES_DIR  = RESULTS_DIR / "figures"
METRICS_DIR  = RESULTS_DIR / "metrics"

# ── Constantes del dataset ────────────────────────────────────────────────────
TARGET      = "riesgo_hipertension"
RAW_FILE    = DATA_DIR / "Hipertension_Arterial_Mexico.csv"
CLEAN_FILE  = DATA_NEW_DIR / "Hipertension_Arterial_Mexico_Limpio.csv"
PCA_FILE    = DATA_NEW_DIR / "Hipertension_PCA.csv"
FEAT_FILE   = DATA_NEW_DIR / "Hipertension_features_seleccionadas.csv"

RANDOM_STATE = 42

# Columnas donde 0 es físicamente imposible → se reemplazan por NaN en limpieza
COLS_NO_ZERO = [
    "estatura", "estatura_2",
    "tension_arterial",
    "peso", "peso_2",
    "edad", "imc",
    "cintura", "cintura_2",
    "pantorrilla", "distancia_rodilla_talon",
]

# Diccionario de renombrado (raw → limpio)
RENAME_MAP = {
    "sexo":                              "genero",
    "concentracion_hemoglobina":         "hemoglobina",
    "temperatura_ambiente":              "temperatura",
    "valor_acido_urico":                 "acido_urico",
    "valor_albumina":                    "albumina",
    "valor_colesterol_hdl":              "colesterol_hdl",
    "valor_colesterol_ldl":              "colesterol_ldl",
    "valor_colesterol_total":            "colesterol_total",
    "valor_creatina":                    "creatina",
    "resultado_glucosa":                 "glucosa",
    "valor_insulina":                    "insulina",
    "valor_trigliceridos":               "trigliceridos",
    "resultado_glucosa_promedio":        "glucosa_promedio",
    "valor_hemoglobina_glucosilada":     "hba1c",
    "valor_ferritina":                   "ferritina",
    "valor_folato":                      "folato",
    "valor_homocisteina":                "homocisteina",
    "valor_proteinac_reactiva":          "pcr",
    "valor_transferrina":                "transferrina",
    "valor_vitamina_bdoce":              "vitamina_b12",
    "valor_vitamina_d":                  "vitamina_d",
    "medida_cintura":                    "cintura",
    "segundamedicion_peso":              "peso_2",
    "segundamedicion_estatura":          "estatura_2",
    "segundamedicion_cintura":           "cintura_2",
    "circunferencia_de_la_pantorrilla":  "pantorrilla",
    "masa_corporal":                     "imc",
    "sueno_horas":                       "horas_sueno",
}


def load_raw() -> "pd.DataFrame":
    """Carga el CSV crudo con la codificación y el índice correctos."""
    import pandas as pd
    return pd.read_csv(str(RAW_FILE), encoding="latin1", index_col=0)


def load_clean() -> "pd.DataFrame":
    """Carga el dataset ya limpio generado por el notebook 02."""
    import pandas as pd
    return pd.read_csv(str(CLEAN_FILE))


def save_figure(fig, filename: str, dpi: int = 100) -> None:
    """Guarda una figura en results/figures/."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(FIGURES_DIR / filename), dpi=dpi, bbox_inches="tight")


def save_metrics(df: "pd.DataFrame", filename: str) -> None:
    """Guarda un DataFrame de métricas en results/metrics/."""
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(str(METRICS_DIR / filename), index=False)
