# Versionnage et releases

Versionnage sémantique `vMAJEUR.MINEUR.CORRECTIF`, adapté à un projet de données : ce qui compte est la stabilité **des chiffres** et **de la structure de `bdmc.duckdb`** pour les analystes qui les réutilisent.

## Choisir le numéro

| changement | numéro | exemples |
|---|---|---|
| structure de la base modifiée, ou chiffre déjà publié modifié | **MAJEUR** | table ou colonne renommée ou supprimée ; recodage qui change un indicateur de `harmonise` ; indicateur retiré de `comparabilite` |
| ajout sans rien casser | **MINEUR** | nouvelle section ou nouveau graphique ; nouveaux indicateurs ; nouvelle édition de l'enquête |
| correction sans effet sur les chiffres | **CORRECTIF** | texte, affichage, robustesse d'un script |

Question à se poser : **un analyste qui a cité un chiffre ou écrit une requête doit-il refaire son travail ?** Si oui, c'est MAJEUR.

En `0.x` (phase exploratoire), un changement MAJEUR incrémente le MINEUR. `v1.0.0` accompagne la publication du rapport.

## Où vit la version

- `VERSION` à la racine du dépôt : le numéro sans `v` (`0.1.0`). C'est la seule source.
- `build_bdmc.py` l'écrit dans la table `build_info` (clé `version`) : toute base `bdmc.duckdb` dit de quelle version elle vient.
- Le tag Git `vX.Y.Z` (annoté) est posé sur le commit qui change `VERSION`.
- Le message de version du dataset Kaggle commence par `vX.Y.Z` ; le notebook Kaggle n'a pas de message de version, son numéro est noté dans `CHANGELOG.md`.
- `CHANGELOG.md` : une section par version, rubriques **Ajouté**, **Modifié**, **Corrigé**, avec les issues et les versions Kaggle correspondantes.

## Release GitHub

Toujours via la skill `/publier-release`. Une release joint les fichiers de données de cette version : `bdmc.duckdb`, `harmonise.parquet`, `comparabilite.csv` (Licence Ouverte v2.0, source citée dans les notes).
