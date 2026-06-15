# Skill: export-overleaf

Genera o actualiza el archivo ZIP listo para subir a Overleaf con el reporte LaTeX del proyecto.

## Cuando usar

Usa este skill cuando el usuario diga "exporta para overleaf", "crea el zip",
"quiero subir a overleaf" o similar.

## Pasos

1. Verificar que reports/reporte_hipertension.tex existe y esta actualizado.
2. Crear (o sobreescribir) reports/reporte_hipertension_overleaf.zip con el .tex.
3. Limpiar de reports/ los auxiliares LaTeX si existen: .aux, .log, .out, .toc.
4. Confirmar tamano del ZIP generado.

## Comando

```powershell
$reports = "D:\MAESTRIA - EVIDENCIAS\Segundo semestre\Estadistica computacional\Proyectos\Hipertension\reports"
Compress-Archive -Path "$reports\reporte_hipertension.tex" -DestinationPath "$reports\reporte_hipertension_overleaf.zip" -Force
Remove-Item "$reports\*.aux","$reports\*.log","$reports\*.out","$reports\*.toc" -ErrorAction SilentlyContinue
```

## Nota para el usuario

En Overleaf: New Project > Upload Project > seleccionar el .zip.
Overleaf compila automaticamente con pdflatex al subir.
El compilador de Overleaf no tiene el bug de rutas largas de Windows,
por lo que el ZIP compila directamente sin workarounds.
