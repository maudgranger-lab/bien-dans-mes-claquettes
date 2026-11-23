"""Documente bdmc.duckdb avec deux standards d'interopérabilité : un dictionnaire DDI-Codebook 2.5 (variables de la
table `harmonise`) et une fiche de catalogue DCAT en JSON-LD (jeu de données et distributions).

Pour chaque indicateur, le dictionnaire donne : libellé, thème, niveau de comparabilité et note de `comparabilite`,
colonnes sources 2022 et 2025 (retrouvées dans le SQL de build_bdmc.py et confrontées aux colonnes réelles),
intitulé de la question 2025, rattachement ODD, et les effectifs par modalité et par édition. Les effectifs
inférieurs à 10 sont masqués (« < 10 »), comme le recommande le rapport pour un partage responsable.

Structure DDI-Codebook 2.5 et vocabulaire DCAT 2 respectés au mieux ; fichiers non validés contre les schémas.

Usage : python -I catalogue_bdmc.py <bdmc.duckdb> <dossier de sortie>
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import duckdb

db_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
out_dir.mkdir(parents=True, exist_ok=True)
con = duckdb.connect(str(db_path), read_only=True)
q = lambda sql, *p: con.execute(sql, list(p)).fetchall()
SEUIL = 10

info = dict(q("SELECT cle, valeur FROM build_info"))
comp = {r[0]: r[1:] for r in q("SELECT indicateur, theme, libelle, niveau, note FROM comparabilite")}
odd = {}
for ind, cible, onu, lien, note in q("SELECT indicateur, cible, indicateur_onu, lien, note FROM correspondance_odd"):
    odd.setdefault(ind, []).append((cible, onu, lien, note))
questions = dict(q("SELECT code, libelle FROM question_2025"))
options = {}
for question, code, libelle, source in q("SELECT question, code, libelle, source FROM option_2025 ORDER BY 1, 2"):
    options.setdefault(question, []).append((code, libelle, source))
colonnes = {ed: {r[0] for r in q(f"DESCRIBE reponse_{ed}")} for ed in (2022, 2025)}
harmonise = [(r[0], r[1]) for r in q("DESCRIBE harmonise")]
n_lignes = q("SELECT count(*) FROM harmonise")[0][0]

# Colonnes sources : chaque ligne « expression AS indicateur » des deux SELECT de la table harmonise.
sql = (Path(__file__).parent / "build_bdmc.py").read_text(encoding="utf-8")
sql = sql[sql.index("CREATE TABLE harmonise AS"):]
sql = sql[:sql.index('"""')]
blocs = dict(zip((2022, 2025), sql.split("UNION ALL BY NAME")))
sources = {2022: {}, 2025: {}}
for ed, bloc in blocs.items():
    tampon = []  # une expression peut tenir sur plusieurs lignes : on accumule jusqu'à « AS indicateur, »
    for ligne in bloc.splitlines():
        s = ligne.strip()
        if not s or s.upper().startswith(("SELECT", "FROM", "CREATE")):
            tampon = []
            continue
        tampon.append(s)
        m = re.search(r"\s+AS\s+(\w+),?$", s)
        if m:
            jetons = [t.strip('"') for t in re.findall(r'"[^"]+"|[A-Za-z_][A-Za-z0-9_]*', " ".join(tampon))]
            sources[ed][m.group(1)] = sorted({t for t in jetons if t in colonnes[ed]})
            tampon = []

# ---------- DDI-Codebook 2.5 ----------
NS = "ddi:codebook:2_5"
ET.register_namespace("", NS)
E = lambda parent, tag, text=None, **attrs: _e(parent, tag, text, attrs)


def _e(parent, tag, text, attrs):
    el = ET.SubElement(parent, f"{{{NS}}}{tag}", {k.rstrip("_"): str(v) for k, v in attrs.items()})
    if text is not None:
        el.text = str(text)
    return el


titre = "Bien dans mes Claquettes 2022-2025 : indicateurs harmonisés (table harmonise)"
cb = ET.Element(f"{{{NS}}}codeBook", {"version": "2.5", "ID": "bdmc-harmonise", "xml:lang": "fr"})
doc = E(E(cb, "docDscr"), "citation")
E(E(doc, "titlStmt"), "titl", f"Dictionnaire des variables : {titre}")
E(E(doc, "prodStmt"), "prodDate", info["construit_le"][:10], date=info["construit_le"][:10])
E(E(doc, "verStmt"), "version", info["version"])

