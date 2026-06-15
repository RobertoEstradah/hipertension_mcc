# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

Hypertension risk prediction on the Mexican ENSANUT health survey dataset. Binary target: `riesgo_hipertension`. Raw data: 4,363 records × 35 features, index column `FOLIO_I`, encoded `latin1`.

## Executing Notebooks

Run a single notebook without opening Jupyter:
```
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 notebooks/<name>.ipynb
```

Notebooks must run in numeric order — each depends on CSV/PKL outputs from prior ones. NB09-NB12 only depend on NB02's cleaned CSV and NB08's metrics, so they can be re-run independently of NB03-NB07.

## Notebook Pipeline

| # | Notebook | Key output |
|---|----------|------------|
| 01 | `01_eda_analisis_exploratorio.ipynb` | EDA figures |
| 02 | `02_prep_limpieza_datos.ipynb` | `data/cleaned/Hipertension_Arterial_Mexico_Limpio.csv`, `results/models/transformer_yeo_johnson.pkl` |
| 03 | `03_prep_bootstrapping.ipynb` | IC 95% figures (B=5,000) |
| 04 | `04_prep_reduccion_pca.ipynb` | `data/cleaned/Hipertension_PCA.csv` |
| 05 | `05_prep_transformacion.ipynb` | `data/cleaned/datos_hipertension_transformados.csv` (120-pt subsample) |
| 06 | `06_mod_seleccion_features.ipynb` | `data/cleaned/Hipertension_features_seleccionadas.csv`, `features_ranking.csv` |
| 07 | `07_mod_entrenamiento.ipynb` | `results/models/*.pkl`, `data/cleaned/comparativa_modelos.csv` |
| 08 | `08_eval_modelos.ipynb` | `data/cleaned/metricas_finales.csv`, ROC/PR figures |
| 09 | `09_stat_teorema_limite_central.ipynb` | TLC figures (n=1,2,5,10,30,100; B=10,000) |
| 10 | `10_stat_pruebas_hipotesis.ipynb` | Mann-Whitney/t-test results, p-value vs n figures |
| 11 | `11_stat_visualizacion.ipynb` | 7-chart visual portfolio + panel |
| 12 | `12_stat_investigacion_integradora.ipynb` | Summary figures; Excel if `openpyxl` installed, else CSVs in `results/metrics/` |

## Directory Layout

```
data/
  raw/       Hipertension_Arterial_Mexico.csv  (latin1, index_col=0)
  cleaned/   All processed CSVs

results/
  figures/   All PNG outputs (53 files after full run)
  metrics/   Summary CSVs and optional Excel
  models/    PKL files: transformer_yeo_johnson + 4 classifiers

notebooks/   12 numbered .ipynb files
src/         Reusable Python modules
reports/     reporte_hipertension.txt / .tex / .pdf
```

## Path Convention

All notebooks hardcode `BASE = Path("D:/MAESTRIA - EVIDENCIAS/Segundo semestre/Estadistica computacional/Proyectos/Hipertension")` and derive sub-paths from it. If the project is moved, update `BASE` in every notebook's second code cell (`*-rutas`).

Artifact locations (confirmed after full execution):
- Cleaned CSV → `data/cleaned/`
- Models/PKL → `results/models/`  ← **not** `data/cleaned/modelos/`
- Figures → `results/figures/`
- Metrics → `results/metrics/`

## Key Dataset Details

- `genero`: 1 = Hombre, 2 = Mujer
- `tension_arterial`: continuous; used to derive `riesgo_hipertension`
- `imc`: body mass index (derived, not raw)
- Column renaming dictionary (28 columns, e.g. `valor_colesterol_hdl` → `colesterol_hdl`) is defined in NB02 cell `nb02-renombre` and duplicated in NB05 cell `nb05-renombre`
- After winsorization + Yeo-Johnson (NB02), 24 of 34 biochemical variables collapse to std ≈ 0. NB04 filters to `cols_utiles` (std > 0.01) before PCA to avoid division-by-zero

## Feature Selection Result

Five methods (Pearson, Spearman, Chi-squared, Mutual Information, ANOVA) produce a consolidated normalized ranking. Features above threshold 0.30: `imc` (1.00), `peso` (0.89), `cintura` (0.41). `imc`/`peso` have Pearson r = 0.94 — both kept to let Random Forest handle the collinearity.

## Model Performance (test set, n=873)

| Model | Accuracy | Recall | ROC-AUC |
|-------|----------|--------|---------|
| Random Forest | 0.9049 | 0.9165 | 0.9088 |
| Arbol Decision | 0.9026 | 0.9130 | 0.9087 |
| KNN | 0.8809 | 0.9076 | 0.8903 |
| Regresion Logistica | 0.8419 | 0.9076 | 0.8877 |

Recall is the clinical priority (False Negatives = undiagnosed patient).

## Reusable Modules (`src/`)

```python
import sys
sys.path.insert(0, "../src")
from preprocessing import pipeline_completo
from models import construir_modelos
```

| Module | Key exports |
|--------|-------------|
| `utils.py` | `BASE`, `RAW_DIR`, `CLEANED_DIR`, `MODELS_DIR`, `FIGURES_DIR`, `load_raw()`, `load_clean()` |
| `preprocessing.py` | `pipeline_completo()`, `winsorizar_iqr()`, `imputar()`, `aplicar_yeo_johnson()` |
| `features.py` | `ranking_consolidado()`, `seleccionar_features(df, target, umbral=0.30)` |
| `models.py` | `construir_modelos()` → dict of 4 Pipelines (StandardScaler + LR/DT/RF/KNN) |
| `evaluation.py` | `tabla_metricas()`, `plot_matrices_confusion()`, `plot_curvas_roc()`, `plot_importancia_features()` |

## Known Issues / Notes

- **NB05 palette bug (fixed):** `sns.boxplot(hue='Grupo', palette=...)` requires string keys matching the hue values (`'Sin riesgo'`, `'Con riesgo'`), not integer keys. A `colores_str` dict is used for the boxplot; `colores` (int keys) is kept for histogram/bar plots.
- **NB12 Excel export:** Requires `openpyxl` (`pip install openpyxl`). Without it, the notebook falls back silently to individual CSVs in `results/metrics/`.
- **zmq warning on Windows:** `Proactor event loop does not implement add_reader` — cosmetic warning from pyzmq on Python 3.14/Windows, does not affect execution.

## Environment

- Python 3.14 at `C:\Users\rober\AppData\Local\Programs\Python\Python314\`
- Core packages: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `scipy`, `joblib`
- Optional: `openpyxl` (NB12 Excel export)
- LaTeX: MiKTeX at `C:\Program Files\MiKTeX\miktex\bin\x64\`. Compile reports from a path without spaces (copy `.tex` to `C:\Temp\`, compile, copy `.pdf` back) due to `fflush` bug with long paths.
- R script `notebooks/mineria.r` is standalone (PimaIndiansDiabetes dataset, not ENSANUT). Requires `FSelector`, `caret`, `RWeka`, `class`, `mlbench`.
