# Changelog

Toutes les versions du projet, de la plus récente à la plus ancienne. Règles de numérotation : [`.claude/rules/versionnage.md`](.claude/rules/versionnage.md).

## [Non publié]

### Supprimé

- Montages V1 à V3 de la vidéo (sous-titres, plans de montage, scripts de `video/montage/`) : seule la V4 finale reste, les anciennes versions sont dans l'historique Git et la release v1.0.0.
- `settings.json` à la racine : préférences d'éditeur commitées par erreur.

### Ajouté

- `video/README.md` : contenu du dossier vidéo et chaîne de montage finale.
- Vidéo de présentation : lien YouTube dans le README, `livrables/` et `video/README.md` ; vidéo et sous-titres joints à la release v1.0.0.

## [1.0.0] – 2026-11-30 – Livraison finale : article, rapport et vidéo

Version rendue pour l'évaluation (MIAGE, Interopérabilité des SI) : refonte visuelle de l'article final, rapport d'exercice, vidéo et premiers fichiers d'interopérabilité. Dépôt GitHub public. Aucun chiffre de `harmonise` ne change : la base est identique à la v0.5.0, seule sa table `build_info` porte le nouveau numéro.

Versions Kaggle correspondantes (privées) : article `maudgranger/bdmc-sante-consommations-et-ecrans` **version 5** (bulles imbriquées), **version 6** (page de titre, triangle, références numérotées), **version 7** (remarques du professeur), **version 8** (correction sur le Global Data Barometer), **version 9** (relecture finale), **version 10** (lien vers le dépôt public), **version 11** (dépôt cité en référence [13]). Dataset `maudgranger/bien-dans-mes-claquettes` republié en privé avec le message v1.0.0.

### Ajouté

