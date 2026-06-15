# Skill: update-report

Actualiza el reporte academico (.tex y .txt) y genera el ZIP listo para Overleaf.
No produce PDF local -- Overleaf se encarga de compilar.

## Cuando usar

Usa este skill cuando el usuario diga "actualiza el reporte", "agrega X al reporte",
"sincroniza los reportes", "genera el zip" o similar.

## Pasos

1. Leer reports/reporte_hipertension.tex y reports/reporte_hipertension.txt.
2. Aplicar el cambio solicitado en AMBOS archivos de forma equivalente.
3. Actualizar el bloque "Historial de cambios" en ambos con fecha y descripcion del cambio.
4. Empaquetar el .tex en el ZIP para Overleaf:

```powershell
$reports = "D:\MAESTRIA - EVIDENCIAS\Segundo semestre\Estadistica computacional\Proyectos\Hipertension\reports"
Compress-Archive -Path "$reports\reporte_hipertension.tex" -DestinationPath "$reports\reporte_hipertension_overleaf.zip" -Force
Remove-Item "$reports\*.aux","$reports\*.log","$reports\*.out","$reports\*.toc" -ErrorAction SilentlyContinue
```

5. Confirmar al usuario: tamano del ZIP, nombre del archivo, instrucciones para Overleaf.

## Entregable final

reports/reporte_hipertension_overleaf.zip -- subir a Overleaf via:
New Project > Upload Project > seleccionar el .zip

Overleaf compila el PDF automaticamente. No se necesita MiKTeX ni workarounds de rutas.

## Reglas de estilo del reporte

- Sin emojis, sin guiones largos (em dash)
- En .tex: paquetes inputenc utf8 + babel spanish; sin acentos codificados manualmente
- En .txt: ASCII puro, delimitadores con = y _ en lugar de simbolos Unicode
- Lenguaje academico formal en espanol
