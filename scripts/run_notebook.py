"""
Ejecuta un notebook con el SelectorEventLoopPolicy para evitar el bug de ZMQ
en Python 3.14 + Windows (Proactor loop).

Uso (desde la raíz del repositorio):
    python scripts/run_notebook.py notebooks/01_eda_analisis_exploratorio.ipynb
"""
import sys
import os

# UTF-8 output en Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import nbformat
from nbclient import NotebookClient

def ejecutar(path: str, timeout: int = 300):
    nb = nbformat.read(path, as_version=4)
    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": "notebooks/"}},
    )
    print(f"Ejecutando: {path}")
    try:
        client.execute()
        nbformat.write(nb, path)
        print(f"OK - Guardado: {path}")
    except Exception as e:
        nbformat.write(nb, path)
        print(f"ERROR en {path}:\n{e}")
        sys.exit(1)

if __name__ == "__main__":
    ejecutar(sys.argv[1])