- Dossier `livrables/` : versions finales des PDF (article, rapport, diapositives de la vidéo) et du carrousel, lisibles directement sur GitHub ; mêmes PDF joints à la release v1.0.0.
- Le dépôt public est cité comme source : référence [13] de l'article (PDF et Kaggle), [21] du rapport.
- Page de titre du rapport PDF avec un visuel (`rapport/couverture.svg` : claquettes orange 2022 et bleue 2025, lagon, bulles de la figure 1) ; le même visuel sert de bandeau de titre à l'article Kaggle. Gabarit `rapport/typst-show.typ` ; `py_to_ipynb.py` accepte `@@inclure:<chemin>@@` pour embarquer le visuel dans le notebook.
- Section 4 : paragraphe sur les baromètres de la donnée ouverte (Global Data Barometer 2022, Open Data Barometer 2016), qui ne couvrent aucun territoire insulaire du Pacifique.
- Rapport d'exercice `rapport/bdmc_exercice.qmd` (« Des données ouvertes, mais parcellaires ») : démarche humain et IA, six cercles de comparaison (2 comparaisons solides sur 17 explorées, avec test de sensibilité), travaux existants (Sénat, Chambre territoriale des comptes, CESE, CESAP, Communauté du Pacifique), lecture par le cadre européen d'interopérabilité, architecture cible, sept recommandations, trois relectures par des IA en annexe, références cliquables. Page de garde avec résumé et icônes ODD (Wikimedia Commons, domaine public).
- `scripts/catalogue_bdmc.py` : dictionnaire des variables au format DDI-Codebook 2.5 et fiche de catalogue DCAT (JSON-LD), générés depuis `bdmc.duckdb` dans `catalogue/` ; effectifs inférieurs à 10 affichés « < 10 ».
- `scripts/marges_exercice.py` : intervalles de confiance (Wilson) des chiffres BDMC cités dans le rapport d'exercice et des rapports à la métropole (Katz).
- `scripts/validation/` : validation du dictionnaire DDI contre le schéma XSD officiel DDI-Codebook 2.5 (Java, sans dépendance) et de la fiche DCAT contre les contraintes SHACL de DCAT-AP 3.0 (`pyshacl`, dépendance à part dans `requirements-validation.txt`). Les deux fichiers sont valides : 0 erreur XSD, fiche conforme DCAT-AP.
- Rapport d'exercice : section sur le niveau juridique et la gouvernance de l'interopérabilité (qui publie, jusqu'où, qui fait respecter les standards), cercles numérotés dans la figure de synthèse.
- Carrousel de 4 images carrées pour les réseaux sociaux (`rapport/carrousel.R`, `rapport/carrousel.typ`, images dans `rapport/carrousel/`).
- Visuel de couverture : îlot et phare Amédée, carte de la Nouvelle-Calédonie sur la claquette bleue. Gabarit Typst : en-têtes de tableau en gras, liens colorés, page de garde avec résumé quand le document en a un.
- `video/diapos.typ` : 19 diapositives 16:9 de la vidéo, une par temps fort de la voix off, avec les figures du rapport (`video/figures/`) ; export PDF `video/diapos.pdf` et PNG 1920 x 1080 (`video/diapos/`, non versionné).
- `video/script_voix_off.md` : séquencier et voix off de la vidéo de présentation (environ 14 min, huit séquences, images à montrer pour chacune), chiffres relus par l'agent `relecteur-analyse`.
- Vidéo d'évaluation (13 min 42, V4) : cartons et calques animés (`video/anim.typ`), cartes Natural Earth, extraits du rapport, démonstration réelle en terminal, scripts de montage calés sur les mots de la voix off (`video/montage/outils/`), plans de montage et sous-titres. Vidéo, voix et logos non versionnés.

### Modifié

- Figure 1 (consommations) en bulles imbriquées, dans l'article Kaggle et le rapport PDF : surface proportionnelle à la part d'élèves, cercle de référence à 100 %, rapport à la métropole écrit sous chaque produit, marge d'erreur dans la légende. L'alcool, au même niveau qu'en métropole, sort du graphique et reste dans le texte. Disposition en triangle (tabac et cigarette électronique en haut, cannabis dessous) pour des étiquettes lisibles.
- Sources citées par renvois numérotés [1] à [12] dans le texte et sous les figures, avec une section « Références » complète (auteurs, titre, éditeur, date, lien) en fin d'article, identique dans les deux versions.

- Noms des documents PDF : le rapport d'exercice `rapport/bdmc_exercice.qmd` devient `rapport/bdmc_rapport.qmd`, l'ancien rapport d'analyse `rapport/bdmc_rapport.qmd` devient `rapport/bdmc_article.qmd` (version PDF de l'article Kaggle).
- Rapport : chapitres et sous-chapitres non numérotés (renvois internes par titre) ; les sept cases des recommandations ont toutes la même hauteur. La métropole n'est plus présentée comme « la seule comparaison solide » (il y en a deux, avec les outre-mer), et l'idée « plus on s'éloigne, moins on compare » est remplacée par « le plus proche n'est pas le plus comparable » (démarche en cercles, synthèse, conclusion).
- Carrousel réorganisé pour les institutions et le public intéressé par l'open data calédonien : le constat « 2 comparaisons solides sur 17 » dès l'image 1, en image 2 « Presque partout, la comparaison s'arrête » et ses raisons (questions, âges, années), la comparaison avec la métropole en image 3 avec quatre étiquettes de même taille, ce que les institutions peuvent faire en image 4 ; sigles explicités, ratios présentés comme des ordres de grandeur. Chiffres relus par l'agent `relecteur-analyse`.

- Rapport d'analyse et article Kaggle, à la suite des remarques du professeur (23 novembre 2026) : sous-titre qui nomme la Nouvelle-Calédonie, résumé et page de garde du rapport d'exercice, encadré sur la province Sud, ni table des matières ni sections numérotées, figure des consommations en barres (quatre produits, alcool compris), figure des écrans fusionnée sur deux seuils communs (2 h et 6 h), figure bien-être réduite au pourcentage « envie de me faire du mal », HBSC expliqué, section réseaux sociaux raccourcie, synthèse « En résumé », tournures « X, pas Y » reformulées.

- Rapport : huitième recommandation, une charte calédonienne de l'open data (méthodes, documentation et formats de restitution communs, adoptés par les producteurs) ; conclusion élargie aux utilisateurs de l'open data hors des institutions, à l'interopérabilité comme réflexion commune et à la vérification des travaux menés avec l'IA.

### Corrigé

