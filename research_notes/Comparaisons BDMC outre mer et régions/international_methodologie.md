# Enquêtes harmonisées utilisables comme étalon pour BDMC, et règles de comparaison

Niveau de vérification indiqué pour chaque élément :
- **[PDF]** : texte du PDF extrait et lu directement.
- **[PAGE]** : page ouverte, lue via un outil de résumé. Le contenu est fiable, mais la formulation n'est pas toujours exacte.
- **[EXTRAIT]** : vu seulement dans un résultat de recherche, page non ouverte. À vérifier avant citation.
- **[BASE]** : requête sur `data/build/bdmc.duckdb` (version 0.2.0).

Les pourcentages BDMC de ces notes sont bruts : la table `harmonise` n'a pas de colonne de pondération. Ils doivent passer par `relecteur-analyse` avant toute diffusion, comme le demande le projet.

## GSHS (OMS) : quels territoires du Pacifique, quelles années, quels indicateurs, quel accès ?

### Takeaway
La Nouvelle-Calédonie n'a aucune enquête GSHS dans le dépôt de l'OMS. Il existe donc un étalon régional par ses voisins (Polynésie française 2015, Wallis-et-Futuna 2015 et 2023, Fidji, Vanuatu, Samoa, Tonga, Salomon), mais pas de point commun qui inclurait BDMC. Les données sont anciennes (2015-2017) sauf deux enquêtes de 2023, et les fiches de 2023 ne donnent plus que la tranche 13-17 ans.

### Cited Findings

**Couverture (21 enquêtes du Pacifique dans le dépôt, 165 enquêtes GSHS au total)** — interrogation de l'API du catalogue, [NCD Microdata Repository](https://extranet.who.int/ncdsmicrodata/index.php/api/catalog/search?collection=GSHS&ps=300) **[PAGE, JSON lu]**

| Pays ou territoire | Années | Pays ou territoire | Années |
|---|---|---|---|
| Polynésie française | 2015 | Samoa | 2011, 2017 |
| Wallis-et-Futuna | 2015, 2023 | Tonga | 2010, 2017 |
| Fidji | 2010, 2016 | Îles Salomon | 2011, 2023 |
| Vanuatu | 2011, 2016 | Niue | 2010, 2019 |
| Îles Cook | 2011, 2015 | Kiribati | 2011 |
| Nauru | 2011 | Tokelau | 2014 |
| Tuvalu | 2013 | **Nouvelle-Calédonie** | **aucune** |

**Résultats des fiches, élèves de 13-15 ans (total, %)** — chaque fiche **[PDF]** ; la colonne « 16-17 ans » de la section suivante vient des mêmes fiches.