stdy = E(cb, "stdyDscr")
cit = E(stdy, "citation")
E(E(cit, "titlStmt"), "titl", titre)
E(E(cit, "rspStmt"), "AuthEnty", info["producteur"])
dist = E(cit, "distStmt")
E(dist, "distrbtr", "data.gouv.nc", URI="https://data.gouv.nc")
E(cit, "holdings", "Enquête 2022", URI=info["source_2022"].split(" ")[0])
E(cit, "holdings", "Enquête 2025", URI=info["source_2025"].split(" ")[0])
info_stdy = E(stdy, "stdyInfo")
somm = E(info_stdy, "sumDscr")
E(somm, "collDate", "2022", date="2022", event="single")
E(somm, "collDate", "2025", date="2025", event="single")
E(somm, "nation", "Nouvelle-Calédonie", abbr="NC")
E(somm, "geogCover", "Province Sud")
E(somm, "anlyUnit", "Élève de 3e")
E(somm, "universe", "Élèves de 3e des collèges de la province Sud invités à répondre (taux de participation non publié).")
E(somm, "dataKind", "Enquête par questionnaire auto-administré, réponses déclarées")
E(E(E(stdy, "dataAccs"), "useStmt"), "conditions", f"{info['licence']} (source : ASS-NC, data.gouv.nc)")

fic = E(E(cb, "fileDscr", ID="F1"), "fileTxt")
E(fic, "fileName", "harmonise")
dim = E(fic, "dimensns")
E(dim, "caseQnty", n_lignes)
E(dim, "varQnty", len(harmonise))
E(fic, "fileType", "Table DuckDB (bdmc.duckdb), export Parquet (harmonise.parquet)")

dd = E(cb, "dataDscr")
themes = {}
for nom, _ in harmonise:
    theme = comp[nom][0] if nom in comp else "Identification"
    themes.setdefault(theme, []).append(nom)
for theme, noms in themes.items():
    E(E(dd, "varGrp", ID=f"G_{re.sub(r'\W', '_', theme)}", var=" ".join(f"V_{n}" for n in noms)), "labl", theme)

for nom, type_sql in harmonise:
    var = E(dd, "var", ID=f"V_{nom}", name=nom, files="F1",
            intrvl="discrete")
    if nom in comp:
        theme, libelle, niveau, note = comp[nom]
    else:
        theme, libelle, niveau, note = ("Identification", {"edition": "Édition de l'enquête",
                                         "id_eleve": "Identifiant anonyme de l'élève (édition-numéro)"}.get(nom, nom),
                                        "", "Variable hors de la table comparabilite.")
    E(var, "labl", libelle)
    s25 = sources[2025].get(nom, [])
    texte_q = [questions[c] for c in s25 if c in questions]
    if texte_q:
        E(E(var, "qstn"), "qstnLit", " | ".join(texte_q))
    if niveau:
        E(var, "txt", f"Comparabilité 2022-2025 : {niveau}." + (f" {note}" if note else ""))
    elif note:
        E(var, "txt", note)
    # Ordre des éléments de <var> imposé par le schéma DDI 2.5 : labl, qstn, txt, catgry, codInstr, varFormat, notes.
    if nom not in ("id_eleve",):
        lignes = q(f'SELECT edition, CAST("{nom}" AS VARCHAR) AS v, count(*) FROM harmonise GROUP BY 1, 2 ORDER BY 2, 1')
        valeurs = {}
        for ed, v, n in lignes:
            valeurs.setdefault(v, {})[ed] = n
        for v, par_ed in sorted(valeurs.items(), key=lambda kv: (kv[0] is None, str(kv[0]))):
            cat = E(var, "catgry", missing="Y") if v is None else E(var, "catgry")
            lib = {"true": "Oui", "false": "Non", None: "Non-réponse ou question non posée"}.get(v, v)
            E(cat, "catValu", "" if v is None else v)
            E(cat, "labl", lib)
            for ed in (2022, 2025):
                n = par_ed.get(ed, 0)
                E(cat, "catStat", n if n == 0 or n >= SEUIL else f"< {SEUIL}", type="other", otherType=f"effectif_{ed}")
    s22 = sources[2022].get(nom, [])
    E(var, "codInstr", "Colonnes sources : 2022 = " + (", ".join(s22) or "aucune") + " ; 2025 = "
      + (", ".join(s25) or "aucune") + ". Recodage dans scripts/build_bdmc.py.")
    E(var, "varFormat", type="character" if type_sql == "VARCHAR" else "numeric",
      schema="other", otherCategory=type_sql)
    for c in s25:
        for code, lib, source in options.get(c, []):
            if source != "questionnaire 2025":
                E(var, "notes", f"Modalité {code} de {c} : libellé « {lib} » déduit de 2022 (à confirmer avec l'ASS-NC).")
    for cible, onu, lien, note_odd in odd.get(nom, []):
        E(var, "notes", f"ODD, cible {cible}" + (f", indicateur {onu}" if onu else "") + f" : lien {lien}. {note_odd}")

