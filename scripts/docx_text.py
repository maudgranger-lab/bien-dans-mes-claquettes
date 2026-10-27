"""Extrait le texte d'un .docx (paragraphes et cellules de tableaux), sans dépendance externe."""
import re
import sys
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

import xml.etree.ElementTree as ET

src, out = Path(sys.argv[1]), Path(sys.argv[2])
with zipfile.ZipFile(src) as z:
    root = ET.fromstring(z.read("word/document.xml"))

lines = []
for p in root.iter(f"{W}p"):
    text = "".join(t.text or "" for t in p.iter(f"{W}t")).strip()
    if text:
        lines.append(re.sub(r"\s+", " ", text))

out.write_text("\n".join(lines), encoding="utf-8")
print(f"{len(lines)} paragraphes")
