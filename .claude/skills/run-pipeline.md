# Skill: run-pipeline

Ejecuta el pipeline completo de notebooks del proyecto Hipertension de NB01 a NB12
en orden correcto, reportando el estado de cada uno.

## Cuando usar

Usa este skill cuando el usuario diga "corre el pipeline", "ejecuta todo",
"run pipeline" o similar sin especificar un notebook concreto.

## Pasos

1. Ejecutar NB01 al NB08 en orden estricto (cada uno depende del anterior).
2. Ejecutar NB09, NB10, NB11, NB12 (pueden ir en orden pero son independientes de NB03-07).
3. Por cada notebook, reportar: nombre, estado OK/ERROR, tamano del archivo resultante.
4. Al finalizar, verificar existencia de los 5 PKL en results/models/ y los 7 CSV en data/cleaned/.
5. Mostrar resumen final: notebooks exitosos / total, artefactos presentes / esperados.

## Comando de ejecucion

```powershell
$nb = "D:\MAESTRIA - EVIDENCIAS\Segundo semestre\Estadistica computacional\Proyectos\Hipertension\notebooks\<nombre>.ipynb"
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 $nb 2>&1
```

## Resumen esperado al finalizar

- 12/12 notebooks ejecutados sin error
- 5 PKL en results/models/ (transformer_yeo_johnson, Regresion_Logistica, Arbol_Decision, Random_Forest, KNN)
- 7 CSV en data/cleaned/ (Limpio, PCA, transformados, features_seleccionadas, features_ranking, comparativa_modelos, metricas_finales)
- 54 PNG en results/figures/