ET.indent(cb, space="  ")
ddi_path = out_dir / "bdmc_ddi_codebook.xml"
ET.ElementTree(cb).write(ddi_path, encoding="utf-8", xml_declaration=True)

# ---------- DCAT (JSON-LD) ----------
# Profil européen DCAT-AP 3 : URI des vocabulaires d'autorité de l'Office des publications de l'UE (pays, langue,
# thème, type de fichier), types de médias IANA, classes attendues pour la licence, le lieu et la période.
EU = "http://publications.europa.eu/resource/authority/"
IANA = "https://www.iana.org/assignments/media-types/"
ACCES = "https://www.kaggle.com/datasets/maudgranger/bien-dans-mes-claquettes"  # distribution du projet (privée)
licence = {"@id": "https://www.etalab.gouv.fr/licence-ouverte-open-licence/", "@type": "dct:LicenseDocument"}
source_22, source_25 = info["source_2022"].split(" ")[0], info["source_2025"].split(" ")[0]
ass_nc = {"@id": "urn:bdmc:agent:ass-nc", "@type": "foaf:Agent",
          "foaf:name": "Agence sanitaire et sociale de la Nouvelle-Calédonie (ASS-NC)"}
projet = {"@id": "urn:bdmc:agent:projet", "@type": "foaf:Agent",
          "foaf:name": "Maud Granger (cheffe de projet), avec Claude Code"}


def distribution(fichier, titre, format_ue, media):
    d = {"@id": f"urn:bdmc:distribution:{fichier}", "@type": "dcat:Distribution",
         "dct:title": {"@value": titre, "@language": "fr"}, "dcat:accessURL": {"@id": ACCES}, "dct:license": licence,
         "dct:description": {"@value": ("Accès par le dataset Kaggle du projet, aujourd'hui privé : adresse à remplacer "
                                        "lors d'une publication."), "@language": "fr"}}
    if format_ue:
        d["dct:format"] = {"@id": EU + "file-type/" + format_ue, "@type": "dct:MediaTypeOrExtent"}
    if media:
        d["dcat:mediaType"] = {"@id": IANA + media, "@type": "dct:MediaType"}
    return d


def source(url, titre, annee):
    return {"@id": url, "@type": "dcat:Dataset", "dct:title": {"@value": titre, "@language": "fr"},
            "dct:description": {"@value": f"Réponses de l'enquête {annee} des élèves de 3e de la province Sud, publiées "
                                          "par l'ASS-NC sur data.gouv.nc.", "@language": "fr"},
            "dct:publisher": ass_nc, "dcat:landingPage": {"@id": url, "@type": "foaf:Document"},
            "dcat:distribution": [{"@id": f"urn:bdmc:distribution:source-{annee}", "@type": "dcat:Distribution",
                                   "dcat:accessURL": {"@id": url}, "dct:license": licence}]}


