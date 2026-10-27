"""Convertit un script au format « percent » (# %% / # %% [markdown]) en notebook .ipynb.

Marqueurs de cellule de code :
  # %% [hide-input]  code masqué, sortie visible
  # %% [hide-all]    code et sortie masqués (préparation)
Kaggle lit `_kg_hide-input` / `_kg_hide-output`, JupyterLab `jupyter.source_hidden` / `outputs_hidden`.
"""
import json
import re
import sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
cells, kind, buf, hide = [], None, [], ""
HIDE = {
    "": {},
    "hide-input": {"_kg_hide-input": True, "jupyter": {"source_hidden": True}},
    "hide-all": {"_kg_hide-input": True, "_kg_hide-output": True,
                 "jupyter": {"source_hidden": True, "outputs_hidden": True}},
}


def flush():
    if kind is None:
        return
    text = "\n".join(buf).strip("\n")
    if kind == "markdown":
        text = "\n".join(re.sub(r"^# ?", "", line) for line in text.splitlines())
    if not text.strip():
        return
    lines = text.splitlines(keepends=True)
    cell = {"cell_type": kind, "id": f"cell-{len(cells) + 1:02d}", "metadata": {}, "source": lines}
    if kind == "code":
        cell.update(execution_count=None, outputs=[], metadata=HIDE[hide])
    cells.append(cell)


for line in src.read_text(encoding="utf-8").splitlines():
    m = re.match(r"^# %%(.*)$", line)
    if m:
        flush()
        tag = re.search(r"\[([\w-]+)\]", m.group(1))
        tag = tag.group(1) if tag else ""
        if tag not in HIDE and tag != "markdown":
            sys.exit(f"marqueur inconnu : {line}")
        kind, buf = ("markdown" if tag == "markdown" else "code"), []
        hide = "" if tag == "markdown" else tag
    else:
        buf.append(line)
flush()

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(cells)} cellules -> {out}")
