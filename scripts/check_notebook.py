"""Contrôle la lisibilité du notebook pour des analystes : code masqué, chaque graphique précédé de sa « Lecture ».

Usage : python -I check_notebook.py <notebook.ipynb>
Code de sortie 1 si un contrôle échoue.
"""
import json
import sys
from pathlib import Path

cells = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["cells"]
erreurs, graphiques = [], 0
for i, cell in enumerate(cells):
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    if not cell["metadata"].get("_kg_hide-input"):
        erreurs.append(f"{cell['id']} : code visible")
    if "fig.show()" in source:
        graphiques += 1
        avant = cells[i - 1] if i else None
        if not (avant and avant["cell_type"] == "markdown" and "".join(avant["source"]).startswith("**Lecture")):
            erreurs.append(f"{cell['id']} : graphique sans « Lecture » juste avant")
    for out in cell.get("outputs", []):
        if out.get("output_type") == "error":
            erreurs.append(f"{cell['id']} : erreur {out.get('ename')}")

print(f"{graphiques} graphiques, {len(erreurs)} problème(s)")
for e in erreurs:
    print(" -", e)
sys.exit(1 if erreurs else 0)
