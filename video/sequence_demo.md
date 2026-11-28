# Séquence « Démo » et nouvelles versions de S3 et S4

Nouvel ordre de la vidéo : S0, S1, S2, **S3 courte**, **D (démo, environ 3 min)**, **S4 courte**, S5, S6, S7, S8, générique.

Toutes les commandes ont été testées le 2026-11-28 : téléchargement 15 s, construction 10 s, contrôles 1 s. Tous les chiffres cités sortent des requêtes ci-dessous.

---

## 1. Préparer l'écran (hors caméra)

- Écran en **1920×1080**, mise à l'échelle Windows à 100 % si possible.
- Ouvrir **Windows Terminal (PowerShell)** en plein écran, police agrandie : Ctrl et + jusqu'à 20 points environ.
- Ouvrir **VS Code** sur le dépôt, police agrandie (Ctrl et +), barre latérale fermée (Ctrl+B).
- Dans le terminal, avant de lancer l'enregistrement :

```powershell
cd $HOME\Projets\bien-dans-mes-claquettes
$py = "$env:LOCALAPPDATA\Programs\Python\Python314\python.exe"
$duckdb = "$env:LOCALAPPDATA\Programs\DuckDB\duckdb.exe"
Remove-Item -Recurse -Force data\build\demo -ErrorAction SilentlyContinue
cls
```

La démo travaille dans `data/build/demo/`, qui n'est pas versionné. **`data/raw/` n'est jamais touché.**

## 2. Enregistrer l'écran

- **Win+Alt+R** démarre et arrête l'enregistrement (Xbox Game Bar). Il filme la fenêtre active : enregistre le terminal, puis VS Code, en deux fichiers.
- Enregistre l'écran **sans parler**. Tu enregistreras ensuite la voix comme pour les autres séquences et je calerai les images sur ta voix. Si tu préfères parler en direct, c'est possible aussi.
- Laisse **2 à 3 secondes** entre deux commandes, pour que je puisse couper.

### Fichier 1 : terminal (`D-terminal.mp4`)

Tape les commandes (ne les colle pas : voir la frappe rend la démo vivante) :

```powershell
& $py -I scripts/telecharger.py data/build/demo/raw
& $py -I scripts/build_bdmc.py data/build/demo/raw data/build/demo/bdmc.duckdb
& $py -I scripts/check_bdmc.py data/build/demo/bdmc.duckdb
```

Laisse défiler le contrôle jusqu'au bout, puis :

```powershell
& $duckdb -readonly data/build/demo/bdmc.duckdb
```

Dans DuckDB, une requête à la fois :

```sql
SELECT edition, count(*) AS eleves FROM harmonise GROUP BY 1 ORDER BY 1;
SELECT niveau, count(*) AS indicateurs FROM comparabilite GROUP BY 1 ORDER BY 2 DESC;
SELECT indicateur, niveau, note FROM comparabilite WHERE indicateur = 'victime_verbale';
SELECT round(100 * avg(tabac_30j::INT), 1) AS tabac_30j_pct FROM harmonise WHERE edition = 2022;
.quit
```

Puis :

```powershell
kaggle datasets list --mine
```

Ce que tu dois voir :

| commande | résultat attendu |
|---|---|
| téléchargement | 4 fichiers (bdmc22.xlsx 2 778 557 octets…) |
| construction | 9 tables, dont `reponse_2022 2481`, `reponse_2025 2411`, `comparabilite 49` |
| contrôle | en fin de sortie : `VSC15: Code 8 (non documenté) → 783` et `17 rattachements, 0 indicateur(s) inconnu(s)` |
| élèves | 2022 : 2481 ; 2025 : 2411 |
| contrat | identique 22, recodé 21, libellé modifié 5, 2025 seulement 1 |
| tabac 2022 | 26.2 |
| Kaggle | une ligne `maudgranger/bien-dans-mes-claquettes` |

### Fichier 2 : code (`D-code.mp4`)

Dans VS Code, ouvre `scripts/build_bdmc.py` et montre successivement, en restant environ 8 secondes sur chacun :

1. **lignes 133 à 136** : la macro `victime(x)` (Ctrl+G puis 133) ;
2. **ligne 189** : `victime(Victime_violence_verbale) AS victime_verbale` (2022) ;
3. **ligne 245** : `VL3a AS victime_verbale` (2025) ;
4. **ligne 300** : la ligne `("victime_verbale", "Violences", … "recodé", …)` de la table `comparabilite`.

Tu peux surligner chaque ligne en la sélectionnant à la souris, c'est ce qui guide l'œil.

---

## 3. Voix off de la séquence D (environ 2 min 50)

À enregistrer comme les autres séquences, en un fichier `BDMC-D.m4a`. Les titres entre crochets ne se lisent pas, ils me disent quelle image placer.

[D1 · Architecture et formats : schéma animé, je le fabrique]

Voici l'architecture du projet. La source : l'API de data.gouv.nc, le portail de données ouvertes calédonien. Un premier script télécharge les deux fichiers Excel de l'enquête et leurs questionnaires. Un second, build_bdmc.py, les charge dans DuckDB et produit une base en un seul fichier : les réponses brutes, une table harmonisée, et un contrat d'échange, la table comparabilité. La base est publiée sur Kaggle par son API, et exportée en CSV pour le rapport en R.
Pourquoi DuckDB plutôt qu'un serveur comme PostgreSQL ? Rien à installer : un seul fichier, que n'importe quel analyste peut télécharger et interroger en SQL. Et Parquet ou CSV pour tous les autres outils.

[D2 · Démo : enregistrement du terminal]

