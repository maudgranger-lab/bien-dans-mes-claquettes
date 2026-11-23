"""Valide une fiche DCAT (JSON-LD) contre les formes SHACL de DCAT-AP. Usage : python valider_dcat.py <fiche> <formes.ttl>"""
import sys

import pyshacl
from rdflib import Graph

sys.stdout.reconfigure(encoding="utf-8")
donnees = Graph().parse(sys.argv[1], format="json-ld")
formes = Graph().parse(sys.argv[2], format="turtle")
conforme, _, rapport = pyshacl.validate(donnees, shacl_graph=formes, inference="rdfs", advanced=True)
print(f"{len(donnees)} triplets ; conforme DCAT-AP : {conforme}")
if not conforme:
    print(rapport)
