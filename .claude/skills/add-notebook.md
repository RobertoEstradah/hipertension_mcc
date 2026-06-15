# Skill: add-notebook

Crea un nuevo notebook para el pipeline del proyecto siguiendo las convenciones
de estructura, nombrado, rutas y estilo del proyecto Hipertension.

## Cuando usar

Usa este skill cuando el usuario quiera agregar un nuevo notebook al proyecto,
extender el pipeline con un nuevo analisis o crear un notebook de experimentacion.

## Convenciones obligatorias

### Nombrado
  NN_fase_descripcion.ipynb
  Fases validas: prep_ | mod_ | eval_ | stat_ | exp_
  Ejemplo: 13_exp_optimizacion_hiperparametros.ipynb

### Celda de titulo (primera celda, markdown)
```markdown
# NN - Titulo del Notebook
### Proyecto: Prediccion de Riesgo de Hipertension Arterial (ENSANUT)

**Entrada:** `ruta/de/entrada`
**Salida:** `ruta/de/salida`

---

## Objetivo
...
```

### Celda de rutas (segunda celda de codigo, ID: nbNN-rutas)
```python
from pathlib import Path

BASE        = Path("D:/MAESTRIA - EVIDENCIAS/Segundo semestre/Estadistica computacional/Proyectos/Hipertension")
CLEANED_DIR = BASE / "data" / "cleaned"
MODELS_DIR  = BASE / "results" / "models"
FIGURES_DIR = BASE / "results" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
```

### Reglas de estilo
- Sin emojis en ningun texto (markdown ni codigo)
- Sin guiones largos (em dash). Usar -- o coma en su lugar
- Secciones numeradas: ## 1. Importacion, ## 2. Carga, etc.
- Ultima celda siempre: ## N. Conclusiones (markdown con tabla de hallazgos)
- IDs de celda: nbNN-nombre-descriptivo (ej. nb13-importar-datos)

### Paleta de colores para seaborn con hue
SIEMPRE usar claves string que coincidan con los valores del hue:
```python
colores_str = {'Sin riesgo': '#2980b9', 'Con riesgo': '#e74c3c'}
colores_int = {0: '#2980b9', 1: '#e74c3c'}  # solo para histogramas/barras sin hue
```

## Pasos del skill

1. Preguntar al usuario: numero de notebook, fase, objetivo y dependencias.
2. Crear el archivo .ipynb con nbformat 4, con las celdas estructuradas segun convencion.
3. Agregar el nuevo notebook a la tabla del CLAUDE.md.
4. Agregar el nuevo notebook a la tabla del README.md si aplica.
