# Predicción de Riesgo de Hipertensión Arterial
### Estadística Computacional — Maestría en Ciencia de Datos  
**Dataset:** ENSANUT (Encuesta Nacional de Salud y Nutrición, México)  
**Target:** `riesgo_hipertension` (binario: 0 = sin riesgo, 1 = con riesgo)  
**Registros:** 4,363 pacientes × 35 variables clínicas y antropométricas

---

## Estructura del repositorio

```
Hipertension/
│
├── Notebooks/                                              # Pipeline principal
│   ├── 01_eda_analisis_exploratorio.ipynb                 # ✅ [Data Understanding] EDA, nulos, correlaciones
│   ├── 02_prep_limpieza_datos.ipynb                       # ✅ [Data Preparation] Imputación, winsorización, Yeo-Johnson
│   ├── 03_prep_bootstrapping.ipynb                        # ✅ [Data Preparation] Bootstrapping sobre datos limpios
│   ├── 04_prep_reduccion_pca.ipynb                        # ✅ [Data Preparation] PCA (scree plot, biplot, proyección 3D)
│   ├── 05_prep_transformacion.ipynb                       # ✅ [Data Preparation] Submuestra 120 pts, grupo_edad
│   ├── 06_mod_seleccion_features.ipynb                    # ✅ [Modeling] Pearson/Spearman/Chi²/MI/ANOVA
│   ├── 07_mod_entrenamiento.ipynb                         # ✅ [Modeling] LR, DT, RF, KNN + CV 5-fold
│   ├── 08_eval_modelos.ipynb                              # ✅ [Evaluation] ROC, PR, conf. matrix, métricas
│   ├── 09_stat_teorema_limite_central.ipynb               # ✅ [Theory] TLC aplicado a 3 variables
│   ├── 10_stat_pruebas_hipotesis.ipynb                    # ✅ [Theory] t-test, Mann-Whitney, efecto n
│   ├── 11_stat_visualizacion.ipynb                        # ✅ [Theory] Portafolio de visualizaciones
│   ├── 12_stat_investigacion_integradora.ipynb            # ✅ [Theory] Proyecto integrador + export Excel
│   └── mineria.r                                          # R: chi² + KNN sobre PimaIndiansDiabetes
│
├── src/                                                   # Módulos Python reutilizables
│   ├── utils.py                                           # Rutas, constantes, helpers
│   ├── preprocessing.py                                   # Limpieza, imputación, winsorización
│   ├── features.py                                        # Selección de características
│   ├── models.py                                          # Definición de pipelines de modelos
│   └── evaluation.py                                      # Métricas, gráficas de evaluación
│
├── Data/
│   ├── raw/
│   │   └── Hipertension_Arterial_Mexico.csv               # ENSANUT raw (latin1, index=FOLIO_I)
│   └── cleaned/                                           # Artefactos generados por el pipeline
│       ├── Hipertension_Arterial_Mexico_Limpio.csv        # Post notebook 02
│       ├── transformer_yeo_johnson.pkl                    # PowerTransformer (notebook 02)
│       ├── Hipertension_PCA.csv                           # Post notebook 04
│       ├── datos_hipertension_transformados.csv           # Submuestra 120 pts (notebook 05)
│       ├── Hipertension_features_seleccionadas.csv        # Post notebook 06
│       ├── features_ranking.csv                           # Ranking consolidado (4 métodos)
│       ├── comparativa_modelos.csv                        # Accuracy + AUC por modelo (notebook 07)
│       ├── metricas_finales.csv                           # Precision, Recall, F1, AUC (notebook 08)
│       └── modelos/                                       # Modelos entrenados (.pkl)
│
├── results/
│   ├── figures/                                           # Gráficas exportadas (PNG/SVG)
│   └── metrics/                                           # Tablas de métricas en CSV
│
├── reports/                                               # Reporte final / presentación
│
├── environment.yml                                        # Entorno Conda reproducible
├── .gitignore
├── CLAUDE.md                                              # Guía para Claude Code
└── README.md                                              # Este archivo
```

---

## Pipeline de ejecución

Los notebooks deben ejecutarse en orden. Cada uno depende del CSV/PKL generado por el anterior.

```
01 → 02 → 03
          ↓
          04 → 06 → 07 → 08
          ↓
          05  (submuestra para clase)
```

---

## Instalación del entorno

```bash
conda env create -f environment.yml
conda activate hipertension
jupyter lab
```

---

## Notas sobre los datos

- **Codificación:** `latin1`  — necesaria para caracteres especiales del CSV original
- **Índice:** `FOLIO_I` — clave de encuesta (ej. `2022_01001004`)
- **Ceros inválidos:** en `estatura`, `tension_arterial`, `cintura`, etc. se reemplazan por `NaN` antes de imputar
- **Variable `imc`:** es derivada (`masa_corporal` renombrada), no calculada en el proyecto
- **`genero`:** 1 = Hombre, 2 = Mujer
