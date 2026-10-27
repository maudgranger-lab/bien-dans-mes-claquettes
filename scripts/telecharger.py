"""Télécharge les fichiers sources BDMC depuis data.gouv.nc, sous les noms attendus par build_bdmc.py.

Usage : python -I telecharger.py <dossier_sortie>
"""
import sys
import urllib.request
from pathlib import Path

API = "https://data.gouv.nc/api/explore/v2.1/catalog/datasets"
FICHIERS = {
    "bdmc22.xlsx": f"{API}/bdmc22/attachments/bdmc22_base_de_donnees_xlsx",
    "bdmc22_questionnaire.pdf": f"{API}/bdmc22/attachments/bdmc22_questionnaire_pdf",
    "bdmc25.xlsx": f"{API}/bdmc25/attachments/bdmc_2025_datagouv_v2xlsx",
    "bdmc25_questionnaire.docx": f"{API}/bdmc25/attachments/bdmc_2025_questionnairedocx",
}

out_dir = Path(sys.argv[1])
out_dir.mkdir(parents=True, exist_ok=True)
for nom, url in FICHIERS.items():
    urllib.request.urlretrieve(url, out_dir / nom)
    print(nom, (out_dir / nom).stat().st_size, "octets")
