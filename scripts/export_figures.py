"""Exporte en PNG chaque figure Plotly d'un notebook exécuté, pour relecture visuelle."""
import sys
from pathlib import Path

import nbformat
import plotly.io as pio

nb_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
only = {int(x) for x in sys.argv[3].split(",")} if len(sys.argv) > 3 else None  # numéros de figures à exporter
out_dir.mkdir(parents=True, exist_ok=True)
nb = nbformat.read(nb_path, as_version=4)
k = 0
for i, cell in enumerate(nb.cells, 1):
    for out in cell.get("outputs", []):
        spec = out.get("data", {}).get("application/vnd.plotly.v1+json")
        if spec:
            k += 1
            if only and k not in only:
                continue
            fig = pio.from_json(__import__("json").dumps(spec))
            fig.write_image(out_dir / f"fig{k:02d}_cell{i}.png", width=1100, scale=1)
print(k, "figures")
