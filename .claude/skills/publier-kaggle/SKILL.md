---
name: publier-kaggle
description: Publie une nouvelle version du dataset et du notebook BDMC sur Kaggle, en privé. À utiliser quand on demande de publier, pousser ou mettre à jour le notebook ou la base sur Kaggle.
---

# Publier sur Kaggle

Lire d'abord `kaggle-config.md` (identifiants et contraintes de l'environnement Kaggle).

1. Vérifier l'accès sans lire le jeton : `kaggle datasets list --mine`. Vérifier aussi que chaque fichier de métadonnées à envoyer déclare la visibilité privée : `"isPrivate": true` dans `kaggle/dataset/dataset-metadata.json`, `"is_private": true` dans les `kernel-metadata.json`. Sinon, s'arrêter.
2. Reconstruire et contrôler la base (voir `.claude/rules/testing.md`).
3. Dataset, si la base a changé :
   - copier dans un dossier de publication `data/build/kaggle-dataset/` : `bdmc.duckdb`, `harmonise.parquet`, `comparabilite.csv`, `scripts/build_bdmc.py`, `kaggle/dataset/dataset-metadata.json`, et les CSV de comparaison lus par l'article final (`smds_comparaison.csv`, `onu_sdg_extrait.csv`, `onu_sdg_disponibilite.csv`, `couverture_odd.csv`, depuis `research_notes/Article final - comparaisons et ODD/`) ;
   - `kaggle datasets version -p data/build/kaggle-dataset -m "vX.Y.Z – <ce qui change>"` (numéro lu dans `VERSION`, voir `.claude/rules/versionnage.md`).
4. Notebook :
   - `python -I scripts/py_to_ipynb.py notebook/bdmc_exploration.py notebook/bdmc_exploration.ipynb` ;
   - `kaggle kernels push -p notebook` (pas d'option de message : noter le numéro de version Kaggle renvoyé dans `CHANGELOG.md`).
5. Suivre l'exécution : `kaggle kernels status maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` jusqu'à `COMPLETE`. En cas d'`ERROR`, récupérer le log avec `kaggle kernels output ... -p data/build/kaggle-output`.
6. **Contrôler la visibilité après chaque action Kaggle** (envoi du dataset, push d'un notebook, modification de métadonnées) : une requête anonyme, sans jeton, doit recevoir un `403`.
   ```bash
   curl -s -o /dev/null -w "%{http_code}\n" https://www.kaggle.com/api/v1/datasets/view/maudgranger/bien-dans-mes-claquettes
   for k in bien-dans-mes-claquettes-2022-2025-exploration bdmc-violences-bien-etre-et-attente bdmc-sante-consommations-et-ecrans; do
     curl -s -o /dev/null -w "$k %{http_code}\n" "https://www.kaggle.com/api/v1/kernels/pull?userName=maudgranger&kernelSlug=$k"
   done
   ```
   Un `200` veut dire que la ressource est publique : s'arrêter et prévenir l'utilisatrice tout de suite (incident du 2 novembre 2026 : Kaggle refuse le retour en privé d'un dataset).
7. Donner les deux liens à l'utilisatrice et rappeler que tout est privé, d'après le contrôle de l'étape 6.
