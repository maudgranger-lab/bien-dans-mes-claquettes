---
name: publier-release
description: Publie une release GitHub versionnée du projet BDMC (tag, notes, fichiers de données) en appliquant les règles de versionnage. À utiliser quand on demande une release, une version, un tag ou de « sortir » une version.
---

# Publier une release

Appliquer `.claude/rules/versionnage.md`. Si une issue de release existe, cocher ses cases au fil des étapes (`.claude/rules/issues-github.md`).

## 1. Choisir le numéro

1. Lister les changements depuis la dernière release : `git log <dernier tag>..HEAD --oneline` et les issues fermées depuis.
2. Classer chaque changement (MAJEUR / MINEUR / CORRECTIF) avec la grille de la règle ; le plus fort l'emporte.
3. Annoncer le numéro proposé et sa justification à l'utilisatrice avant de continuer.

## 2. Préparer la version

1. Écrire le numéro dans `VERSION` (sans `v`).
2. Ajouter la section de la version en tête de `CHANGELOG.md` : date, rubriques **Ajouté** / **Modifié** / **Corrigé**, issues (`#n`), versions Kaggle prévues.
3. Reconstruire et contrôler (voir `.claude/rules/testing.md`) :
   ```bash
   python -I scripts/build_bdmc.py data/raw data/build/bdmc.duckdb
   python -I scripts/check_bdmc.py data/build/bdmc.duckdb
   python -I scripts/export_tables.py data/build/bdmc.duckdb
   ```
4. Vérifier que `build_info` porte la bonne version :
   `duckdb -readonly data/build/bdmc.duckdb "SELECT valeur FROM build_info WHERE cle = 'version'"`.

## 3. Publier sur Kaggle

Suivre `/publier-kaggle`, avec le message `vX.Y.Z – <résumé>` pour le dataset (le notebook n'accepte pas de message). Noter les numéros de version Kaggle obtenus et les reporter dans `CHANGELOG.md`.

## 4. Tag et release GitHub

1. Commit : `Version X.Y.Z` (+ `Closes #n` si l'issue de release est terminée), puis `git push`.
2. Tag annoté sur ce commit : `git tag -a vX.Y.Z -m "vX.Y.Z – <résumé>"` puis `git push origin vX.Y.Z`.
3. Notes de release : la section de `CHANGELOG.md` pour cette version, plus la source et la licence des données.
4. Création :
   ```bash
   gh release create vX.Y.Z data/build/bdmc.duckdb data/build/harmonise.parquet data/build/comparabilite.csv \
     --title "vX.Y.Z – <résumé>" --notes-file <notes.md>
   ```
   Ajouter `--prerelease` pour les versions `0.x`.

## 5. Vérifier

- `gh release view vX.Y.Z` : tag, titre, notes, trois pièces jointes.
- Télécharger `bdmc.duckdb` depuis la release dans `data/build/verif/` et relire `build_info` : la version doit correspondre.
- Donner le lien de la release à l'utilisatrice.