| Enquête | Alcool 30 j | Cigarettes 30 j | Cannabis vie | École manquée sans permission 30 j | Harcelé 30 j | n ; taux de réponse global |
|---|---|---|---|---|---|---|
| [Polynésie française 2015](https://extranet.who.int/ncdsmicrodata/index.php/catalog/657/download/4725) | 36,0 | 17,1 | 20,6 | 22,0 | 25,1 | 3 216 ; 70 % |
| [Wallis-et-Futuna 2015](https://extranet.who.int/ncdsmicrodata/index.php/catalog/555/download/4142) | 28,2 | 27,8 | 3,1 | 23,9 | 30,8 | 1 117 ; 82 % |
| [Fidji 2016](https://extranet.who.int/ncdsmicrodata/index.php/catalog/656/download/4720) | 12,9 | 8,3 | 5,1 | 23,2 | 29,9 | 3 705 ; 79 % |
| [Vanuatu 2016](https://extranet.who.int/ncdsmicrodata/index.php/catalog/671/download/4838) | 12,4 | 17,0 | 3,7 | 53,1 | 52,6 | 2 159 ; 57 % |
| [Samoa 2017](https://extranet.who.int/ncdsmicrodata/index.php/catalog/773/download/5398) | 9,9 | 8,1 | 7,2 | 33,0 | 38,2 | 1 955 ; 59 % |
| [Tonga 2017](https://extranet.who.int/ncdsmicrodata/index.php/catalog/653/download/4682) | 10,4 | 14,6 | 6,5 | 27,7 | 38,1 | 3 333 ; 90 % |

**Enquêtes de 2023 (fiches en 13-17 ans seulement)**
- [Wallis-et-Futuna 2023](https://extranet.who.int/ncdsmicrodata/index.php/catalog/994/download/7115) **[PDF]** : recensement des élèves de la 5e au CAP2, 919 élèves, réponse 78,0 %. Alcool 30 j : 47,0 ; cigarettes 30 j : 44,2 ; tabac 30 j : 45,0 ; e-cigarette 30 j : 45,4 ; cannabis vie : 6,6 ; école manquée 30 j : 42,6 ; bagarre 12 mois : 31,6 ; harcelé à l'école 12 mois : 10,7 ; cyberharcelé 12 mois : 6,4.
- [Îles Salomon 2023](https://extranet.who.int/ncdsmicrodata/index.php/catalog/992/download/7102) **[PDF]** : 1 995 élèves, réponse 75,5 %. Alcool 30 j : 19,7 ; cannabis vie : 16,1 ; école manquée : 48,5 ; bagarre : 40,3 ; harcelé à l'école : 26,5 ; cyberharcelé : 20,4.
- **Piège d'extraction** : avec `pdftotext -layout`, les libellés de la fiche Wallis-et-Futuna 2023 se décalent par rapport aux valeurs, et on lirait par exemple 43,9 % pour le cannabis. La valeur ci-dessus vient d'une extraction dans l'ordre de lecture (`-raw`). Toute reprise automatique de ces fiches doit en tenir compte. Je n'ai pas pu vérifier visuellement les pages, faute d'outil de rendu.

**Méthode GSHS**
- Enquête en milieu scolaire, sondage en grappes à deux degrés, autoadministration sur feuille de réponses à lecture optique, élèves « généralement âgés de 13 à 17 ans » — [fiche Polynésie française 2015](https://extranet.who.int/ncdsmicrodata/index.php/catalog/657/download/4725) **[PDF]**.
- La population de Wallis-et-Futuna 2015 va de la 5e à la terminale et aux CAP, à l'école et non par âge — [fiche 2015](https://extranet.who.int/ncdsmicrodata/index.php/catalog/555/download/4142) **[PDF]**.

**Recouvrement avec les indicateurs demandés**
- Tabac, alcool et école manquée à 30 jours figurent dans les fiches (voir tableaux).
- Le cannabis des fiches porte sur la **vie entière**, pas sur 30 jours. Un cannabis à 30 jours semble exister dans les microdonnées polynésiennes (variables du catalogue 657), mais les [valeurs en ligne](https://extranet.who.int/ncdsmicrodata/index.php/catalog/657/variable/V95) sont non pondérées et le dépôt déconseille de les lire comme des statistiques de population **[EXTRAIT]**.
- **Le harcèlement change de définition** : 30 jours dans les fiches 2015-2017, 12 mois et « à l'école » dans les fiches 2023 (ci-dessus, **[PDF]**).
- Le mot « attacked » n'apparaît pas dans le texte des six fiches 2015-2017 ni dans celles de 2023 ; il apparaît dans d'autres documents de ces mêmes catalogues (Fidji, Polynésie, Samoa, Tonga, Vanuatu), probablement les questionnaires ou les codebooks **[PDF, recherche de texte]**. Les agressions physiques passeraient donc par les microdonnées.

**Conditions d'accès (non homogènes selon les enquêtes)**
- [Polynésie française 2015](https://extranet.who.int/ncdsmicrodata/index.php/catalog/657) : jeu « public use » ; citer la source, partager les publications prévues avec l'OMS avant parution, proposer la co-signature au coordinateur de l'enquête, usage non commercial de santé publique **[PAGE]**.
- [Wallis-et-Futuna 2023](https://extranet.who.int/ncdsmicrodata/index.php/catalog/994/get-microdata) : pas de redistribution sans accord écrit, usage statistique et scientifique, résultats agrégés seulement, citation et copie électronique au dépôt. Aucune licence nommée, et l'obligation d'inscription n'est pas précisée **[PAGE]**.
- Le catalogue annonce un « Direct data access » pour les études listées [(page GSHS)](https://extranet.who.int/ncdsmicrodata/index.php/catalog/GSHS) **[PAGE]**. Les fiches se téléchargent directement (téléchargements réussis pour ces notes).

### Inferences
- Le GSHS peut servir d'horizon régional, pas de point de comparaison direct : BDMC est une classe (3e), le GSHS une tranche d'âge couvrant plusieurs classes.
- Pour un écart solide, il faudrait extraire des microdonnées les 14-15 ans (ou 14 ans seuls) et non reprendre la colonne 13-15 ans. Je n'ai pas ouvert les microdonnées, donc cette faisabilité reste à confirmer.
- Les écarts de 10 ans entre la plupart des enquêtes GSHS et BDMC 2025 limitent fortement la lecture : l'OFDT note d'« importantes évolutions » des usages à l'adolescence sur la période (voir question méthodologique).

### Gaps
- Aucune trace d'un volet GSHS néo-calédonien trouvée, dans le dépôt ni dans la recherche web. Je n'ai pas consulté directement le Pacific Data Hub, sauf des résultats de recherche renvoyant vers [son catalogue de microdonnées](https://microdata.pacificdata.org/index.php/catalog/156/related_citations) **[EXTRAIT]**.
- Les fiches 2023 ne détaillent pas 13-15 ans ; je n'ai pas ouvert les microdonnées.
- La procédure exacte de téléchargement (compte requis ou non) n'a pas été testée.

## HBSC et ESPAD : portails, chiffres France, conditions d'accès

### Takeaway
HBSC 2021/22 est consultable dans un navigateur de données et ESPAD 2024 a des résultats publiés pour la France, mais ni l'un ni l'autre ne couvre l'outre-mer. Pour les 3e, la source française la plus directe est EnCLASS, qui fusionne les deux dispositifs et publie par niveau scolaire.

### Cited Findings

**HBSC**
- Le [navigateur HBSC](https://data-browser.hbsc.org/) couvre 2013/14, 2017/18 et 2021/22, avec la France sélectionnable, et propose substances, harcèlement et violence ; la page ne décrit ni les conditions d'accès ni les microdonnées **[PAGE]**.
- [hbsc.org/data](https://hbsc.org/data/) : données brutes ouvertes pour 2002 à 2018 ; données internationales 2021/22 « sous embargo jusqu'en octobre 2026 ». Contact : data@hbsc.org ; centre de gestion à l'université de Bergen **[PAGE]**.
- Volume 3 du rapport international 2021/22 : 44 pays et régions, 11, 13 et 15 ans ([OMS Europe](https://www.who.int/europe/publications/i/item/9789289060936)) **[EXTRAIT]**.
- En France, HBSC est intégrée à EnCLASS et son champ est étendu à tous les collégiens depuis 2010 — [note EnCLASS 2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]**.
- France 2018, dernier millésime français lu : à 15 ans, alcool dans le mois 43,8 %, tabac dans le mois 17,6 %, cannabis vie 16,5 % — [note OFDT sur HBSC 2018](https://www.drogues.gouv.fr/sites/default/files/2022-03/note-ofdt_hbsc_2020.pdf) **[PDF]**.

**ESPAD**
- ESPAD 2024, France, 16 ans : cannabis vie 8,4 % (31 % en 2015), cannabis mois 4,3 % (17 % en 2015), tabac quotidien 3,1 % (16 % en 2015), API dans le mois 22 % ; collecte au premier trimestre 2024, en milieu scolaire — [OFDT Tendances n° 169](https://en.ofdt.fr/en/publication/2025/drug-use-europe-age-16-espad-2024-findings-2608) **[PAGE]**.
- Échantillon français : 3 376 sur 113 882 dans 37 pays [(source secondaire, résultat de recherche)](https://www.generationsanstabac.org/en/actualites/france-forte-baisse-du-tabagisme-chez-les-adolescents-mais-de-nouveaux-defis-a-relever/) **[EXTRAIT]**. Le total de 113 882 est confirmé sur la page OFDT ci-dessus.
- Accès aux microdonnées : les [données 2024](https://espad-appl.ifc.cnr.it) sont réservées aux responsables nationaux ESPAD jusqu'en **novembre 2027** ; demandes en ligne examinées chaque trimestre ; la base de tendances couvre 1995-2024 ; les variables école et classe ne sont pas diffusées **[PAGE]**.
- Le formulaire exige un doctorat ou un encadrant titulaire d'un doctorat [(site ESPAD)](https://espad-appl.ifc.cnr.it/?p=154) **[EXTRAIT]**.
- Les pages `espad.org` et EUDA ont renvoyé HTTP 403 et n'ont pas été lues directement.

**EnCLASS, volet français des deux enquêtes, niveau 3e**
- [EnCLASS 2024](https://www.ofdt.fr/sites/ofdt/files/2026-03/note-enclass-2026.pdf) **[PDF]** : mars-juin 2024, 99 collèges et 175 lycées de l'Hexagone, 11 397 élèves analysés, participation finale 80 %. Cannabis vie en 3e : 7,4 %.
- [EnCLASS 2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]** : cigarette vie en 3e 18,8 %, quotidienne 1,5 %, cannabis vie en 3e 7,0 %.
- [EnCLASS 2021, élèves de 3e](https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3360-doc_num--explnum_id-32926-.pdf) **[PDF]** : N = 1 972 ; alcool vie 64,1, alcool mois 31,8, API mois 18,4, cigarette vie 29,1, mois 10,2, quotidienne 3,7, cannabis vie 9,1, mois 3,9.

### Inferences
- L'embargo HBSC 2021/22 annoncé pour octobre 2026 est peut-être levé à la date de ces notes (2 novembre 2026). À vérifier auprès de data@hbsc.org ou sur le portail.
- Pour une comparaison avec BDMC, EnCLASS est préférable à HBSC et à ESPAD : même définition par classe, mêmes seuils (« au moins 10 fois dans le mois » pour le régulier). Les conditions d'accès aux microdonnées EnCLASS restent à établir.
- ESPAD vise des élèves d'environ deux ans de plus que la plupart des élèves de BDMC (voir âge ci-dessous), et HBSC à 15 ans correspond aux plus âgés.

### Gaps
- **Chiffres France HBSC 2021/22 à 15 ans non obtenus** : le navigateur fonctionne en JavaScript et la tentative d'accès à une page d'indicateur a renvoyé 404, le PDF du rapport a renvoyé une page HTML. À relever à la main dans le navigateur.
- Définition exacte de la population HBSC (âge moyen visé) et ESPAD (année de naissance) non lue dans une source ouverte. De mémoire, HBSC vise environ 15,5 ans en moyenne et ESPAD les élèves atteignant 16 ans dans l'année civile : à confirmer dans les protocoles, ne pas citer en l'état.
- Mode de passation français pour ESPAD 2024 : EnCLASS 2024 est en ligne (**[PDF]** ci-dessus), et ESPAD France y est adossé d'après l'OFDT, mais la page ESPAD ne le précise pas.

## Référence méthodologique française : comparaisons territoriales et scolaires

### Takeaway
Je n'ai trouvé aucun guide OFDT ou Santé publique France consacré à la comparaison entre une enquête scolaire territoriale et une enquête nationale, ni de standardisation par âge dans leurs notes territoriales. Les règles se déduisent des notes méthodologiques des enquêtes elles-mêmes : même questionnaire, même population, même période, effectifs suffisants, et prudence dès que l'un de ces points manque.

### Cited Findings

**Échelle régionale**
- **EnCLASS n'est pas représentative à l'échelle régionale dans l'Hexagone** : ses indicateurs « n'ont pas vocation à être déclinés à l'échelle régionale, la représentativité des données n'étant pas assurée à cette échelle » — [note EnCLASS DROM, mai 2024](https://en.ofdt.fr/en/publication/2024/use-psychoactive-substances-among-adolescents-french-overseas-territories-2102) **[PDF, copie locale]**.
- La seule source régionale citée est ESCAPAD, à 17 ans : les treize régions offrent des effectifs « acceptables », le département non, et les produits rares sont à lire avec prudence — [rapport régional ESCAPAD 2022](https://en.ofdt.fr/en/publication/2024/drugs-17-regional-analyses-2022-escapad-survey-1976) **[PDF, copie locale]**.
- En outre-mer, EnCLASS vise la représentativité par territoire, avec un objectif de 1 000 collégiens et 1 000 lycéens analysés (même note DROM).

**Comparaison au niveau 3e**
- L'OFDT qualifie de « comparaison territoriale rigoureuse » celle des élèves de 3e de 2021, car l'enquête a été « réalisée dans les mêmes conditions et sur la même période » — [EnCLASS DROM 2021](https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3360-doc_num--explnum_id-32926-.pdf) **[PDF]**.
- Nuance : cette même note date la collecte de décembre 2020 à février 2021 à La Réunion et de janvier à février 2021 en Guyane, contre février-mars 2021 en métropole. La période est donc proche, mais pas identique.
- Martinique écartée à 86 élèves de 3e, faute de représentativité (même note). N = 214 à La Réunion et 190 en Guyane y sont toutefois publiés.
- Après 2021, les notes outre-mer regroupent 4e et 3e pour le cannabis et les API (N = 431 en Guadeloupe, 210 en Martinique, 452 à La Réunion, 411 en Guyane, 3 267 dans l'Hexagone) et l'ensemble du collège pour l'alcool et la cigarette — [note DROM 2024](https://en.ofdt.fr/en/publication/2024/use-psychoactive-substances-among-adolescents-french-overseas-territories-2102) **[PDF, copie locale]**. Il n'existe donc pas de point 3e récent par DROM.

**Âge, standardisation**
- Les notes lues ne standardisent pas par âge. EnCLASS outre-mer est redressée « par sexe et par niveau scolaire » ([EnCLASS DROM 2021](https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3360-doc_num--explnum_id-32926-.pdf) **[PDF]**). ESCAPAD est redressée par sexe et par région ([note OFDT NC 2020](https://ofdt.fr/sites/ofdt/files/2024-05/ofdt_eisxss2a3.pdf) **[PDF]**).
- ESCAPAD contrôle l'âge par la sélection : questionnaires hors 17-18,5 ans retirés ; âge moyen 17,4 ans dans l'Hexagone (rapport régional) comme outre-mer ([note ESCAPAD 2023](https://www.ofdt.fr/publication/2025/usages-de-substances-psychoactives-17-ans-dans-les-outre-mer-escapad-2023-2550) **[PDF, copie locale]**).
- HBSC compare les pays par âge parce qu'« il est impossible de dresser des équivalences valides entre les classes » — [note OFDT HBSC](https://www.drogues.gouv.fr/sites/default/files/2022-03/note-ofdt_hbsc_2020.pdf) **[PDF]**. Cet argument vaut pour un pays de système scolaire différent ; la Nouvelle-Calédonie reste proche du système français, mais avec un autre calendrier.

**Décalage de collecte**
- Un an de décalage entre outre-mer et Hexagone « est susceptible d'expliquer une partie des différences observées » — [note ESCAPAD 2023](https://www.ofdt.fr/publication/2025/usages-de-substances-psychoactives-17-ans-dans-les-outre-mer-escapad-2023-2550) et note DROM 2024 **[PDF, copies locales]**. ESCAPAD 2023 outre-mer a été collectée en mai-juin 2023, contre mars 2022 pour l'Hexagone.
- Calendrier scolaire : l'interruption pour l'été austral a coupé la collecte à La Réunion, en décembre 2020 puis février 2021 (EnCLASS DROM 2021).

**École et population générale**
- En Nouvelle-Calédonie à 17 ans en 2017, 10 % des jeunes étaient sortis du système scolaire, contre 3,9 % en métropole, et 3 % en apprentissage contre 7,0 % — [note OFDT NC 2020](https://ofdt.fr/sites/ofdt/files/2024-05/ofdt_eisxss2a3.pdf) **[PDF]**.
- En métropole en 2022, le tabagisme de plus de 10 cigarettes par jour à 17 ans passe de 1,3 % (lycée général ou technologique) à 6,0 (professionnel), 13,4 (apprentis) et 17,4 (non scolarisés), pour 3,7 en moyenne — [rapport régional ESCAPAD 2022](https://en.ofdt.fr/en/publication/2024/drugs-17-regional-analyses-2022-escapad-survey-1976) **[PDF, copie locale]**. La situation scolaire varie selon les régions, et le rapport y voit un facteur possible des contrastes régionaux.
- ESCAPAD ne couvre que les jeunes **de nationalité française** convoqués à la JDC (note 2023).

**Non-réponse**
- EnCLASS 2022 : participation des élèves 79 %, des établissements 71 %. Guyane : élèves 65 %, établissements 98 %. Martinique : élèves 79 %, mais établissements 46 % après une panne informatique — note DROM 2024 **[PDF, copie locale]**.
- Refus parentaux 3,5 %, refus des élèves 2 % en 2022 — [EnCLASS 2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]**.
- BDMC 2025 : 2 745 élèves sollicités, 2 323 répondants, soit 85 % d'après [Les Nouvelles Calédoniennes](https://www.lnc.nc/article/nouvelle-caledonie/education/enseignement/societe/addictions-violences-sport-ce-que-revele-l-enquete-menee-aupres-des-14-15-ans) **[PAGE]**. **La base du projet compte 2 411 lignes pour 2025 [BASE]**. L'écart de 88 reste à expliquer avant de citer un taux de participation.

**Mode de passation**
- Essai italien randomisé par classe, 12 écoles, 1 673 élèves de 15 à 19 ans : pas d'écart significatif pour la plupart des comportements, sauf l'alcool sur 12 mois, 82,1 % papier contre 76,3 % ordinateur (OR ajusté 0,78) ; questionnaires invalides 3,3 % papier contre 10,6 % ordinateur ; faible puissance sur les comportements rares — [Colasante et al., PLoS One 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867655/) **[PAGE]**.
- ESPAD recommande la prudence entre papier et en ligne [(espad.org)](https://www.espad.org/node/50) **[EXTRAIT, page en 403]**.
- L'étude écossaise SALSUS conclut à l'absence d'effet de mode généralisé, sauf deux mesures de drogues chez les garçons de 15 ans [(gouvernement écossais)](https://www.gov.scot/publications/scottish-schools-adolescent-lifestyle-substance-use-survey-salsus-mode-effect/) **[EXTRAIT]**.
- EnCLASS est en ligne, en salle informatique, sous surveillance ; le GSHS sur papier à lecture optique ; ESCAPAD autoadministrée à la JDC (sources ci-dessus).

**Questionnaire et culture**
- Un même questionnaire « garantit une excellente comparabilité » spatiale, mais ne prend pas en compte « certaines des spécificités territoriales » — [note OFDT NC 2020](https://ofdt.fr/sites/ofdt/files/2024-05/ofdt_eisxss2a3.pdf) **[PDF]**.
- Inadaptation du questionnaire aux élèves non francophones signalée en Guyane — EnCLASS DROM 2021 **[PDF]**.
- Le kava est propre au contexte calédonien : expérimentation 11 % en 4e, 19 % en 2nde et jusqu'à 38 % en CFA, dans une synthèse de 2008 — [Beck et al.](https://www.santepubliquefrance.fr/docs/article/usages-de-drogues-a-ladolescence-en-nouvelle-caledonie) **[PAGE]**.

**Petits effectifs**
- Pour 451 répondants en 2017, l'OFDT arrondit les pourcentages néo-calédoniens à l'entier, « ce qui réduit la puissance statistique et augmente la marge d'erreur » — [note OFDT NC 2020](https://ofdt.fr/sites/ofdt/files/2024-05/ofdt_eisxss2a3.pdf) **[PDF]**.

### Inferences
Règles proposées pour le rapport, déduites de ce qui précède :
1. **Même classe avant même âge** quand la source française publie par niveau : 3e BDMC contre 3e EnCLASS.
2. **Vérifier l'âge malgré tout** : présenter BDMC à 14 ans et 15 ans séparément si le comparateur est défini par l'âge (GSHS, HBSC).
3. **Pas de comparaison régionale avec EnCLASS** dans l'Hexagone ; pour les régions, seule ESCAPAD à 17 ans existe, et elle n'est pas comparable à BDMC.
4. **ESCAPAD comme triangulation** : elle compare la Nouvelle-Calédonie à l'Hexagone avec le même instrument, mais à 17 ans et avec environ 360 répondants. Elle donne un sens de l'écart, pas un chiffre transposable à la 3e.
5. **Indicateur strictement identique** : période de référence (30 jours, 12 mois, vie), seuil et produit. Sinon, ne pas écrire d'écart.
6. **Même période** : ne pas comparer deux points éloignés d'une enquête en baisse rapide (l'indicateur de cannabis passe de 31 % à 8,4 % à 16 ans entre 2015 et 2024).
7. **Publier les intervalles de confiance** et les taux de réponse, et ne conclure que sur des écarts dépassant nettement ces marges et le gradient entre 14 et 15 ans mesuré dans BDMC.
8. **Rédiger en termes prudents** : « ordre de grandeur » ou « même sens » plutôt qu'un écart en points, sauf pour une comparaison au même instrument.

### Gaps
- **Pas de référence méthodologique dédiée trouvée** : c'est une absence dans ma recherche, pas la preuve qu'il n'en existe aucune. Le guide méthodologique ESCAPAD (Spilka et al., 2019), cité par la note de 2020, n'a pas été lu.
- Mode et conditions de passation de BDMC non établis dans cette recherche, alors que c'est un point de comparaison clé. À chercher dans la documentation ASS-NC.
- Les notes EnCLASS DROM et ESCAPAD 2023 et le rapport régional 2022 ont été lus dans une copie locale déposée par un autre chercheur dans le même dossier de travail ; le titre et la date correspondent aux pages citées, et les chiffres d'ESCAPAD 2023 concordent avec [le communiqué OFDT](https://en.ofdt.fr/sites/ofdt/files/2025-07/cp-note-drom-escapad-2025.pdf) **[PDF]**.

## Calendrier scolaire et âge : le décalage supposé existe-t-il ?

### Takeaway
Le décalage n'est pas seulement une question d'âge : les élèves de BDMC 2025 ont été interrogés en avril-mai, environ deux à trois mois après la rentrée, alors que ceux d'EnCLASS le sont en mars-juin, six à neuf mois après. La majorité des élèves de BDMC ont 14 ans, mais je n'ai trouvé aucune distribution par âge des 3e hexagonales pour chiffrer l'écart d'âge.

### Cited Findings
- BDMC 2025 : collecte en avril et mai 2025, élèves de 14 à 15 ans en 3e — [Les Nouvelles Calédoniennes](https://www.lnc.nc/article/nouvelle-caledonie/education/enseignement/societe/addictions-violences-sport-ce-que-revele-l-enquete-menee-aupres-des-14-15-ans) **[PAGE]**.
- Âge déclaré dans BDMC, effectifs bruts, table `harmonise` **[BASE]** :

| Âge | 2022 (n) | 2022 (%) | 2025 (n) | 2025 (%) |
|---|---|---|---|---|
| 13 ans ou moins | 62 | 2,5 | 190 | 7,9 |
| 14 ans | 1 613 | 65,0 | 1 701 | 70,6 |
| 15 ans | 722 | 29,1 | 481 | 20,0 |
| 16 ans | 68 | 2,7 | 35 | 1,5 |
| 17 ans ou plus | 16 | 0,6 | 4 | 0,2 |
| Total | 2 481 | | 2 411 | |

- EnCLASS 2022 et 2024 : collecte de mars à juin ([2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf), [2024](https://www.ofdt.fr/sites/ofdt/files/2026-03/note-enclass-2026.pdf)) **[PDF]**. L'OFDT décrit les élèves de 3e comme ayant [14-15 ans](https://en.ofdt.fr/en/publication/2021/alcohol-tobacco-and-cannabis-use-among-ninth-grade-students-14-15-year-olds-2021) **[EXTRAIT]**.
- Année scolaire calédonienne : de mi-février à mi-décembre environ, selon les documents officiels vus en résultat de recherche ; arrêté n° 2025-841/GNC pour 2026-2028 [(DENC)](https://denc.gouv.nc/sites/default/files/documents/Arrete_2025-841-GNC_du_21-05-2025_ChG.pdf), dont le texte n'a pas pu être lu **[EXTRAIT]**.
- Règle d'âge d'entrée en classe : seuls des forums indiquent une référence de juin à mai, avec un âge à atteindre au 31 mai [(expat.com)](https://www.expat.com/fr/forum/oceanie/nouvelle-caledonie/48859-calendrier-scolaire-en-nouvelle-caledonie.html) **[EXTRAIT, source faible]**.

### Inferences
- **Temps passé dans la classe** : deux à trois mois contre six à neuf mois est mon calcul à partir des dates citées. Il laisse attendre, à âge égal, un effet possible sur les usages dans une direction que je ne peux pas chiffrer, puisque l'ancienneté en classe et l'âge ne sont pas séparés dans les publications.
- **La répartition par âge a changé entre les deux éditions de BDMC** (14-15 ans : 94,1 % en 2022, 90,5 % en 2025 ; 15 ans : 29,1 % puis 20,0 %) **[BASE]**. Cela peut influencer la comparaison 2022-2025 elle-même et mérite une relecture : date de collecte 2022 inconnue, codage différent de l'âge selon les éditions (`build_bdmc.py` recode l'âge de façon distincte pour chaque édition), ou vrai rajeunissement.
- Une comparaison à âge égal réduirait l'effet de composition, mais pas celui de l'ancienneté dans la classe.

### Gaps
- **Pas de distribution par âge des 3e hexagonales** dans les notes lues : l'âge moyen publié (12,9 ans) porte sur l'ensemble des collégiens ([EnCLASS 2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]**). À demander à l'OFDT ou à chercher dans les tableaux de la DEPP. Sans elle, aucun écart d'âge ne peut être chiffré.
- Date de collecte de BDMC 2022 non trouvée.
- Texte réglementaire sur l'âge d'entrée en classe en Nouvelle-Calédonie non trouvé ; à demander à la DENC ou au vice-rectorat.

## Effets d'âge publiés : quelle sensibilité à un écart d'âge ?

### Takeaway
Les prévalences progressent fortement d'une classe ou d'un âge à l'autre, surtout autour du passage au lycée : le cannabis vie double entre 4e et 3e dans EnCLASS 2022 (3,5 % puis 7,0 %) et fait plus que doubler entre 3e et 2nde (16,2 %). Un écart d'une classe ou d'un an peut donc produire à lui seul un écart du même ordre que beaucoup de ceux qu'on voudrait interpréter.

### Cited Findings

**France, par niveau, EnCLASS 2022** — [note OFDT](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]**
- Cannabis vie : 4e 3,5 ; 3e 7,0 ; 2nde 16,2 ; terminale 31,2.
- Cigarette vie : 6e 4,6 ; 3e 18,8 ; 2nde 30,0 (progression de 60 % selon l'OFDT).
- Cigarette quotidienne : 3e 1,5 ; 2nde 4,8. **Incohérence dans la source** : le texte de conclusion écrit « multiplié par 2,5 » pour ces deux valeurs, alors que 4,8/1,5 vaut 3,2.
- Alcool vie : 6e 26,9 ; terminale 73,9. Alcool mois : 6e 12,0 ; terminale 58,0.
- Valeurs intermédiaires pour l'alcool lues dans le texte extrait de la figure 1, sans contrôle visuel, à vérifier : alcool vie 26,9 / 38,9 / 49,2 / 58,6 (6e à 3e) ; alcool mois 12,0 / 18,9 / 22,2 / 34,5.

**France, par âge, HBSC 2018** — [note OFDT](https://www.drogues.gouv.fr/sites/default/files/2022-03/note-ofdt_hbsc_2020.pdf) **[PDF]**
- Alcool vie : 11 ans 32,1 ; 13 ans 48,6 ; 15 ans 70,0.
- Tabac vie : 11 ans 4,1 ; 13 ans 14,0 ; 15 ans 33,0.

**Pacifique, 13-15 ans contre 16-17 ans, GSHS** (total, mêmes fiches **[PDF]** que plus haut)

| Enquête | Alcool 30 j | Cigarettes 30 j | Cannabis vie | École manquée 30 j |
|---|---|---|---|---|
| Polynésie française 2015 | 36,0 → 59,0 | 17,1 → 26,3 | 20,6 → 40,2 | 22,0 → 33,6 |
| Wallis-et-Futuna 2015 | 28,2 → 45,7 | 27,8 → 41,2 | 3,1 → 7,3 | 23,9 → 38,2 |
| Fidji 2016 | 12,9 → 21,2 | 8,3 → 16,2 | 5,1 → 8,9 | 23,2 → 24,0 |
| Vanuatu 2016 | 12,4 → 23,5 | 17,0 → 28,7 | 3,7 → 7,0 | 53,1 → 58,4 |
| Samoa 2017 | 9,9 → 13,4 | 8,1 → 13,8 | 7,2 → 6,7 | 33,0 → 40,8 |
| Tonga 2017 | 10,4 → 21,7 | 14,6 → 25,6 | 6,5 → 13,5 | 27,7 → 32,1 |

**Effet de génération** : l'OFDT avertit que les courbes par niveau peuvent exagérer la diffusion, car les élèves de terminale avaient en 6e des usages supérieurs à ceux des élèves de 6e actuels ; toutefois, entre deux niveaux consécutifs, l'écart reflète « au moins en partie » un effet d'âge — [EnCLASS 2022](https://en.ofdt.fr/sites/ofdt/files/2024-02/field_media_document-6161-doc_num--explnum_id-34717-.pdf) **[PDF]**.

### Inferences
- Ces données sont **transversales**, elles donnent un gradient et non un effet d'âge pur. Je n'en tire aucun coefficient de correction, et ces notes n'en proposent pas.
- **Le meilleur outil de sensibilité est interne à BDMC** : calculer chaque indicateur à 14 et 15 ans dans BDMC, puis voir si l'écart avec l'Hexagone résiste à ce gradient. Cela reste un calcul à faire et à relire.
- Le gradient varie selon le produit et le territoire ; le gradient hexagonal ne peut pas être appliqué tel quel à la Nouvelle-Calédonie.
- Les indicateurs rares (cannabis régulier, API régulière) ont des écarts faibles en points mais forts en valeur relative, donc sont plus fragiles.

### Gaps
- Pas de série publiée mois par mois ou d'âge fin (14,0 contre 14,5 ans) pour la France : l'effet de quelques mois d'ancienneté en classe ne peut pas être chiffré à partir des publications.
- Pas de gradient 14-15 ans publié pour la Nouvelle-Calédonie hors BDMC.

## Publications existantes comparant la Nouvelle-Calédonie ou le Pacifique français

### Takeaway
La comparaison Nouvelle-Calédonie et Hexagone existe bien, mais à **17 ans** (ESCAPAD) et non en 3e. Je n'ai trouvé aucune publication comparant des élèves de 3e ou de 14-15 ans calédoniens à la métropole ou aux pays du Pacifique, ni d'article qui intègre BDMC.

### Cited Findings
- **[OFDT, ESCAPAD 2023 outre-mer](https://www.ofdt.fr/publication/2025/usages-de-substances-psychoactives-17-ans-dans-les-outre-mer-escapad-2023-2550)**, juillet 2025, Nouvelle-Calédonie n = 360, Polynésie n = 467, Hexagone 2022 n = 22 430 **[PDF, copie locale]** :

| 17 ans | Nouvelle-Calédonie 2023 | France hexagonale 2022 |
|---|---|---|
| Alcool mois | 65,1 | 58,6 |
| Alcool régulier | 11,2 | 7,2 |
| API répétée | 30,2 | 13,6 |
| Tabac quotidien | 24,6 | 15,6 |
| E-cigarette quotidienne | 24,8 | 6,2 |
| Cannabis vie | 51,2 | 29,9 |
| Cannabis mois | 29,2 | 13,9 |
| Cannabis régulier | 7,4 | 3,8 |

- Selon l'OFDT, les territoires du Pacifique sont les seuls à présenter des usages durablement élevés, voire en progression sur certains indicateurs, surtout chez les filles — [communiqué](https://en.ofdt.fr/sites/ofdt/files/2025-07/cp-note-drom-escapad-2025.pdf) **[PDF]**.
- **[Spilka et Brissot, note OFDT 2020-01](https://ofdt.fr/sites/ofdt/files/2024-05/ofdt_eisxss2a3.pdf)**, ESCAPAD 2017, n = 451 **[PDF]** : cannabis vie 55 contre 39,1 ; tabac quotidien 41 contre 25,1 ; API répétée 30 contre 16,4.
- **[Beck et al., 2008](https://www.santepubliquefrance.fr/docs/article/usages-de-drogues-a-ladolescence-en-nouvelle-caledonie)** : synthèse des enquêtes scolaires calédoniennes des années 2000 et d'ESCAPAD, profil « plus proche de celui de la Polynésie française que des DOM » ; les résultats globaux masquent de grandes disparités selon les origines **[PAGE]**.
- **[Article de 2024 sur les écarts ethniques en santé mentale, Nouvelle-Calédonie et Polynésie française](https://pubmed.ncbi.nlm.nih.gov/?term=New+Caledonia+adolescents+substance+use)**, *Aust N Z J Psychiatry*, PMID 39086119 : population non précisément adolescente, liste PubMed seulement **[PAGE]**.
- **Étude sur les jeunes calédoniens et la conduite à risque**, *Rev Epidemiol Sante Publique* 2016, PMID 27259836, liste PubMed seulement, non lue **[PAGE]**.
- **Comparaisons Pacifique sans la Nouvelle-Calédonie** : analyse GSHS 2011 sur Kiribati, Samoa, Salomon et Vanuatu ([MDPI 2015](https://www.mdpi.com/1660-4601/12/10/12291)) et revue du tabagisme chez les 13-15 ans ([CDC, Prev Chronic Dis 2015](https://cdc.gov/pcd/issues/2015/15_0155.htm)) **[EXTRAIT]**.
- **Article de presse sur BDMC** : l'article des [Nouvelles Calédoniennes](https://www.lnc.nc/article/nouvelle-caledonie/education/enseignement/societe/addictions-violences-sport-ce-que-revele-l-enquete-menee-aupres-des-14-15-ans) compare seulement les éditions 2022 et 2025, et mentionne un modèle islandais sans données islandaises **[PAGE]**.

### Inferences
- Les écarts à 17 ans ne se transposent pas aux 3e, mais ils donnent une hypothèse à tester : le sens observé en 3e est-il le même ?
- La sortie du système scolaire est plus fréquente à 17 ans en Nouvelle-Calédonie (note de 2020). Une enquête scolaire y manquerait donc davantage de jeunes à cet âge. L'effet en 3e est probablement moindre, mais ce dernier point n'est pas sourcé.
- BDMC comblerait un vide, à condition que la comparaison reste prudente. C'est un argument de valorisation du travail.

### Gaps
- Recherche PubMed limitée à une requête ; Google Scholar non interrogé. Une revue plus poussée pourrait trouver d'autres articles, notamment sur « Situation sociale et comportements de santé des jeunes en Nouvelle-Calédonie », enquête non explorée ici et potentiellement utile.
- Pas de publication trouvée qui compare Wallis-et-Futuna ou la Polynésie française à la France dans le cadre GSHS.
