# Bien dans mes Claquettes 2022-2025

Exploration des enquêtes « Bien dans mes Claquettes » auprès des élèves de 3ᵉ de la province Sud (Nouvelle-Calédonie) : consommations, violences, écrans, sommeil, bien-être. Les deux éditions (2022 et 2025) sont réunies dans une base DuckDB, et un notebook en présente les résultats sur Kaggle.

## Livrables

Le rapport d'exercice et l'article d'analyse, en PDF, sont dans [`livrables/`](livrables/) (version 1.0.0). La vidéo de présentation (13 min 42) est [sur YouTube](https://youtu.be/HzwGt8jeZyY) et dans la [release v1.0.0](https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v1.0.0).

## Démarrer

```bash
pip install -r requirements.txt
python -I scripts/telecharger.py data/raw
python -I scripts/build_bdmc.py data/raw data/build/bdmc.duckdb
python -I scripts/check_bdmc.py data/build/bdmc.duckdb
```

Les autres commandes sont dans [AGENTS.md](AGENTS.md).

## Versions

Versionnage sémantique adapté aux données (voir [CHANGELOG.md](CHANGELOG.md)). Chaque [release](https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases) joint la base `bdmc.duckdb` et ses exports ; la table `build_info` indique la version d'une base.

## Travailler avec une équipe d'IA

Le dépôt suit la structure de projet Claude Code : chaque fichier joue le rôle d'un document qu'on remettrait à un nouveau membre de l'équipe.

| fichier | rôle |
|---|---|
| `AGENTS.md` | livret d'accueil commun à tous les assistants (Claude Code, Codex, Cursor, Copilot) |
| `CLAUDE.md` | importe `AGENTS.md` et ajoute les consignes propres à Claude Code |
| `CLAUDE.local.md` | notes personnelles du poste, non versionnées |
| `.mcp.json` | intégrations MCP partagées (aucune pour l'instant) |
| `.claude/settings.json` | permissions et hooks : ce que l'IA peut faire seule, ce qui demande confirmation, ce qui est interdit |
| `.claude/rules/` | règlement intérieur par sujet : style de code, contrôles, conventions de données, suivi des issues GitHub |
| `.claude/skills/` | procédures : `/publier-kaggle` (publication sur Kaggle) et `/publier-release` (release GitHub versionnée) |
| `.claude/agents/` | spécialistes : `relecteur-analyse` (chiffres et méthode), `auditeur-securite` (secrets et données sensibles) |
| `.claude/hooks/validate-bash.sh` | contrôle automatique qui bloque la lecture du jeton Kaggle, la publication publique et `git push --force` |

## Source et licence des données

Agence Sanitaire et Sociale de la Nouvelle-Calédonie pour la province Sud, publiées sur data.gouv.nc ([bdmc22](https://data.gouv.nc/explore/dataset/bdmc22/), [bdmc25](https://data.gouv.nc/explore/dataset/bdmc25/)) sous Licence Ouverte v2.0 (Etalab). Ce dépôt ne contient pas les données : `scripts/telecharger.py` les récupère.
