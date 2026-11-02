# Changelog

Toutes les versions du projet, de la plus récente à la plus ancienne. Règles de numérotation : [`.claude/rules/versionnage.md`](.claude/rules/versionnage.md).

## [Non publié]

### Ajouté

- Rapport `reports/Comparaisons BDMC outre mer et régions.md` et ses notes de recherche (`research_notes/`) : données ouvertes comparables à BDMC, limites de l'enquête, rôle de chaque agent.

### Modifié

- `comparabilite` : nouveau niveau « libellé modifié » pour `absences_30j`, `lieu_vie`, `cannabis_30j`, `vapotage_vie` et `participe_activites_quartier`, et notes complétées. Aucun chiffre ne change.
- Notebook : absences présentées comme une rupture de série probable, poids de l'âge sur les baisses du tabac et du cannabis, participation non établie.

## [0.2.0] – 2026-10-27 – Base visible et affichage en fenêtre étroite

La base utilisée est présentée dans le notebook, et les graphiques restent lisibles dans la colonne étroite de Kaggle. Aucun chiffre ne change par rapport à la v0.1.0.

Versions Kaggle correspondantes (privées) : dataset `maudgranger/bien-dans-mes-claquettes` **version 4**, notebook `maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` **version 9**.

### Ajouté

- Notebook, section 1 : cellule « Base utilisée » (chemin, taille, version, date de construction, tables et nombre de lignes) et indications pour télécharger `bdmc.duckdb` (#4).
- `export_figures.py` lit les figures dans le HTML du notebook et accepte une largeur d'export, pour tester l'affichage en fenêtre étroite (#5).

### Corrigé

- Libellés qui se chevauchaient ou étaient coupés en fenêtre étroite (#5) : noms des zones inclinés dans la carte de chaleur par zone, titres de panneaux raccourcis (consommations, écrans), heures inclinées (estime de soi selon le temps d'écran). Tous les graphiques vérifiés à 750 et 900 px.

## [0.1.0] – 2026-10-27 – Phase exploratoire

Première version publiée : les deux éditions de l'enquête réunies dans une base DuckDB et un notebook d'exploration destiné à des analystes.

Versions Kaggle correspondantes (privées) : dataset `maudgranger/bien-dans-mes-claquettes` **version 3**, notebook `maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` **version 6**.

### Ajouté

- Base `bdmc.duckdb` construite à partir des fichiers data.gouv.nc 2022 (2 481 élèves) et 2025 (2 411 élèves) : réponses brutes, questions et choix multiples 2025 décodés, table `harmonise` (49 indicateurs comparables), table `comparabilite`, table `build_info`.
- Exports `harmonise.parquet` et `comparabilite.csv`.
- Notebook d'exploration en 9 sections : profil des répondants, évolution 2022 → 2025 de 40 indicateurs avec intervalles de confiance, consommations, violences, territoires, estime de soi, bien-être et écrans en 2025, méthode et limites, pistes pour le rapport.
- Pour les analystes : code masqué, encadré « Lecture du graphique » avant chacun des 10 graphiques, et contrôle automatique `check_notebook.py` (#2).
- Version du projet dans `VERSION` et dans la table `build_info` (clé `version`) (#3).
- Script `telecharger.py` pour récupérer les fichiers sources.
- Organisation pour Claude Code : `AGENTS.md`, `CLAUDE.md`, règles (`.claude/rules/`), skills `/publier-kaggle` et `/publier-release`, agents de relecture et de sécurité, hook de contrôle des commandes.
- Règles de suivi des issues GitHub (cases cochées au fil du travail, script `cocher_issue.py`) et de versionnage (#3).

### Corrigé

- Graphiques Plotly invisibles dans la visionneuse Kaggle : plotly.js est maintenant embarqué dans le notebook (#1).

[0.2.0]: https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v0.2.0
[0.1.0]: https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v0.1.0
