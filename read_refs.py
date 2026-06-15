import json, pathlib

BASE = pathlib.Path(r"D:\MAESTRIA - EVIDENCIAS\Segundo semestre\Estadistica computacional\Proyectos\Hipertension\Referencia\Notebooks")

for nb_path in sorted(BASE.glob("*.ipynb")):
    nb = json.load(open(nb_path, encoding="utf-8"))
    cells = nb["cells"]
    code_n = sum(1 for c in cells if c["cell_type"] == "code")
    md_n   = sum(1 for c in cells if c["cell_type"] == "markdown")
    print(f"=== {nb_path.name} ({len(cells)} celdas: {code_n} code, {md_n} md) ===")
    for cell in cells:
        src = "".join(cell.get("source", []))
        if cell["cell_type"] == "markdown" and src.strip().startswith("#"):
            print("  " + src.splitlines()[0][:100])
    print()
