# Riesgo de hipertensión arterial con datos de la ENSANUT

Proyecto del curso de Estadística Computacional (maestría). Usa 4,363 registros de la Encuesta Nacional de Salud y Nutrición (ENSANUT) de México, con 35 variables clínicas y antropométricas, y compara cuatro clasificadores para la variable `riesgo_hipertension` (0 = sin riesgo, 1 = con riesgo).

## Resultados

Los modelos usan las tres variables que eligió la selección de variables (notebook 06): `imc`, `peso` y `cintura`. La prueba es un 20 % estratificado de los datos (873 registros); la validación cruzada es estratificada, de 5 folds, sobre el 80 % de entrenamiento.

| Modelo | Accuracy en CV (media ± desv.) | Accuracy | Precision | Recall | F1 | ROC AUC |
|---|---|---|---|---|---|---|
| Random Forest | 0.883 ± 0.006 | 0.905 | 0.935 | 0.916 | 0.926 | 0.909 |
| Árbol de decisión | 0.878 ± 0.007 | 0.903 | 0.934 | 0.913 | 0.924 | 0.909 |
| KNN | 0.871 ± 0.010 | 0.881 | 0.908 | 0.908 | 0.908 | 0.890 |
| Regresión logística | 0.834 ± 0.004 | 0.842 | 0.856 | 0.908 | 0.881 | 0.888 |

El 64.5 % de los registros es de la clase «con riesgo», así que un modelo que siempre prediga esa clase ya tendría un accuracy de 0.645. Las cifras salen de `results/metrics/metricas_finales.csv` y `results/metrics/comparativa_modelos.csv`.

![Curvas ROC de los cuatro modelos](results/figures/curvas_roc.png)

## Sobre la variable objetivo

`riesgo_hipertension` viene incluida en el CSV de origen: este repositorio no la construye y el archivo no documenta cómo se definió. Al revisarla:

- Depende sobre todo del IMC. El IMC solo separa las clases con un ROC AUC de 0.885, cerca del 0.909 del mejor modelo, y el 92.9 % de las personas con IMC de 25 o más está marcado «con riesgo».
- La tensión arterial medida casi no la separa: ROC AUC de 0.554, con medias de 122.5 (sin riesgo) y 125.2 (con riesgo).

Por eso los modelos predicen esta etiqueta, que sigue de cerca al IMC, y no hipertensión medida. El reporte (`reports/`) añade otra lectura: parte de las personas con hipertensión diagnosticada recibe tratamiento, y la etiqueta refleja ese estado clínico tratado. Las cifras de esta sección se reproducen con `python src/auditoria_etiqueta.py`.

## Notebooks

Se ejecutan en orden; cada uno usa los CSV o modelos que deja el anterior.

| Notebook | Contenido |
|---|---|
| `01_eda_analisis_exploratorio` | EDA: nulos, distribuciones y correlaciones |
| `02_prep_limpieza_datos` | Imputación, winsorización y Yeo-Johnson |
| `03_prep_bootstrapping` | Bootstrapping sobre los datos limpios |
| `04_prep_reduccion_pca` | PCA: scree plot, biplot y proyección 3D |
| `05_prep_transformacion` | Submuestra de 120 puntos y grupos de edad |
| `06_mod_seleccion_features` | Selección de variables con Pearson, Spearman, chi², información mutua y ANOVA |
| `07_mod_entrenamiento` | Regresión logística, árbol de decisión, Random Forest y KNN con CV de 5 folds |
| `08_eval_modelos` | Curvas ROC y PR, matrices de confusión y métricas |
| `09_stat_teorema_limite_central` | Teorema del límite central aplicado a 3 variables |
| `10_stat_pruebas_hipotesis` | Prueba t, Mann-Whitney y efecto del tamaño de muestra |
| `11_stat_visualizacion` | Portafolio de visualizaciones |
| `12_stat_investigacion_integradora` | Proyecto integrador y exportación a Excel |

```
01 → 02 → 03
          ↓
          04 → 06 → 07 → 08
          ↓
          05  (submuestra para clase)
```

## Estructura

```
hipertension_mcc/
├── notebooks/       los 12 notebooks
├── src/             utils.py (rutas y constantes), preprocessing.py, features.py, models.py,
│                    evaluation.py y auditoria_etiqueta.py
├── scripts/         run_notebook.py: ejecuta un notebook desde la terminal
├── data/
│   ├── raw/         Hipertension_Arterial_Mexico.csv (ENSANUT, latin1, índice FOLIO_I)
│   └── cleaned/     CSV que genera el pipeline
├── results/
│   ├── figures/     gráficas en PNG
│   ├── metrics/     métricas en CSV y reporte en Excel
│   └── models/      modelos entrenados y transformador Yeo-Johnson (.pkl)
├── reports/         reporte en LaTeX (proyecto de Overleaf en .zip)
├── Referencia/      notebooks de referencia del curso
├── read_refs.py     lista los encabezados de los notebooks de Referencia/
└── environment.yml  entorno de Conda
```

## Cómo correrlo

```bash
conda env create -f environment.yml
conda activate hipertension
jupyter lab
```

Los notebooks encuentran la raíz del repositorio desde su propia carpeta, así que funcionan en cualquier ruta. Para ejecutar uno desde la terminal (en la raíz del repositorio):

```bash
python scripts/run_notebook.py notebooks/07_mod_entrenamiento.ipynb
```

## Notas sobre los datos

- **Codificación:** `latin1`, necesaria para los caracteres especiales del CSV original.
- **Índice:** `FOLIO_I`, clave de la encuesta (ej. `2022_01001004`).
- **Ceros inválidos:** en `estatura`, `tension_arterial`, `cintura` y otras variables se reemplazan por `NaN` antes de imputar.
- **`imc`:** viene en el CSV (`masa_corporal` renombrada); el proyecto no lo calcula.
- **`genero`:** 1 = hombre, 2 = mujer.
