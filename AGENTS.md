# Bien dans mes Claquettes 2022-2025

Analyse des enquêtes « Bien dans mes Claquettes » (BDMC) : élèves de 3ᵉ de la province Sud (Nouvelle-Calédonie), éditions 2022 (2 481 élèves) et 2025 (2 411 élèves). Données ouvertes ASS-NC / province Sud publiées sur data.gouv.nc (Licence Ouverte v2.0).

Le projet produit :

- `bdmc.duckdb` : les deux éditions dans une base DuckDB, avec une table `harmonise` (49 indicateurs comparables) ;
- un notebook d'exploration en français, publié sur Kaggle avec la base en dataset ;
- un article Kaggle (Python, Plotly) et un rapport PDF (R, ggplot2, Quarto) qui partagent les mêmes chiffres.

## Stack

- Python 3.14, DuckDB 2.0 (extension `excel`), Plotly 7.1, nbclient, kaleido
- Kaggle CLI 2.2.5 (jeton dans `~/.kaggle/access_token`)
- Rapport PDF : R 4.4, ggplot2, Quarto (sortie Typst, sans LaTeX), dans un environnement pixi (`rapport/pixi.toml`). R ne lit pas la base : le paquet R `duckdb` de conda-forge ne se charge pas sous Windows, les tables passent par CSV.
- Windows : PowerShell et Git Bash

## Commandes

```bash
python -I scripts/telecharger.py data/raw                       # sources data.gouv.nc
python -I scripts/build_bdmc.py data/raw data/build/bdmc.duckdb # construit la base
python -I scripts/check_bdmc.py data/build/bdmc.duckdb          # contrôles qualité
python -I scripts/export_tables.py data/build/bdmc.duckdb       # parquet + csv à côté de la base
python -I scripts/py_to_ipynb.py notebook/bdmc_exploration.py notebook/bdmc_exploration.ipynb
BDMC_DB=data/build/bdmc.duckdb python -I scripts/run_notebook.py notebook/bdmc_exploration.ipynb data/build/executed.ipynb data/build/sorties.txt
python -I scripts/check_notebook.py data/build/executed.ipynb   # code masqué, une « Lecture » avant chaque graphique
python -I scripts/py_to_ipynb.py notebook/bdmc_article_final.py notebook/bdmc_article_final.ipynb
BDMC_DB=data/build/bdmc.duckdb BDMC_EXT="research_notes/Article final - comparaisons et ODD" python -I scripts/run_notebook.py notebook/bdmc_article_final.ipynb data/build/final_exec.ipynb data/build/final_sorties.txt
python -I scripts/couverture_odd.py "research_notes/Article final - comparaisons et ODD"  # tableau de couverture ODD
python -I scripts/export_rapport.py data/build/bdmc.duckdb data/build/rapport  # tables du rapport PDF
cd rapport && pixi run quarto render bdmc_article.qmd           # rapport/bdmc_article.pdf (article)
cd rapport && pixi run quarto render bdmc_rapport.qmd           # rapport/bdmc_rapport.pdf (rapport)
```

Le notebook s'adresse à des analystes : chaque cellule de code porte `# %% [hide-input]` (sortie visible) ou `# %% [hide-all]` (préparation), et chaque graphique est précédé d'une cellule markdown « **Lecture du graphique** ».

## Organisation

| dossier | contenu |
|---|---|
| `scripts/` | construction, contrôles, conversion et exécution du notebook |
| `notebook/` | source du notebook (format percent `# %%`) et métadonnées du kernel Kaggle |
| `rapport/` | rapport PDF : source Quarto, charte ggplot2 (`R/charte.R`), environnement pixi |
| `kaggle/dataset/` | métadonnées du dataset Kaggle |
| `data/raw/` | fichiers sources téléchargés (non versionnés) |
| `data/build/` | base, exports, notebook exécuté (non versionnés) |

## Règles à ne jamais enfreindre

- Ne jamais lire, afficher ni copier le jeton Kaggle. Tester l'accès avec `kaggle datasets list --mine`.
- Ne rien publier en public sur Kaggle sans demande explicite : `is_private` reste `true`.
- Ne jamais modifier les fichiers de `data/raw/`. Toute correction passe par `build_bdmc.py`.
- Seuls les indicateurs de la table `comparabilite` se comparent entre 2022 et 2025. L'estime de soi, le bien-être, la communauté et le temps d'écran ne sont pas comparables.
- Chaque chiffre cité dans un commentaire est vérifié par une requête, jamais estimé.
