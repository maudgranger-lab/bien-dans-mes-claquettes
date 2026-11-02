# Violences, délinquance, écrans, rythmes, supervision, absentéisme et loisirs : données France et régions pour les 3e / 14-15 ans (hors substances)

Notes établies le 2026-11-02.

**Niveau de preuve, à lire avant tout usage :**
- **[LU]** : j'ai lu le texte du document (PDF converti en texte avec `pdftotext`).
- **[LU-résumé]** : page ouverte, mais lue à travers le résumé de l'outil de récupération. À recontrôler avant citation.
- **[EXTRAIT]** : seulement un extrait de moteur de recherche, document non ouvert. À ne pas citer sans contrôle.
- **[CALCUL]** : calcul de ma part sur des microdonnées publiques. Ce n'est pas un chiffre publié.

**Limite d'accès majeure :** les pages HTML de education.gouv.fr et de interieur.gouv.fr (Interstats), ainsi que `education.gouv.fr/media/...`, ont renvoyé HTTP 403 à l'outil de récupération. Je n'ai pas contourné ce blocage. La **Note d'Information 23.08**, source principale sur les violences au collège, **n'a donc pas été lue**. Il en va de même pour les notes absentéisme 26.11 et 25.33, la note Sivis 26.03 et l'étude SSMSI sur les mineurs. La note 23.07 et la note 24.04 ont été lues sur des miroirs (Céreq, Café pédagogique).

**Aucun de ces chiffres n'a été relu par l'agent `relecteur-analyse`**, que le projet demande avant de proposer un chiffre.

## DEPP : enquête « climat scolaire et victimation » auprès des collégiens

### Takeaway
C'est la source française la plus proche de BDMC sur la victimation, et elle couvre la France métropolitaine et les DROM. Mais son rappel est l'année scolaire, son lieu est « au collège ou sur le chemin », elle ne mesure pas la perpétration, et je n'ai trouvé ni ventilation académique ni tableau complet pour la 3e. La dernière édition publiée pour le collège est celle du printemps 2022 ; celle de 2026 n'a pas de résultats repérés.

