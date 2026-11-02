---
paths:
  - "scripts/build_bdmc.py"
  - "notebook/**"
---

# Conventions de données

## Contrat de `bdmc.duckdb`

Ces tables sont lues par le notebook et par les utilisateurs du dataset Kaggle : ne pas renommer une table ou une colonne sans mettre à jour le notebook et `kaggle/dataset/dataset-metadata.json`.

| table | clé | contenu |
|---|---|---|
| `reponse_2022` | ligne | brut 2022, noms de colonnes d'origine |
| `reponse_2025` | ligne | brut 2025, colonnes = code question |
| `question_2025` | `question` | intitulés |
| `option_2025` | `question, code` | libellés des modalités, colonne `source` |
| `choix_multiple_2025` | `id_eleve, question, code` | une ligne par option cochée |
| `harmonise` | `edition, id_eleve` | indicateurs communs aux deux éditions |
| `comparabilite` | `indicateur` | thème, niveau, note de recodage |
| `correspondance_odd` | `indicateur, cible, indicateur_onu` | rattachement aux cibles ODD : lien (`contenu proche`, `thématique`, `contexte`), limites |

## Recodages

- Corrections de codes : `VS15b` → `VSC15b` ; la seconde colonne `VF4b` devient `VF4c`.
- VF14a–e : libellés repris de 2022, `source = 'déduit de 2022'` (à confirmer avec l'ASS-NC).
- Heures : une heure ronde va dans la classe qui se termine à cette heure ; un coucher entre 5 h et 12 h devient NULL.

## Comparaisons entre éditions

- Écart de deux proportions avec IC à 95 % ; « significatif » seulement si l'IC exclut 0.
- Estime de soi (Rosenberg, 10 items, c, e, h, i, j inversés, score 10–40) et bien-être : 2025 seulement.