- Relecture finale (agent `relecteur-analyse`, tous les chiffres recalculés, aucun écart) : formulations prudentes dans les deux articles (« l'envie de se faire du mal » au lieu de « mal-être déclaré », écart d'alcool « plus marqué à 17 ans qu'en 3ᵉ » au lieu d'une progression, réseaux sociaux « du même ordre » que la moyenne HBSC) ; l'article PDF se nomme « article » ; phrase erronée sur l'ordre des références retirée ; rapport mis à jour (24 commits au 17 novembre, pistes ouvertes, statut Kaggle, légende de la figure par province). Article Kaggle republié en privé, version 9.
- Procédure `/publier-kaggle` : visibilité privée vérifiée dans les métadonnées avant envoi et contrôle anonyme (403 attendu) après chaque action ; l'auditeur de sécurité vérifie les quatre fichiers de métadonnées Kaggle.
- Hook `validate-bash.sh` réellement branché : le README le présentait comme actif, mais aucun `.claude/settings.json` ne l'appelait. Le fichier déclare désormais le hook (PreToolUse, Bash et PowerShell) et interdit la lecture de `~/.kaggle/` ainsi que `git push --force`. Testé sur 8 cas (5 refus attendus, 3 commandes autorisées) et en conditions réelles dans Claude Code.
- Dépôt GitHub rendu public à la demande du professeur (projet sur des données ouvertes) : la mention « privé, accessible sur demande » est remplacée par l'adresse du dépôt dans les deux articles et le rapport. Historique vérifié avant ouverture : aucun secret, aucune donnée, aucun chemin personnel.

- Global Data Barometer : la Nouvelle-Calédonie figure bien dans la première édition (p. 106 de la version française : score global 30,7 sur 100, politique de données ouvertes 80), seul territoire insulaire du Pacifique évalué hors Australie et Nouvelle-Zélande ; la deuxième édition ne couvre que l'Afrique, l'Amérique latine et les Caraïbes. Rapport, article PDF et source du notebook corrigés (article Kaggle republié en privé, version 8). Chiffres relus par l'agent `relecteur-analyse`.
- Rapport, conclusion : BDMC « invite tous les élèves de 3ᵉ de la province Sud », et non « tous les élèves d'une classe d'âge ».
- Écrans : les écarts filles-garçons sont significatifs à 2 heures ou plus, pas à 6 heures ou plus (jour de cours comme week-end) ; l'article calcule désormais les quatre intervalles.
- Dictionnaire DDI : attribut `otherType` sans espace (`effectif_2022`), qui provoquait 732 erreurs de validation XSD.
- Fiche DCAT alignée sur DCAT-AP 3.0 : vocabulaires d'autorité de l'UE (pays, langue, thèmes, types de fichiers), période datée, standard DDI identifié par son adresse, identifiants `urn:bdmc:`, mention de l'adresse d'accès Kaggle privée.
- La source de la figure 1 est la note OFDT « Usages de drogues chez les adolescents en Martinique, en Guyane et à La Réunion » (juin 2022, tableau 3, p. 9), et non une note sur les seuls élèves de 3ᵉ. Les chiffres ne changent pas.

## [0.5.0] – 2026-11-16 – Article final : France, Pacifique et ODD

L'article final situe les consommations, les écrans, le bien-être et les violences des élèves de 3ᵉ en France, dans le Pacifique et dans les ODD de l'ONU, en deux versions aux mêmes chiffres (Kaggle et PDF). Le dataset Kaggle ajoute les fichiers de comparaison lus par l'article. Aucun chiffre de `harmonise` ne change par rapport à la v0.4.0.

Versions Kaggle correspondantes (privées) : dataset `maudgranger/bien-dans-mes-claquettes` **version 3** (numéro déduit), article `maudgranger/bdmc-sante-consommations-et-ecrans` **version 4**.

### Ajouté