dcat = {
    "@context": {"dcat": "http://www.w3.org/ns/dcat#", "dct": "http://purl.org/dc/terms/",
                 "foaf": "http://xmlns.com/foaf/0.1/", "prov": "http://www.w3.org/ns/prov#",
                 "skos": "http://www.w3.org/2004/02/skos/core#", "xsd": "http://www.w3.org/2001/XMLSchema#"},
    "@type": "dcat:Catalog",
    "@id": "urn:bdmc:catalogue",
    "dct:title": {"@value": "Catalogue du projet Bien dans mes Claquettes 2022-2025", "@language": "fr"},
    "dct:description": {"@value": ("Jeux de données du projet d'exercice MIAGE sur l'enquête « Bien dans mes "
                                   "Claquettes » : base harmonisée et enquêtes sources de l'ASS-NC."), "@language": "fr"},
    "dct:publisher": projet,
    "dct:language": {"@id": EU + "language/FRA", "@type": "dct:LinguisticSystem"},
    "dcat:dataset": [
        {
            "@id": "urn:bdmc:dataset:harmonise-2022-2025",
            "@type": "dcat:Dataset",
            "dct:title": {"@value": "Bien dans mes Claquettes 2022-2025 : base harmonisée", "@language": "fr"},
            "dct:description": {"@value": ("Les deux éditions de l'enquête « Bien dans mes Claquettes » (élèves de 3e "
                                           "de la province Sud, Nouvelle-Calédonie) réunies dans une base DuckDB, avec "
                                           f"une table de {len(comp)} indicateurs harmonisés et leur niveau de "
                                           "comparabilité."), "@language": "fr"},
            "dct:publisher": projet,
            "dct:creator": projet,
            "dcat:theme": [{"@id": EU + "data-theme/HEAL", "@type": "skos:Concept",
                            "skos:prefLabel": {"@value": "Santé", "@language": "fr"}},
                           {"@id": EU + "data-theme/SOCI", "@type": "skos:Concept",
                            "skos:prefLabel": {"@value": "Population et société", "@language": "fr"}}],
            "dct:spatial": {"@id": EU + "country/NCL", "@type": "dct:Location",
                            "skos:prefLabel": {"@value": "Nouvelle-Calédonie (province Sud)", "@language": "fr"}},
            "dct:temporal": {"@type": "dct:PeriodOfTime",
                             "dcat:startDate": {"@value": "2022", "@type": "xsd:gYear"},
                             "dcat:endDate": {"@value": "2025", "@type": "xsd:gYear"}},
            "dct:modified": {"@value": info["construit_le"][:10], "@type": "xsd:date"},
            "dcat:version": info["version"],
            "dcat:keyword": [{"@value": k, "@language": "fr"} for k in
                             ("adolescents", "santé", "consommations", "écrans", "violences", "bien-être",
                              "Nouvelle-Calédonie", "ODD")],
            "dct:language": {"@id": EU + "language/FRA", "@type": "dct:LinguisticSystem"},
            "dct:conformsTo": {"@id": "https://ddialliance.org/Specification/DDI-Codebook/2.5/", "@type": "dct:Standard"},
            "prov:wasDerivedFrom": [{"@id": source_22}, {"@id": source_25}],
            "dcat:distribution": [
                distribution("bdmc.duckdb", "Base complète (DuckDB, stockage v1.0.0)", None, None),
                distribution("harmonise.parquet", "Indicateurs harmonisés", "PARQUET", "application/vnd.apache.parquet"),
                distribution("comparabilite.csv", "Niveaux de comparabilité", "CSV", "text/csv"),
                distribution(ddi_path.name, "Dictionnaire des variables (DDI-Codebook 2.5)", "XML", "application/xml"),
            ],
        },
        source(source_22, "Étude « Bien dans mes Claquettes 2022 »", "2022"),
        source(source_25, "Étude « Bien dans mes Claquettes 2025 »", "2025"),
    ],
}
dcat_path = out_dir / "bdmc_dcat.jsonld"
dcat_path.write_text(json.dumps(dcat, ensure_ascii=False, indent=2), encoding="utf-8")

sans_source = [n for n, _ in harmonise if n not in ("edition", "id_eleve")
               and not (sources[2022].get(n) or sources[2025].get(n))]
print(f"{len(harmonise)} variables, {len(themes)} groupes -> {ddi_path}")
print(f"catalogue DCAT -> {dcat_path}")
print("variables sans colonne source retrouvée :", ", ".join(sans_source) or "aucune")
