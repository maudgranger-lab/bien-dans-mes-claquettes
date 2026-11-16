# Configuration Kaggle

| élément | valeur |
|---|---|
| compte | `maudgranger` |
| dataset | `maudgranger/bien-dans-mes-claquettes` |
| notebook | `maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` |
| article | `maudgranger/bdmc-violences-bien-etre-et-attente` (métadonnées dans `kaggle/article/`, à copier avec le `.ipynb` dans `data/build/kaggle-article/`, puis pousser depuis `data/build`) |
| article final | `maudgranger/bdmc-sante-consommations-et-ecrans` (métadonnées dans `kaggle/article_final/`, à copier avec le `.ipynb` dans `data/build/kaggle-article-final/`, puis pousser depuis `data/build`) ; lit les CSV de comparaison du dataset |
| jeton | `~/.kaggle/access_token` (ne jamais lire ni afficher) |
| visibilité | privée (`is_private: true`) tant que l'utilisatrice ne demande pas autre chose |

## Contraintes de l'environnement Kaggle

- Un kernel poussé par l'API n'a pas Internet : pas de `pip install` dans le notebook.
- Le DuckDB de Kaggle ne lit que les versions de stockage 64 à 66 : la base doit être écrite en `STORAGE_VERSION 'v1.0.0'` (c'est ce que fait `build_bdmc.py`).
- Le notebook trouve la base par `BDMC_DB` ou par `glob("/kaggle/input/**/bdmc.duckdb")`.

- Ne pas utiliser `kaggle datasets metadata --update` sans `"isPrivate": true` dans le fichier : un champ absent rend le dataset public, et Kaggle refuse ensuite le retour en privé. Contrôler la visibilité après toute action (une requête anonyme doit recevoir un 403).
- La CLI échoue si `-p` reçoit un chemin relatif avec des `/` à l'envoi d'un dataset : lancer la commande depuis `data/build` avec `-p kaggle-dataset`.

## Liens

- https://www.kaggle.com/code/maudgranger/bien-dans-mes-claquettes-2022-2025-exploration
- https://www.kaggle.com/datasets/maudgranger/bien-dans-mes-claquettes
- https://www.kaggle.com/code/maudgranger/bdmc-violences-bien-etre-et-attente
- https://www.kaggle.com/code/maudgranger/bdmc-sante-consommations-et-ecrans
