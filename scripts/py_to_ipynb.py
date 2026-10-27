"""Convertit un script au format « percent » (# %% / # %% [markdown]) en notebook .ipynb."""
import json
import re
import sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
cells, kind, buf = [], None, []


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
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)


for line in src.read_text(encoding="utf-8").splitlines():
    m = re.match(r"^# %%(.*)$", line)
    if m:
        flush()
        kind, buf = ("markdown" if "[markdown]" in m.group(1) else "code"), []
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
