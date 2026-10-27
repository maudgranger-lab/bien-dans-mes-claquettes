---
paths:
  - "scripts/**/*.py"
  - "notebook/**/*.py"
---

# Style de code

## Python

- Scripts courts, un rôle chacun, chemins passés en arguments (`sys.argv`), jamais codés en dur.
- Docstring d'en-tête en français : ce que fait le script et sa ligne `Usage :`.
- Lancer avec `python -I` ; sorties console en ASCII ou UTF-8 explicite (la console Windows est en cp1252).
- Pas de dépendance hors `requirements.txt`.

## SQL DuckDB

- Lire les Excel avec `read_xlsx(..., all_varchar=true)` : les colonnes mélangent texte et nombres.
- Recodages dans des `CREATE TEMP MACRO`, réutilisés d'une édition à l'autre.
- `GROUP BY` explicite (`GROUP BY 1, 2`) dès qu'une fenêtre porte sur un agrégat : DuckDB 2.0 refuse `GROUP BY ALL` dans ce cas.
- Doubler les apostrophes des libellés insérés dans une requête (`lib.replace("'", "''")`).
- Écrire la base finale avec `ATTACH ... (STORAGE_VERSION 'v1.0.0')` puis `COPY FROM DATABASE` : Kaggle ne lit pas le stockage 2.0.

## Graphiques (Plotly)

- Palette : 2022 `#eb6834`, 2025 `#2a78d6` ; Fille `#6250d6`, Garçon `#1baf7a` (toujours étiqueté) ; ordinal `#86b6ef / #2a78d6 / #104281` ; divergent bleu ↔ gris `#f0efec` ↔ rouge `#e34948`.
- Le gabarit personnalisé remet `automargin=True` sur les axes.
- Légende en haut à droite (`x=1, xanchor="right", y=1.06`), marge haute 110.