### Cited Findings
**Dispositif**
- Depuis 2011, enquêtes à intervalles réguliers ; quatrième édition collège au printemps 2022. Elle porte sur les actes subis « dans le cadre scolaire depuis le début de l'année scolaire », signalés ou non [LU] — [NI 23.07, miroir Céreq](https://pmb.cereq.fr/doc_num.php?explnum_id=9659).
- Champ : « France métropolitaine + DROM, élèves des collèges publics et privés sous contrat » [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659). La lettre Miprof-DEPP décrit des échantillons représentatifs à l'échelle nationale et mentionne « représentative hors Mayotte » pour une édition. Le passage semble viser l'édition CM1-CM2 de 2021 [LU] — [Lettre 26 Miprof](https://arretonslesviolences.gouv.fr/sites/default/files/2026-01/Lettre%2026%20de%20l'Observatoire%20national%20des%20violences%20faites%20aux%20femmes_milieu%20scolaire_V20260127.pdf).
- Calendrier de la DEPP : écoliers 2025, collège 2026, lycée 2027 [EXTRAIT] — [DEPP, page des enquêtes](https://www.education.gouv.fr/depp/les-enquetes-nationales-de-climat-scolaire-et-de-victimation-323459). La dernière note repérée concerne les écoliers (n° 26.46, 2024-2025) [EXTRAIT] — [DEPP](https://www.education.gouv.fr/depp/l-ecole-les-plus-jeunes-eleves-sont-plus-souvent-victimes-de-violence-resultats-de-l-enquete-506307).

**Violences subies au moins une fois dans l'année scolaire 2021-2022, tous niveaux du collège** (2017 → 2022 ; filles / garçons quand l'alignement du tableau est certain) [LU] — [NI 23.07, figure 3](https://pmb.cereq.fr/doc_num.php?explnum_id=9659)

| Indicateur DEPP | 2017 | 2022 | filles | garçons | indicateur BDMC le plus proche |
|---|---|---|---|---|---|
| Insulte | 50,5 | 42,7 | 42,7 | 42,7 | victimisation verbale |
| Surnom désagréable | 45,8 | 44,4 | 43,6 | 45,1 | victimisation verbale |
| Bousculade | 34,4 | 27,5 | 26,2 | 28,8 | victimisation physique (partiel) |
| Coup | 18,6 | 15,3 | 11,8 | 18,7 | victimisation physique |
| Bagarre collective | 16,0 | 14,8 | 9,7 | 19,8 | violence en groupe (mais subie, non commise) |
| Blessure par arme ou objet dangereux | 3,2 | 4,3 | 3,3 | 5,2 | victimisation physique |
| Racket | 7,0 | 4,4 | 4,0 | 4,7 | agression pour voler (subie, non commise) |
| Voyeurisme | 7,5 | 8,5 | 10,2 | 6,9 | victimisation sexuelle (partiel) |
| Caresse forcée | 6,0 | 6,3 | 6,6 | 6,0 | victimisation sexuelle |
| Baiser forcé | 4,7 | 3,2 | 3,2 | 3,2 | victimisation sexuelle |
| Vol de fournitures scolaires | 48,4 | 54,2 | 56,0 | 52,5 | vol subi, sans équivalent BDMC cité |
| Injure, moquerie, insulte, etc. par téléphone, internet | — | 21,1 | 24,0 | 18,3 | victimisation verbale en ligne |

- La sortie `pdftotext` désaligne plusieurs lignes de cette figure. Je n'ai retenu que les lignes dont les colonnes sont certaines ; à recontrôler sur le PDF. Les taux de 6 % (caresses), 3 % (baisers) et 4 % (arme) sont confirmés par le texte de la note.
- Cyberviolence : 28,4 % au moins une fois en 2021-2022 ; collégiennes 30,6 %, collégiens 26,2 % ; 66 % des collégiens subissent des atteintes verbales en ligne ou hors ligne [LU-résumé] — [Insee, 2025](https://www.insee.fr/fr/statistiques/8616861?sommaire=8616883).
- Insultes : 57 % en 2013, 50 % en 2017, 43 % en 2022 [LU-résumé] — [Insee](https://www.insee.fr/fr/statistiques/8616861?sommaire=8616883).
- Au moins une violence sexuelle mesurée : 13 % des collégiens ; 15 % des filles, 12 % des garçons [LU] — [Lettre 26 Miprof](https://arretonslesviolences.gouv.fr/sites/default/files/2026-01/Lettre%2026%20de%20l'Observatoire%20national%20des%20violences%20faites%20aux%20femmes_milieu%20scolaire_V20260127.pdf).
- 6,7 % déclarent cinq violences ou plus de façon répétée ; situation plus fréquente en 6e [EXTRAIT] — [NI 23.08](https://www.education.gouv.fr/depp/67-des-collegiens-declarent-cinq-violences-ou-plus-de-facon-repetee-452241). Un extrait donne aussi « insultes ou surnoms 59 % », sans doute un regroupement, non contrôlé.

**Chiffres repérés pour la 3e (rares et dispersés)**
- Très bon climat scolaire : 71 % en 3e, 77 % en 6e [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659).
- Sécurité aux alentours du collège : 79 % en 3e, 70 % en 6e [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659).
- Insultes liées à l'identité de genre ou à l'orientation sexuelle : 4 % en 3e, 2 % en 6e ; visionnage forcé d'images sexuelles : 4 % en 3e, 2 % en 6e [LU] — [Lettre 26 Miprof](https://arretonslesviolences.gouv.fr/sites/default/files/2026-01/Lettre%2026%20de%20l'Observatoire%20national%20des%20violences%20faites%20aux%20femmes_milieu%20scolaire_V20260127.pdf). Le 4 % de 3e égale le taux d'ensemble dans le texte, ce qui suggère des arrondis.
- Ventilations par niveau renvoyées à des figures en ligne (« figure 1bis », « figure 2bis », « figure 1.1 », « figure 6.1 ») [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659) ; [Miprof](https://arretonslesviolences.gouv.fr/sites/default/files/2026-01/Lettre%2026%20de%20l'Observatoire%20national%20des%20violences%20faites%20aux%20femmes_milieu%20scolaire_V20260127.pdf).

**Absences déclarées (dans la même enquête)**
- Environ « un cinquième » des collégiens disent s'être absentés au moins une fois sans autorisation ; « un tiers » en REP+ [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659).
- 16 % ne sont pas venus au collège par peur au moins une fois dans l'année [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659) ; 21 % des filles, 10 % des garçons [LU] — [Miprof](https://arretonslesviolences.gouv.fr/sites/default/files/2026-01/Lettre%2026%20de%20l'Observatoire%20national%20des%20violences%20faites%20aux%20femmes_milieu%20scolaire_V20260127.pdf).

**Ventilations territoriales et données**
- Les tableaux de la NI 23.07 ventilent par sexe, REP+, rural hors REP+ et urbain hors REP+ : pas d'académie ni de région [LU] — [NI 23.07](https://pmb.cereq.fr/doc_num.php?explnum_id=9659).
- La DEPP diffuse des microdonnées anonymisées via Quetelet-Progedo et traite des demandes de recherche [EXTRAIT] — [politique de diffusion DEPP](https://education.gouv.fr/depp/la-politique-de-diffusion-de-l-information-de-la-depp-41603) ; [modèle de demande](https://pj.depp.education.fr/fichier/Modèle-demande-accès-données-DEPP.pdf).

**Écart de formulation avec BDMC**

| Point | DEPP collège 2022 | BDMC | conséquence |
|---|---|---|---|
| Rappel | depuis le début de l'année scolaire, au printemps | 12 mois | DEPP plus court, écart non corrigeable |
| Lieu | au collège ou sur le chemin | non limité à l'école (à confirmer sur les libellés BDMC) | DEPP mesure un sous-ensemble |
| Population | 6e à 3e, publics et privés sous contrat | 3e | comparer uniquement à la ventilation 3e |
| Items | atteintes détaillées (insulte, coup, etc.) | catégories agrégées | regroupements DEPP à construire avec les microdonnées |
| Perpétration | absente des résultats lus | présente | aucune comparaison |

### Inferences
- Une comparaison BDMC / DEPP n'est défendable qu'en niveau d'ordre de grandeur et avec les trois réserves du tableau. Un écart où BDMC dépasse la DEPP peut venir du rappel et du lieu, sans différence réelle.
- Les figures en ligne devraient être demandées en priorité pour la 3e ; ce sont elles qui rendraient la source utilisable.
- La couverture DROM existe dans le champ, mais l'absence de résultat par DROM dans la note lue laisse penser que seule une demande de microdonnées pourrait la donner, sous réserve de la taille d'échantillon.

### Gaps
- Note 23.08 et figures en ligne non lues (403). Tableaux complets pour la 3e non vérifiés.
- Taille de l'échantillon 2022 non trouvée dans les documents lus.
- Couverture exacte de Mayotte en 2022 non confirmée.
- Aucune ventilation académique trouvée, sans preuve qu'elle n'existe pas.
- Présence de l'édition 2022 sur Quetelet non vérifiée. Aucun résultat de l'édition 2026 trouvé ; absence non prouvée.

## DEPP / ministère : Sivis, absentéisme, questionnaire harcèlement, données ouvertes

### Takeaway
Ces trois dispositifs sont nationaux et publiés sous forme de notes. Seule la grille harcèlement interroge les élèves, avec un indice composite. Sivis (signalements) et l'absentéisme administratif (absences non justifiées, chefs d'établissement) ne se comparent pas à des déclarations d'élèves de BDMC. Je n'ai trouvé aucun jeu ouvert sur ces thèmes sur data.education.gouv.fr.

### Cited Findings
**Grille d'auto-évaluation du harcèlement (« baromètre »)**
- Novembre 2024 : 5 % des collégiens en situation de harcèlement, 3 % des écoliers et 3 % des lycéens ; 7 % des collégiens « à surveiller » [LU] — [NI 25.43](https://www.education.gouv.fr/sites/default/files/2025-09/depp-ni-2025-43-441348.pdf).
- À champ constant (secteur public), collège 5 % en 2024 contre 6 % en 2023 ; 5 % en public, 4 % en privé sous contrat [LU] — [NI 25.43](https://www.education.gouv.fr/sites/default/files/2025-09/depp-ni-2025-43-441348.pdf).
- En 3e : « relativement identique de la sixième à la troisième », sans chiffre dans la note. Filles aussi concernées que garçons [LU] — [NI 25.43](https://www.education.gouv.fr/sites/default/files/2025-09/depp-ni-2025-43-441348.pdf).
- Méthode : 135 écoles, 300 collèges, 300 lycées tirés au sort, deux classes par établissement du second degré, 36 000 répondants, champ « France ». Pour un collégien : 5 atteintes répétées sur 21 ou 6 réponses négatives sur 10 sur la qualité de vie scolaire [LU] — [NI 25.43](https://www.education.gouv.fr/sites/default/files/2025-09/depp-ni-2025-43-441348.pdf).
- Une édition ultérieure, à protocole modifié (nom inscrit au volontariat), donnerait 4 % au collège, jugée non comparable par la DEPP [EXTRAIT] — [Banque des territoires](https://www.banquedesterritoires.fr/harcelement-scolaire-des-taux-stables-mais-des-signaux-de-vulnerabilite-persistants). Date non vérifiée.

**Sivis (incidents graves signalés)**
- 2022-2023 : 13,7 incidents pour 1 000 élèves dans le second degré, 15,8 dans les collèges [LU] — [NI 24.04, miroir](https://www.cafepedagogique.net/wp-content/uploads/2024/02/t-l-charger-la-note-d-information-n-24-04-160611_0.pdf). Champ « France, établissements publics et privés sous contrat du second degré ».
- 2024-2025 : 16 pour 1 000 dans les collèges ; huit incidents sur dix au collège sont des atteintes verbales [EXTRAIT] — [NI 26.03, miroir](https://www.pedagogie.ac-nice.fr/cpe/wp-content/uploads/sites/24/2026/02/Note-dInformation-DEPP-n°-26-03.pdf) ; [DEPP](https://www.education.gouv.fr/depp/les-signalements-d-incidents-graves-dans-les-ecoles-et-etablissements-publics-et-prives-sous-contrat-469379).

**Absentéisme administratif (second degré public)**
- 2024-2025 : 7 % des élèves du second degré public en moyenne [EXTRAIT] — [NI 26.11](https://www.education.gouv.fr/depp/en-2024-2025-l-absenteisme-touche-en-moyenne-7-des-eleves-du-second-degre-public-504440).
- 2023-2024 : au collège, 5 % d'élèves absentéistes (4 demi-journées ou plus non justifiées dans le mois), dont 1,1 % à plus de 10 demi-journées [EXTRAIT] — [NI 25.33, miroir](https://www.pedagogie.ac-nice.fr/cpe/wp-content/uploads/sites/24/2025/06/depp-ni-2025-33-227064.pdf).

**Portails de données**
- API de data.education.gouv.fr, recherche sur « absenteisme », « climat scolaire » : 0 jeu ; recherche élargie à violence, harcèlement, Sivis, victimation : deux jeux sans rapport (label égalité filles-garçons, livre d'or 1914-1918) [LU] — [API, exemple](https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets?where=%22absenteisme%22&limit=20&select=dataset_id,default.title).
- API de data.gouv.fr, recherche sur « climat scolaire victimation » et « absenteisme eleves » : 0 résultat [LU] — [API](https://www.data.gouv.fr/api/1/datasets/?q=absenteisme%20eleves&page_size=10). Une recherche par API est un test limité.

**Écart de formulation avec BDMC**
- Harcèlement DEPP : indice composite. BDMC : harcèlement *commis en groupe*. Pas comparable.
- Absentéisme : 4 demi-journées non justifiées par mois selon les chefs d'établissement, sur le public, contre absences non autorisées déclarées sur 30 jours dans BDMC. Mesures différentes, même si la durée d'un mois est proche.
- Sivis : signalements par 1 000 élèves, pas de prévalence d'élèves. Pas comparable.

### Inferences
- Le taux de 5 % de la DEPP ne doit pas être rapproché d'un indicateur de victimisation BDMC : il exige des atteintes multiples répétées.
- Les données complémentaires (tableaux en ligne) sont le seul endroit probable pour des données par niveau ou par académie.

### Gaps
- Taux d'absentéisme par académie, DROM et niveau 3e non lus : les notes 25.33 et 26.11 n'ont pas été ouvertes.
- Dispositif Sivis par académie non vérifié. Licence des fichiers en ligne de la DEPP non vérifiée.

## SSMSI / Interstats et délinquance auto-déclarée (ISRD)

### Takeaway
Le SSMSI donne des faits enregistrés (victimes et mis en cause), pas une prévalence auto-déclarée, et son enquête VRS interroge les 18 ans et plus. Je n'ai trouvé aucune enquête nationale récente de délinquance auto-déclarée pour la France. Le volet français ISRD-3 / UPYC n'a qu'une couverture locale ou un champ d'âge différent. C'est la lacune la plus nette pour les indicateurs BDMC de vol, cambriolage, vandalisme et perpétration.

### Cited Findings
- Entre 2016 et 2025, les mineurs enregistrés comme victimes augmentent de 77 %, les mineurs mis en cause baissent de 15 % ; part des mineurs parmi les mis en cause : 17 % à 11 % [EXTRAIT] — [SSMSI, Interstats](https://www.interieur.gouv.fr/Interstats/Actualites/Victimes-et-mis-en-cause-mineurs-enregistres-par-les-services-de-securite-interieure-etat-des-lieux-sur-dix-ans).
- Enquête VRS 2023 : majeurs seulement, 18 ans ou plus en logement ordinaire, France hors Mayotte et Guyane [LU-résumé] — [Insee](https://www.insee.fr/fr/statistiques/8616861?sommaire=8616883).
- Volet français du projet UPYC, Bouches-du-Rhône, rapport de février 2016 [EXTRAIT] — [HAL](https://halshs.archives-ouvertes.fr/halshs-02048745v1/file/EnqueteCNRS_adolescents-et-loi_Rapport_2016-02-07.pdf). L'ouverture a été refusée par une protection anti-robots.
- ISRD-3 : environ 10 000 adolescents de 11 à 14 ans selon la présentation, infractions surtout numériques, 35 % de téléchargement illégal dans l'année chez les collégiens [EXTRAIT] — [communiqué CNRS](https://www.echosciences-grenoble.fr/uploads/document/attachment/23335230/cpcnrs_inte_769_grationsocialeados_frweb.pdf) ; [Santé mentale](https://www.santementale.fr/2018/10/integration-sociale-des-adolescents-issus-des-minorites-une-premiere-etude-comparative-entre-pays/).
- Écart avec BDMC : le SSMSI compte des personnes enregistrées, BDMC mesure une déclaration sur 12 mois. Pas comparable.

### Inferences
- Pour la perpétration, la comparaison nationale la plus défendable reste les bagarres et le harcèlement d'EnCLASS (section suivante), mais pas le vol ni le cambriolage.
- ISRD s'appuie sur un rappel annuel selon sa méthode internationale ; c'est à vérifier dans le rapport français, car je ne l'ai pas lu.

### Gaps
- Tranches d'âge publiées par le SSMSI (13-14, 15-17, etc.) non vérifiées : page 403.
- Rapport UPYC non lu : population, rappel, chiffres et accès aux données à confirmer. Aucun ISRD-4 français trouvé, sans preuve d'absence.
- Aucune source trouvée sur les vols, cambriolages ou vandalisme auto-déclarés en 3e en France.

## EnCLASS / HBSC : violence, cyberviolence, sommeil, écrans, famille

### Takeaway
EnCLASS 2018 est le seul ensemble lu qui donne des chiffres par niveau **et** par région, y compris la perpétration. Mais il date de 2018, couvre la France métropolitaine (pas de DROM), et rappelle 2 mois pour le harcèlement. Son item « bagarre » sur 12 mois est le meilleur point de contact avec BDMC. Les éditions 2022 et 2024 ont des publications centrées sur la santé mentale et les substances ; je n'y ai pas trouvé les modules violence, sommeil ou écrans.

### Cited Findings
**Éditions et échantillons**
- 2018 : 12 973 collégiens, dont 915 en Bretagne, France métropolitaine, questionnaire en ligne d'avril à juin 2018 [LU] — [Rapport Bretagne](https://www.ehesp.fr/wp-content/uploads/2022/09/EnCLASS-HBSC-2018-Region-BRETAGNE-College-2020_11_27.pdf).
- 2022 : 5 919 collégiens et 3 418 lycéens, France hexagonale [EXTRAIT] — [Godeau, présentation 2024](https://host.credim.u-bordeaux.fr/dnn-adea/Portals/0/PDF/Docs_Conferences/2024_Cambo_Diaporamas/E_Godeau.pdf).
- 2024 : 99 collèges et 175 lycées de France hexagonale, 11 731 élèves dont 4 088 collégiens, 11 397 analysés, participation 80 %. Une partie des questions sur les comportements interdits ou à risque n'est posée qu'à partir de la 3e [LU] — [OFDT, note février 2026](https://www.ofdt.fr/sites/ofdt/files/2026-03/note-enclass-2026.pdf).

**Bagarres, 12 derniers mois** (« Au cours des 12 derniers mois, combien de fois as-tu participé à une bagarre ? ») [LU]
- Collège : garçons 53,9 %, filles 28,8 %. En 3e : garçons 47,0 %, filles 28,4 % — [Fiche EnCLASS 2018](https://www.ehesp.fr/wp-content/uploads/2021/01/1-Fiche-EnCLASS-2018-Harcelement-bagarres.pdf).
- Bretagne, tous niveaux : 39,3 % [36,6-42,0], contre 41,6 % en France métropolitaine ; garçons 49,0 %, filles 30,0 % — [Rapport Bretagne](https://www.ehesp.fr/wp-content/uploads/2022/09/EnCLASS-HBSC-2018-Region-BRETAGNE-College-2020_11_27.pdf).

**Harcèlement et cyberharcèlement, 2 derniers mois** [LU] — [Fiche EnCLASS 2018](https://www.ehesp.fr/wp-content/uploads/2021/01/1-Fiche-EnCLASS-2018-Harcelement-bagarres.pdf)
- Harcèlement subi (au moins 2 fois par mois) : 5,3 % au collège, sans différence significative selon le sexe ou le niveau.
- Cyberharcèlement subi au moins une fois : 7,8 % ; en 3e, filles 10,3 %, garçons 5,9 %.
- Auteur de harcèlement avéré : garçons 2,8 %, filles 2,1 % ; en 3e, garçons 3,1 %, filles 1,6 %.
- Participation à du cyberharcèlement au moins une fois : 4,7 %.
- Tableau par niveau, 3e, garçons puis filles : ni victime ni auteur 93,4 / 94,5 ; victime non auteur 3,5 / 3,8 ; auteur non victime 2,2 / 0,8 ; les deux 0,9 / 0,8.
- Attention : en 2018, passage du terme « brimade » à « harcèlement », ruptures de série à interpréter avec prudence selon les auteurs.

**Région** [LU] — [Rapport Bretagne](https://www.ehesp.fr/wp-content/uploads/2022/09/EnCLASS-HBSC-2018-Region-BRETAGNE-College-2020_11_27.pdf) ; [Rapport Corse](https://www.ehesp.fr/wp-content/uploads/2022/09/EnCLASS-HBSC-2018-Region-CORSE-College-2020_11_27.pdf) (URL contrôlée, contenu non lu)
- Bretagne, tous niveaux : harcèlement subi avéré 4,6 % [3,5-6,0] contre 5,3 % en France ; cyberharcèlement subi 7,9 % [6,2-10,0] contre 7,8 %.
- Bretagne, tous niveaux : sport au moins plusieurs fois par semaine 65,0 % [60,3-69,5] contre 66,7 %. Le rapport présente sexe et région, pas la 3e.
- Le rapport contient aussi des tableaux sur le dialogue avec les parents, le soutien familial et les réseaux sociaux (échelles et usage problématique), à consulter au besoin.

**Résultats récents hors du champ comparable (pour mémoire)**
- 2024 : 70 % des collégiens ont un bon niveau de bien-être mental ; 15 % de solitude la plupart du temps. Les plaintes psychologiques sont rapportées pour la 6e, la 5e et la 4e [LU] — [SpF, communiqué du 2 juin 2026](https://www.santepubliquefrance.fr/sites/default/files/2026-06/cp_Enabee_EnCLASS_20260602.pdf). Le bien-être n'est pas comparable entre éditions BDMC.

**Accès aux données**
- Données signalées via data.sciencespo dans une présentation de 2023 [EXTRAIT] — [EnCLASS, Semaine Data-SHS 2023](https://halshs.archives-ouvertes.fr/hal-04492427v1/file/EnCLASS_SemaineDataSHS_2023_partie1.pdf).

**Écart de formulation avec BDMC**
- Bagarre sur 12 mois : rappel identique, mais une bagarre n'est pas « blesser quelqu'un » ni « violence en groupe ». Proche, pas équivalent.
- Harcèlement sur 2 mois, avec définition lue aux élèves : rappel bien plus court que 12 mois.
- Champ : hexagone seulement, à rapporter à la 3e, 2018 étant antérieur aux éditions BDMC.

### Inferences
- Les rapports régionaux 2018 offrent une référence régionale sérieuse. Leurs intervalles larges (autour de ±3 points pour la Bretagne) interdisent un classement fin entre régions.
- EnCLASS ne peut pas servir de comparaison directe avec les DROM ni avec une comparaison outre-mer.

### Gaps
- Aucun chiffre EnCLASS 2022 ou 2024 trouvé sur les bagarres, le harcèlement, le sommeil ou les écrans. Les fiches thématiques sont peut-être publiées ailleurs.
- Sommeil et règles familiales : non trouvés dans les parties lues du rapport régional 2018.
- Conditions actuelles d'accès aux microdonnées non confirmées. Licence inconnue.

## Sommeil

### Takeaway
Je n'ai trouvé que des données HBSC 2010 pour la France, et aucune heure de lever ou de coucher des jours d'école exploitable pour la 3e. Aucune comparaison directe avec les indicateurs BDMC de lever et de coucher n'est possible avec ce qui a été lu.

### Cited Findings
- HBSC 2010, collégiens : les 15 ans dorment environ une heure et demie de moins que les 11 ans ; près d'un élève sur cinq en 3e dort moins de 7 heures par nuit (« petits dormeurs »). Aucune heure de lever ou de coucher sur la page [LU-résumé] — [SpF](https://www.santepubliquefrance.fr/sommeil/article/une-forte-baisse-du-temps-de-sommeil-au-cours-de-ladolescence).
- 9 251 élèves de 11 à 15 ans, dette de sommeil de 16,0 % à 11 ans, 40,5 % à 15 ans ; fatigue matinale 34,1 % à 15 ans ; privation chronique pour un quart des 15 ans [EXTRAIT] — [INSV, carnet Sommeil et scolarité](https://institut-sommeil-vigilance.org/wp-content/uploads/2020/02/INSV-Carnet-7-Sommeil-Scolarit%C3%A9.pdf) ; [SpF, document](https://www.santepubliquefrance.fr/content/download/654743/4396139?version=1).
- Écart avec BDMC : durée et dette de sommeil contre heures déclarées de lever et de coucher ; 2010 contre 2022-2025.

### Inferences
- Il ne faut pas rapprocher ces chiffres de BDMC au-delà d'un contexte historique ; l'écart de 12 à 15 ans empêche toute lecture d'évolution.

### Gaps
- Aucune source récente pour les 14-15 ans trouvée (INSV récent, EnCLASS 2022 ou 2024, ELFE). Cette recherche reste à faire ; l'absence n'est pas prouvée.

## Écrans et usages d'internet (avec tranches d'âge)

### Takeaway
La meilleure source est l'étude Arcom 2025 : microdonnées publiques sous Licence Ouverte, 11-17 ans par âge fin, contrôle parental côté parent et côté enfant. Le Baromètre du numérique donne une bande 12-17 ans sur 201 répondants seulement, sans âge fin. Tous ces chiffres portent sur la France entière au mieux, sans DROM vérifié et sans région.

### Cited Findings
**Arcom, « La protection des mineurs en ligne » 2025**
- 2 000 adolescents de 11 à 17 ans et un de leurs parents, en ligne, 9-23 avril 2025, institut BVA, parent présent pour 28 % de l'échantillon ; base anonymisée en TXT et XLSX, datamap, guide. Licence Ouverte v2.0 [LU] — [data.gouv.fr](https://www.data.gouv.fr/datasets/68d4f87926ec7aed68ef531c) ; [guide](https://static.data.gouv.fr/resources/la-protection-des-mineurs-en-ligne-2025/20250925-080830/protection-des-mineurs-en-ligne-arcom-guide-dutilisation.pdf).
- Publié : 83 % des 11-17 ans régulièrement exposés à au moins un des six risques [LU] — [Baromètre 2026, citant l'Arcom](https://www.vie-publique.fr/files/rapport/pdf/301998.pdf).

**[CALCUL] Arcom, base anonymisée, poids `WEIGHT1`, N = 1 998 (14 ans : 329 ; 15 ans : 292).** Pourcentages pondérés, sans correction de plan. Avec environ 300 répondants, l'incertitude est d'au moins ±5 à 6 points par âge — [base TXT](https://static.data.gouv.fr/resources/la-protection-des-mineurs-en-ligne-2025/20250925-080829/protection-des-mineurs-en-ligne-arcom-base-anonymisee-complete.txt) ; [datamap](https://static.data.gouv.fr/resources/la-protection-des-mineurs-en-ligne-2025/20250925-080826/protection-des-mineurs-en-ligne-arcom-datamap.xlsx).

| Variable | Formulation | 14 ans | 15 ans | 11-17 ans |
|---|---|---|---|---|
| P4, volet parent | « a-t-il installé ou paramétré les outils de contrôle parental suivants de votre enfant ? » : au moins un outil | 70,6 | 63,4 | 67,0 |
| EQ6 code 9, volet enfant | « Il y a un contrôle parental sur mon ordinateur, téléphone et sur mon/mes compte(s) sur les réseaux sociaux » | 33,5 | 23,9 | 32,8 |
| EQ6 code 5, volet enfant | « Mes parents surveillent ce que je fais en ligne » | 33,7 | 27,7 | 35,2 |
| EQ6 code 1, volet enfant | « J'ai un temps limité chaque jour sur les écrans » | 38,1 | 28,0 | 36,2 |
| EQ6 code 3, volet enfant | « Je n'ai pas le droit d'utiliser mon téléphone au moment du coucher, la nuit » | 55,3 | 50,3 | 55,7 |
| EQ6 code 7, volet enfant | « Mes parents peuvent me géolocaliser » | 50,3 | 42,8 | 44,5 |

- Contrôle : les colonnes `P4_R_1`...`P4_R_5` et `EQ6_R_1`...`EQ6_R_12` contiennent le code de chaque réponse citée, non un drapeau 0/1 ; une première tabulation sans ce décodage donnait des résultats faux. Après décodage, « Aucun » à P4 vaut 33,0 % sur 11-17 ans, soit le complément exact de `NBR_P4 > 0` (67,0 %). Je n'ai pas rapproché ces valeurs des tableaux publiés de l'Arcom.
- Le fort écart parent / enfant (63-71 % contre 24-34 %) montre que la formulation et le répondant dominent. Il faut savoir qui répond dans BDMC avant toute comparaison.
- Fréquence d'usage `PL1_R` (réseaux, vidéo, jeux, messageries) disponible dans la base, mais je n'ai pas pu associer chaque colonne à son item dans la datamap : pas de chiffre rapporté.

**Baromètre du numérique, édition 2026 (Crédoc pour Arcep, Arcom, CGE, ANCT)**
- 4 145 personnes du 5 au 21 juin 2025, dont 201 de 12 à 17 ans, en ligne après accord parental ; quotas sur âge, sexe, région, agglomération et PCS. 18 ans et plus : France métropolitaine [LU] — [Rapport](https://www.vie-publique.fr/files/rapport/pdf/301998.pdf) ; [infographie](https://www.arcep.fr/uploads/tx_gspublication/barometre-du-numerique-edition-2026_INFOGRAPHIE.pdf).
- 12-17 ans : jeux en ligne 70 % ; messageries instantanées tous les jours 79 %, appels via application tous les jours 57 % [LU] — [Rapport](https://www.vie-publique.fr/files/rapport/pdf/301998.pdf). Les taux pour réseaux sociaux, musique et streaming chez les 12-17 ans n'ont pas été extraits.
- Ensemble 12 ans et plus, jeux en ligne 51 %. Le rapport note que ce taux est un minimum, une interrogation plus détaillée de 2022 ayant donné 62 % [LU] — [Rapport](https://www.vie-publique.fr/files/rapport/pdf/301998.pdf).

**Autres**
- 80 % des 11-15 ans ont un smartphone en 2025, 87 % des 8-15 ans disposent d'au moins un équipement (Baromètre enfance et numérique) [LU] — [SpF, La Santé en action](https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006808.pdf).
- 74 % des collégiens passent souvent ou assez souvent du temps sur les réseaux sociaux, 10 % jamais (DEPP 2022) [LU-résumé] — [Insee](https://www.insee.fr/fr/statistiques/8616861?sommaire=8616883). Ce chiffre est tous niveaux et France entière.
- Mildeca / Toluna Harris : 2 074 personnes de 15 ans et plus, 26 septembre-2 octobre 2025 ; ne cible pas les collégiens [LU] — [SpF](https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006808.pdf).
- Génération Numérique : dernière enquête 11-18 ans repérée, 6 517 jeunes, septembre 2020-janvier 2021 ; Born Social 2025 : 76 % des 11-12 ans sur au moins un réseau [EXTRAIT] — [Génération Numérique 2021](https://centre-hubertine-auclert.fr/sites/default/files/medias/egalitheque/documents/les-pratiques-numeriques-2021.pdf) ; [Born Social 2025](https://www.geekjunior.fr/wp-content/uploads/2025/10/BORN-SOCIAL-2025_Optimized.pdf). Échantillons non probabilistes à vérifier.

**Écart de formulation avec BDMC**
- BDMC : usage de réseaux, streaming, musique et jeux, avec un libellé à reprendre ; contrôle parental en ligne. Arcom : mêmes objets, âge fin, deux répondants. C'est le rapprochement le plus prometteur, sous réserve du libellé BDMC.
- Temps d'écran : hors comparaison entre éditions BDMC ; à ne pas utiliser pour les évolutions.

### Inferences
- Pour le contrôle parental à 14-15 ans, un recalcul propre sur la base Arcom (avec intervalles et sexe) est faisable. Comme c'est une enquête en ligne par quotas, les réserves de représentativité s'appliquent.
- Une comparaison province Sud / France doit tenir compte de l'écart de terrain (école contre panel en ligne), du répondant et de la présence d'un parent.

### Gaps
- Pas de ventilation régionale ou DROM vérifiée pour Arcom ni pour le Baromètre.
- Baromètre : couverture exacte des 12-17 ans (métropole ou non) à confirmer ; contrôle parental absent des passages lus.
- Items `PL1_R` à identifier dans le questionnaire ou les rapports Arcom.

## Supervision familiale et loisirs

### Takeaway
Je n'ai trouvé aucune source française comparable sur les sorties non surveillées après 19 h ou 22 h, ni sur le fait d'être seul le soir. Pour les loisirs, seuls des items proches existent : le sport d'EnCLASS et des usages numériques. C'est une lacune de sources et aussi une limite de mes recherches, peu ciblées sur ce point.

### Cited Findings
- Sport pendant le temps libre, collège 2018, au moins plusieurs fois par semaine : 66,7 % en France métropolitaine ; Bretagne 65,0 % [LU] — [Rapport Bretagne](https://www.ehesp.fr/wp-content/uploads/2022/09/EnCLASS-HBSC-2018-Region-BRETAGNE-College-2020_11_27.pdf).
- Règles familiales numériques à 14-15 ans : voir le tableau [CALCUL] Arcom de la section précédente.

### Inferences
- Les indicateurs BDMC sur les sorties du soir risquent de rester sans point de comparaison français direct. HBSC et ESPAD sont à examiner pour un item sur la surveillance parentale (savoir où l'on est le soir), que je n'ai pas vérifié.

### Gaps
- Pas de recherche poussée sur : ESPAD (sorties et supervision), Insee ou INJEP (loisirs des adolescents), ministère de la Culture (pratiques culturelles par âge), INJEP / Baromètre sport. Ces sources sont des pistes, pas des résultats.
