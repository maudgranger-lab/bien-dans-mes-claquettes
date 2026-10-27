"""Coche une sous-tâche d'une issue GitHub en repartant du corps actuel de l'issue.

Usage : python -I cocher_issue.py <numéro> "<début du texte de la case>" ["<précision en italique>"]
La case doit être unique et non cochée ; la précision éventuelle est ajoutée en fin de ligne.
"""
import json
import shutil
import subprocess
import sys

REPO = "maudgranger-lab/bien-dans-mes-claquettes"
GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"

numero, debut = sys.argv[1], sys.argv[2]
precision = sys.argv[3] if len(sys.argv) > 3 else ""


def gh(*args, entree=None):
    return subprocess.run([GH, *args, "--repo", REPO], input=entree, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


corps = json.loads(gh("issue", "view", numero, "--json", "body"))["body"]
lignes = corps.splitlines()
trouvees = [i for i, l in enumerate(lignes) if l.lstrip().startswith("- [ ] " + debut)]
if len(trouvees) != 1:
    sys.exit(f"{len(trouvees)} case(s) non cochée(s) commencent par : {debut}")
i = trouvees[0]
lignes[i] = lignes[i].replace("- [ ] ", "- [x] ", 1) + (f" *{precision}*" if precision else "")
gh("issue", "edit", numero, "--body-file", "-", entree="\n".join(lignes) + "\n")
print("cochée :", lignes[i].strip()[:100])
