# Configuration Kaggle

| élément | valeur |
|---|---|
| compte | `maudgranger` |
| dataset | `maudgranger/bien-dans-mes-claquettes` |
| notebook | `maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` |
| jeton | `~/.kaggle/access_token` (ne jamais lire ni afficher) |
| visibilité | privée (`is_private: true`) tant que l'utilisatrice ne demande pas autre chose |

## Contraintes de l'environnement Kaggle

- Un kernel poussé par l'API n'a pas Internet : pas de `pip install` dans le notebook.
- Le DuckDB de Kaggle ne lit que les versions de stockage 64 à 66 : la base doit être écrite en `STORAGE_VERSION 'v1.0.0'` (c'est ce que fait `build_bdmc.py`).
- Le notebook trouve la base par `BDMC_DB` ou par `glob("/kaggle/input/**/bdmc.duckdb")`.

## Liens

- https://www.kaggle.com/code/maudgranger/bien-dans-mes-claquettes-2022-2025-exploration
- https://www.kaggle.com/datasets/maudgranger/bien-dans-mes-claquettes
