"""Exporte en PNG chaque figure Plotly d'un notebook exécuté, pour relecture visuelle.

Usage : python -I export_figures.py <notebook exécuté> <dossier> [numéros de figures, ex. 1,6] [largeur en px, défaut 1100]
Lit la figure au format JSON Plotly ou, à défaut, dans le HTML produit par le moteur de rendu « notebook ».
"""
import json
import sys
from pathlib import Path

import nbformat
import plotly.graph_objects as go
import plotly.io as pio

nb_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
only = {int(x) for x in sys.argv[3].split(",")} if len(sys.argv) > 3 and sys.argv[3] else None
largeur = int(sys.argv[4]) if len(sys.argv) > 4 else 1100
out_dir.mkdir(parents=True, exist_ok=True)
dec = json.JSONDecoder()


def depuis_html(html):
    """Relit (data, layout) dans l'appel Plotly.newPlot("id", data, layout, config) du HTML."""
    i = html.index("Plotly.newPlot(") + len("Plotly.newPlot(")
    valeurs = []
    for _ in range(3):  # id, data, layout
        while html[i] in " \n\t,":
            i += 1
        v, i = dec.raw_decode(html, i)
        valeurs.append(v)
    return go.Figure(data=valeurs[1], layout=valeurs[2])


nb = nbformat.read(nb_path, as_version=4)
k = 0
for i, cell in enumerate(nb.cells, 1):
    for out in cell.get("outputs", []):
        data = out.get("data", {})
        html = data.get("text/html", "")
        if "application/vnd.plotly.v1+json" in data:
            fig = pio.from_json(json.dumps(data["application/vnd.plotly.v1+json"]))
        elif "Plotly.newPlot(" in html:
            fig = depuis_html(html)
        else:
            continue
        k += 1
        if only and k not in only:
            continue
        fig.write_image(out_dir / f"fig{k:02d}_cell{i}_{largeur}px.png", width=largeur, scale=1)
print(k, "figures")