Place à la démonstration. Le téléchargement appelle l'API et récupère les fichiers. La construction prend une dizaine de secondes : neuf tables, 2 481 réponses pour 2022 et 2 411 pour 2025. Le contrôle vérifie les valeurs manquantes et les modalités, et repère ce que le fichier ne documente pas, comme ce code 8, utilisé 783 fois, que nous signalons plutôt que de le deviner.
J'interroge la base. Le contrat : sur 49 indicateurs, 22 sont identiques, 21 recodés, 5 ont un libellé modifié, et un seul n'existe qu'en 2025. Chaque recodage est documenté dans la table. Et une requête suffit pour retrouver un chiffre de l'article : 26,2 % des élèves ont fumé dans le mois, en 2022.

[D3 · Code : enregistrement de VS Code]

Ce code, Claude l'a écrit à partir de mes consignes. En 2022, l'élève donnait le nombre de violences verbales subies, de une à plus de cinq fois ; en 2025, il choisit une classe : jamais, une à deux fois, trois fois ou plus. Cette macro DuckDB ramène les réponses de 2022 dans les classes de 2025. Le compromis : on perd du détail, mais on gagne une comparaison. Et la table comparabilité documente ce choix pour qui réutilise la base.

[D4 · Robustesse : cartes animées, je les fabrique]

Côté robustesse : le jeton Kaggle n'est jamais affiché, ni par moi ni par Claude ; on vérifie l'accès sans le lire. Les fichiers sources ne sont jamais modifiés : chaque correction, comme deux codes de colonne mal saisis, passe par le script et reste traçable. Et depuis l'incident que je raconterai plus loin, la procédure de publication impose de contrôler que le dataset reste privé.

---

## 4. S3 courte (environ 1 min)

À enregistrer en `BDMC-S3_V3.m4a`. Les livrables sont maintenant présentés dans la démo.

Que disent ces données ? Des choses nettes. Chaque chiffre que je vais citer vient d'une seule édition : ce ne sont pas des évolutions.
En 2022, 26 % des élèves de 3ᵉ ont fumé du tabac au moins une fois dans le mois, et 14 % ont consommé du cannabis.
Côté écrans, en 2025, environ un élève sur quatre, 24 %, déclare six heures d'écran ou plus un jour de cours. Cette question n'existait pas en 2022 : aucune évolution n'est mesurable.
En 2025, près de trois élèves sur dix disent avoir « parfois envie de se faire du mal ». Chez les filles, c'est 28 % parmi celles qui n'ont subi aucune violence, et environ 70 % parmi celles qui en ont subi trois ou quatre types, un petit groupe, donc un chiffre moins précis. L'association est forte, mais l'enquête ne dit pas ce qui vient en premier.
Un collégien sur quatre qui a fumé dans le mois : ça semble beaucoup. Mais pour savoir si c'est beaucoup, il faut une référence. Il faut comparer.

## 5. S4 courte (environ 2 min 30)

À enregistrer en `BDMC-S4_V3.m4a`. Le passage « 369 colonnes contre 209 » est retiré : la démo le montre avec la table comparabilité.

J'ai donc cherché à situer ces élèves par rapport à des jeunes de plus en plus éloignés : six cercles, de la Province Sud au monde. Je m'attendais à ce que la comparaison se dégrade avec la distance. Les données, elles, n'avaient pas lu mon plan.
Dans le reste de la Nouvelle-Calédonie, le Baromètre Santé Jeune couvre les trois provinces, mais il interroge les 10-18 ans, avec d'autres questions. Dans le Pacifique français, les enquêtes de l'OMS en Polynésie et à Wallis-et-Futuna n'ont ni les mêmes âges, ni les mêmes années, ni les mêmes questions.
Il faut aller jusqu'aux outre-mer et à la France pour une vraie comparaison : l'OFDT publie les consommations des élèves de 3ᵉ en métropole, à La Réunion et en Guyane. Face à la métropole en 2021, la Province Sud en 2022 est deux fois et demie plus élevée pour le tabac, près de quatre fois pour le cannabis, presque deux fois pour l'essai de la cigarette électronique, et au même niveau pour l'alcool. Ce sont des ordres de grandeur, mais les écarts sont nets.
Et dans le monde ? Sur la santé, la base des Objectifs de développement durable de l'ONU compte 95 points de données pour la Nouvelle-Calédonie, contre 1 413 pour la France. Ni le tabac, ni le suicide, ni les violences subies par les jeunes n'y figurent. Au Global Data Barometer, la politique de données ouvertes calédonienne obtient 80 sur 100, mais ses usages documentés seulement 13. Ce second chiffre est à lire avec prudence, mais il rappelle qu'ouvrir ne suffit pas : encore faut-il que quelqu'un s'en serve.
Bilan : sur dix-sept comparaisons explorées, deux seulement sont solides, si l'on exige la même classe et des questions proches : la métropole, et deux outre-mer, La Réunion et la Guyane. Et seulement pour les consommations.
Le plus proche n'est pas le plus comparable : ce n'est pas la distance qui empêche de comparer, c'est l'absence de questions communes. Ce manque, les institutions le connaissent : le Sénat appelle à « stopper l'inégalité statistique des outre-mer en matière de santé ».

---

## Durée estimée

| partie | durée |
|---|---|
| S0 à S2 (V2) | 2 min 50 |
| S3 courte | 1 min |
| D | 2 min 50 |
| S4 courte | 2 min 30 |
| S5 à S8 (V2, répétitions coupées) | 4 min 50 |
| titres, générique | 30 s |
| **total** | **environ 14 min 30** |

Si on dépasse, je resserre les pauses et les transitions. C'est le premier levier ; on ne coupe du texte qu'en dernier recours.
