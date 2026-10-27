---
name: publier-kaggle
description: Publie une nouvelle version du dataset et du notebook BDMC sur Kaggle, en privé. À utiliser quand on demande de publier, pousser ou mettre à jour le notebook ou la base sur Kaggle.
---

# Publier sur Kaggle

Lire d'abord `kaggle-config.md` (identifiants et contraintes de l'environnement Kaggle).

1. Vérifier l'accès sans lire le jeton : `kaggle datasets list --mine`.
2. Reconstruire et contrôler la base (voir `.claude/rules/testing.md`).
3. Dataset, si la base a changé :
   - copier dans un dossier de publication `data/build/kaggle-dataset/` : `bdmc.duckdb`, `harmonise.parquet`, `comparabilite.csv`, `scripts/build_bdmc.py`, `kaggle/dataset/dataset-metadata.json` ;
   - `kaggle datasets version -p data/build/kaggle-dataset -m "<ce qui change>"`.
4. Notebook :
   - `python -I scripts/py_to_ipynb.py notebook/bdmc_exploration.py notebook/bdmc_exploration.ipynb` ;
   - `kaggle kernels push -p notebook`.
5. Suivre l'exécution : `kaggle kernels status maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` jusqu'à `COMPLETE`. En cas d'`ERROR`, récupérer le log avec `kaggle kernels output ... -p data/build/kaggle-output`.
6. Donner les deux liens à l'utilisatrice et rappeler que tout est privé.
