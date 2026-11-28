"""Télécharge un schéma XSD et tous ceux qu'il importe ou inclut, en résolvant chaque chemin relatif au fichier qui
le cite. Usage : python -I telecharger_xsd.py <url du schéma racine> <dossier de sortie>"""
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

racine, sortie = sys.argv[1], Path(sys.argv[2])
base = racine.rsplit("/", 1)[0] + "/"
a_faire, vus = [racine], set()
while a_faire:
    url = a_faire.pop()
    if url in vus:
        continue
    vus.add(url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        contenu = urllib.request.urlopen(req, timeout=60).read()
    except urllib.error.HTTPError as e:
        print("ERREUR", e.code, url)
        continue
    if b"<html" in contenu[:500].lower() or b"<!doctype html" in contenu[:500].lower():
        print("PAS UN XSD :", url)
        continue
    local = sortie / url[len(base):] if url.startswith(base) else sortie / "externe" / url.rsplit("/", 1)[1]
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_bytes(contenu)
    for ref in re.findall(rb'schemaLocation="([^"]+)"', contenu):
        ref = ref.decode()
        if not ref.startswith("http"):
            a_faire.append(urllib.parse.urljoin(url, ref))
print(len(vus), "schémas parcourus")
