"""Construit le tableau de couverture ODD de l'article final : pour chaque indicateur ONU proche des thèmes de BDMC,
les années disponibles par territoire, d'après les extractions de l'API ODD de l'ONU et de l'API UNESCO-ISU.

Le notebook Kaggle et le rapport PDF lisent tous deux le CSV produit : ils montrent le même tableau.

Usage : python -I scripts/couverture_odd.py "research_notes/Article final - comparaisons et ODD"
"""
import os
import sys

import duckdb

dossier = sys.argv[1]
onu = os.path.join(dossier, "onu_sdg_extrait.csv").replace("\\", "/")
isu = os.path.join(dossier, "unesco_4a2_harcelement.csv").replace("\\", "/")
sortie = os.path.join(dossier, "couverture_odd.csv")

# Indicateurs retenus : thème de l'article, libellé court, série(s) source.
INDICATEURS = [
    ("Consommations", "3.a.1", "Tabac, 15 ans ou plus (%)", "onu", "SH_PRV_SMOK"),
    ("Consommations", "3.5.2", "Alcool pur par habitant de 15 ans ou plus (litres)", "onu", "SH_ALC_CONSPT"),
    ("Bien-être", "3.4.2", "Mortalité par suicide (pour 100 000)", "onu", "SH_STA_SCIDE"),
    ("Violences", "4.a.2", "Élèves harcelés en 12 mois (%, UNESCO)", "isu", "PER.BULLIED.2"),
    ("Violences", "16.1.3", "Violences subies en 12 mois (%)", "onu", "VC_VOV_%"),
    ("Violences", "16.1.1", "Homicides (pour 100 000)", "onu", "VC_IHR_PSRC"),
]
# Territoire affiché : nom dans l'API ODD, code ISO dans l'API UNESCO.
TERRITOIRES = [("Nouvelle-Calédonie", "New Caledonia", "NCL"), ("Polynésie française", "French Polynesia", "PYF"),
               ("Wallis-et-Futuna", "Wallis and Futuna Islands", "WLF"), ("France", "France", "FRA"),
               ("Fidji", "Fiji", "FJI"), ("Australie", "Australia", "AUS")]

db = duckdb.connect()
lignes = []
for theme, code, libelle, base, serie in INDICATEURS:
    ligne = {"theme": theme, "indicateur_onu": code, "libelle": libelle, "serie": serie.replace("%", "*")}
    for nom, zone, iso in TERRITOIRES:
        if base == "onu":
            a0, a1 = db.execute(f"SELECT min(annee), max(annee) FROM read_csv('{onu}') WHERE serie LIKE ? AND zone = ?",
                                [serie, zone]).fetchone()
        else:
            a0, a1 = db.execute(f"SELECT min(annee), max(annee) FROM read_csv('{isu}') WHERE indicateur = ? AND code_pays = ?",
                                [serie, iso]).fetchone()
        ligne[nom] = "absent" if a0 is None else (str(a0) if a0 == a1 else f"{a0}-{a1}")
    lignes.append(ligne)

cols = list(lignes[0])
with open(sortie, "w", encoding="utf-8", newline="") as f:
    f.write(",".join(cols) + "\n")
    for ligne in lignes:
        f.write(",".join(f'"{ligne[c]}"' for c in cols) + "\n")
print(f"{sortie} : {len(lignes)} lignes")
for ligne in lignes:
    print(ligne["indicateur_onu"], [ligne[n] for n, _, _ in TERRITOIRES])
