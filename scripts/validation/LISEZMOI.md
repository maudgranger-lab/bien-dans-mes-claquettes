# Validation du dictionnaire DDI et de la fiche DCAT

Contrôle les deux fichiers produits par `scripts/catalogue_bdmc.py` dans `catalogue/` contre les standards
officiels. À lancer depuis la racine du dépôt.

## 1. Dictionnaire DDI-Codebook 2.5 contre le schéma XSD officiel

Prérequis : Java 11 ou plus (le validateur utilise la bibliothèque standard, sans dépendance).

```bash
# Télécharge le schéma racine et tous les schémas qu'il importe (DDI Alliance)
python -I scripts/validation/telecharger_xsd.py \
  https://ddialliance.org/Specification/DDI-Codebook/2.5/XMLSchema/codebook.xsd /tmp/xsd_ddi
java scripts/validation/ValiderXsd.java /tmp/xsd_ddi/codebook.xsd catalogue/bdmc_ddi_codebook.xml
```

Quelques modules XHTML cités dans des commentaires du schéma sont introuvables sur le serveur de la DDI Alliance
(erreurs 404 au téléchargement) : ils ne sont pas nécessaires à la validation.

Résultat attendu : `0 erreur(s) de validation`.

## 2. Fiche DCAT contre le profil européen DCAT-AP 3.0

Prérequis : un environnement Python à part, car `pyshacl` ne fait pas partie des dépendances du projet.

```bash
python -m venv /tmp/venv_shacl
/tmp/venv_shacl/bin/python -m pip install -r scripts/validation/requirements-validation.txt   # Scripts\python.exe sous Windows
curl -L -o /tmp/dcat-ap-SHACL.ttl \
  https://raw.githubusercontent.com/SEMICeu/DCAT-AP/master/releases/3.0.0/shacl/dcat-ap-SHACL.ttl
/tmp/venv_shacl/bin/python scripts/validation/valider_dcat.py catalogue/bdmc_dcat.jsonld /tmp/dcat-ap-SHACL.ttl
```

Les formes SHACL sont celles de la version 3.0.0 de DCAT-AP, publiées par le programme SEMIC de la Commission
européenne. La validation se fait avec inférence RDFS, comme le validateur en ligne de la Commission.

Résultat attendu : `conforme DCAT-AP : True`.

Ces contrôles vérifient la structure des fichiers, pas l'exactitude de leur contenu : celle-ci repose sur la base et
sur `scripts/catalogue_bdmc.py`.
