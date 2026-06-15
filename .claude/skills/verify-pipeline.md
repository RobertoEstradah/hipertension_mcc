# Skill: verify-pipeline

Verifica que todos los notebooks del proyecto se ejecutan correctamente
comprobando artefactos de salida, ausencia de errores de celda y coherencia
de los resultados con los valores documentados.

## Cuando usar

Usa este skill cuando el usuario diga "verifica los notebooks", "verifica el pipeline",
"check notebooks" o similar.

## Pasos

1. Ejecutar cada notebook con jupyter nbconvert --execute --inplace.
2. Verificar ausencia de "Error" o "Traceback" en la salida de cada ejecucion.
3. Verificar existencia y tamano > 0 de cada artefacto de salida.
4. Verificar que las metricas en metricas_finales.csv coinciden con los valores esperados:
   - Random Forest ROC-AUC >= 0.90
   - Random Forest Recall >= 0.91
5. Contar PNGs en results/figures/ (esperado: >= 50).
6. Reportar en formato de tabla: notebook, estado, artefacto verificado.

## Valores de referencia (metricas_finales.csv)

| Modelo | Accuracy | Recall | ROC-AUC |
|--------|----------|--------|---------|
| Random_Forest | 0.9049 | 0.9165 | 0.9088 |
| Arbol_Decision | 0.9026 | 0.9130 | 0.9087 |
| KNN | 0.8809 | 0.9076 | 0.8903 |
| Regresion_Logistica | 0.8419 | 0.9076 | 0.8877 |

Una desviacion mayor a 0.005 en ROC-AUC indica un problema en el pipeline.

## Veredicto final

- PASS: todos los notebooks corren, todos los artefactos existen, metricas dentro de rango.
- FAIL: cualquier notebook con Traceback, cualquier artefacto faltante, o metrica fuera de rango.
- BLOCKED: entorno roto (jupyter no disponible, Python no encontrado).