- Article final `notebook/bdmc_article_final.py` : consommations (comparaison EnCLASS, repère ONU 3.5.2, ESCAPAD à 17 ans, tableau Pacifique), écrans (temps d'écran 2025, usage problématique des réseaux sociaux), bien-être et violences (tableau Pacifique des idées suicidaires, sans comparaison de niveau), la Nouvelle-Calédonie dans la base ODD de l'ONU (observations par objectif, tableau de couverture), limites ; 6 graphiques.
- Rapport PDF `rapport/bdmc_rapport.qmd` : mêmes sections, mêmes textes et mêmes chiffres que l'article.
- `scripts/couverture_odd.py` et `couverture_odd.csv` : années disponibles par territoire pour les indicateurs ONU proches des thèmes de BDMC.
- Dataset Kaggle : `smds_comparaison.csv`, `onu_sdg_extrait.csv`, `onu_sdg_disponibilite.csv`, `couverture_odd.csv`.
- `comparateurs_externes.csv` : valeurs BSJ (Pacifique), ESCAPAD 2022/2023 et EnCLASS 2024 vérifiées dans les PDF le 2026-11-16, avec leur page.

### Corrigé

- Article Kaggle : figures numérotées et légendées comme dans le PDF, source sous chaque graphique, section « Sources » avec les liens, sous-titres 1.1 à 4.2 comme dans le PDF, titres retirés des graphiques Plotly (#7).
- Égalité des 56 observations de la Nouvelle-Calédonie et de Wallis-et-Futuna pour l'objectif 4 : coïncidence, les séries diffèrent (vérifié dans l'API ONU).

## [0.4.0] – 2026-11-02 – Article d'étude et rattachement aux ODD

Un article croise violences, bien-être, attente et consommations, et la base relie ses indicateurs aux cibles ODD de l'ONU. Aucun chiffre de `harmonise` ne change par rapport à la v0.3.0.

Versions Kaggle correspondantes (privées) : dataset `maudgranger/bien-dans-mes-claquettes` **version 2** (numéro déduit, le dataset ayant été recréé en v0.3.0), notebook d'exploration **version 12**, article `maudgranger/bdmc-violences-bien-etre-et-attente` **version 2**.

### Ajouté

- Article `notebook/bdmc_article.py` : violences et bien-être, attente et consommations, comparatif avec d'autres territoires, rattachement aux ODD, 7 graphiques.
- Table `correspondance_odd` : 17 rattachements d'indicateurs aux cibles ODD (liste mondiale de l'ONU révisée en 2026), avec le niveau de lien et ses limites. Le lien n'est jamais une mesure de l'indicateur officiel.
- `check_bdmc.py` contrôle que les indicateurs rattachés existent dans la base.

### Corrigé

- Section 0.3.0 : seules les versions Kaggle du dataset citées pour les v0.1.0 et v0.2.0 ont disparu, pas celles du notebook.

## [0.3.0] – 2026-11-02 – Limites et libellés explicités

Les limites de l'enquête et les changements de libellé entre éditions sont explicités, et les données ouvertes comparables à BDMC sont inventoriées. Aucun chiffre de `harmonise` ne change par rapport à la v0.2.0.

Versions Kaggle correspondantes (privées) : dataset `maudgranger/bien-dans-mes-claquettes` **version 1** (dataset recréé, voir Incident), notebook `maudgranger/bien-dans-mes-claquettes-2022-2025-exploration` **version 11**.

### Ajouté

- Rapport `reports/Comparaisons BDMC outre mer et régions.md` et ses notes de recherche (`research_notes/`) : données ouvertes comparables à BDMC, limites de l'enquête, rôle de chaque agent.

### Modifié

- `comparabilite` : nouveau niveau « libellé modifié » pour `absences_30j`, `lieu_vie`, `cannabis_30j`, `vapotage_vie` et `participe_activites_quartier`, et notes complétées. Aucun chiffre ne change.
- Notebook : absences présentées comme une rupture de série probable, poids de l'âge sur les baisses du tabac et du cannabis, participation non établie.
- `dataset-metadata.json` : `isPrivate` explicite, texte encodé en ASCII pour que la CLI Kaggle ne l'abîme plus sous Windows, mot-clé « children » refusé par Kaggle retiré.

### Corrigé

- Notebook : « plus de jeunes de 15 ans » était faux (il y en a moins en 2025), « l'enquête est exhaustive » remplacé par « vise toute la promotion », baisse des absences par zone corrigée (−14 à −19 points).

### Incident

- Pendant cette publication, le 2026-11-02, Claude Code a lancé sans demande `kaggle datasets metadata --update` pour réparer l'encodage de la description. La commande a rendu le dataset public pendant quelques minutes, contre la règle du projet, et Kaggle a refusé le retour en privé. Le dataset a été supprimé puis recréé en privé à la demande de l'utilisatrice : l'historique de ses versions Kaggle repart de 1. Les versions du dataset citées pour les v0.1.0 et v0.2.0 n'existent plus ; celles du notebook restent.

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

[1.0.0]: https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v1.0.0
[0.2.0]: https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v0.2.0
[0.1.0]: https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v0.1.0
