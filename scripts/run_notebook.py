"""Exécute un notebook et écrit, à côté, la version exécutée et un résumé texte des sorties."""
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

src, executed, summary = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
nb = nbformat.read(src, as_version=4)
NotebookClient(nb, timeout=600, kernel_name="python3").execute()
nbformat.write(nb, executed)

lines = []
for i, cell in enumerate(nb.cells, 1):
    if cell.cell_type != "code":
        continue
    for out in cell.get("outputs", []):
        data = out.get("data", {})
        if "text/plain" in data and "application/vnd.plotly.v1+json" not in data:
            lines.append(f"--- cellule {i}\n{data['text/plain']}")
        elif "text/markdown" in data:
            lines.append(f"--- cellule {i} (markdown)\n{data['text/markdown']}")
        elif out.get("output_type") == "stream":
            lines.append(f"--- cellule {i} (stream)\n{out['text']}")
        elif "application/vnd.plotly.v1+json" in data:
            lines.append(f"--- cellule {i} : figure plotly")
summary.write_text("\n".join(lines), encoding="utf-8")
print("ok")
