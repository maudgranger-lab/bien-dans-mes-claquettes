# Article final : axes d'étude et graphiques proposés

Proposition de travail du 2026-11-08. **Décision du 2026-11-08 : axes A, B, C et E retenus ; l'axe D (violences par l'ODD 4.a.2) est écarté.** Livrable : article Kaggle (Python, Plotly) et rapport PDF (R, ggplot2, `rapport/`). La proposition part des trois thèmes retenus (bien-être et santé, dont les violences ; consommations ; temps d'écran) et ajoute deux niveaux de comparaison à l'analyse locale : France et outre-mer, puis Nations unies.

**En bref.** Chaque thème a au moins un comparateur, mais jamais au même niveau de solidité :

- **Consommations** : comparaison solide en 3ᵉ avec l'Hexagone, La Réunion et la Guyane (EnCLASS, déjà établie en v0.3.0).
- **Écrans** : situation nouvelle grâce à une **même échelle**, la Social Media Disorder Scale, commune au BSJ calédonien et à l'enquête OMS HBSC (44 pays). Ni la population, ni l'année, ni peut-être le dénominateur ne sont les mêmes : on situe un ordre de grandeur, on ne classe pas.
- **Bien-être et violences** : on ne peut situer que des ordres de grandeur, par des enquêtes aux questions différentes.

Côté ONU, la base ODD ne contient **presque rien sur la Nouvelle-Calédonie**. Pour ces trois thèmes, seul l'alcool en litres par habitant (3.5.2) y figure, avec, hors thèmes, les naissances chez les adolescentes (3.7.2) et les homicides de 2006 à 2009 (16.1.1). Ce manque est en soi un résultat. Il rejoint la question posée par le post LinkedIn du professeur : que valent des indicateurs internationaux quand les données manquent ?

Tous les chiffres BDMC ci-dessous viennent de requêtes sur `bdmc.duckdb` v0.4.0. Les chiffres BSJ « calcul pondéré » sont mes requêtes sur le CSV ouvert. Les autres sont lus dans les sources citées. Données structurées : `research_notes/Article final - comparaisons et ODD/`.

## 1. Ce qu'apporte le lien LinkedIn

Le lien ne renvoie pas à une étude sur les adolescents. C'est un post du **Global Data Barometer** (novembre 2026) qui présente l'article de Ievgen Bilyk, *What Is Behind Open Data Country Scores? A Comparative Study of Five International Benchmarks* ([JeDEM, 2026](https://jedem.org/index.php/jedem/article/view/1223)). D'après le post, cet article compare cinq indices d'ouverture des données (GDB, ODIN…). Le post ajoute que mesurer l'usage réel des données reste difficile.

L'idée à en tirer pour l'article : **traiter la disponibilité des données comme un objet d'étude**, pas seulement comme une limite en fin de texte. Il s'agit de dire ce que les plateformes internationales savent de la jeunesse calédonienne, comparé à la France et aux voisins. C'est l'axe E ci-dessous. L'article JeDEM lui-même n'a pas été lu (seul le post l'a été).

## 2. Axes d'étude et graphiques proposés

### Axe A — Consommations : un profil calédonien marqué dès la 3ᵉ

Question : la province Sud se distingue-t-elle de l'Hexagone et des DROM, et ce profil se retrouve-t-il à 17 ans ?

| # | Graphique | Données | Limites |
|---|---|---|---|
| A1 | **Points comparés** (déjà dans l'article v0.4.0) : tabac, alcool, cannabis 30 j, vapotage vie ; province Sud 2022 et 2025, Hexagone 3ᵉ 2021/2022/2024, La Réunion et Guyane 3ᵉ 2021 | BDMC ; EnCLASS (OFDT, notes 2021, 2022, 2026) | Un an d'écart ; calendrier scolaire (BDMC interroge plus tôt dans l'année, ce qui sous-estime plutôt BDMC) ; tabac BDMC plus large (roulé, cigare) |
| A2 | **Pente 3ᵉ → 17 ans** : pour la NC et l'Hexagone, un point en 3ᵉ (BDMC, EnCLASS) et un à 17 ans (ESCAPAD 2023), reliés par un trait | BDMC 2025 ; EnCLASS 2024 ; [ESCAPAD 2023 DROM-COM](https://www.ofdt.fr/sites/ofdt/files/2025-08/note-drom-escapad-2025.pdf) | Deux enquêtes différentes, et ce n'est pas une cohorte : la pente illustre une hypothèse (l'alcool rattrape plus vite en NC) sans la prouver (l'alcool semblerait rattraper plus vite en NC) |
| A3 | **Pacifique français** : tabac et alcool 30 j, NC / Polynésie / Wallis | Tableau du [rapport BSJ 2025](https://data.gouv.nc/api/explore/v2.1/catalog/datasets/bsj-2025/attachments/barometresantejeune25_1pdf) | NC 13-18 ans contre 13-17 ans ailleurs ; aucun chiffre de 3ᵉ ; contexte seulement |
| A4 | **Repère ONU 3.5.2** : litres d'alcool pur par habitant de 15 ans ou plus, 2010-2024, NC, France, Polynésie, La Réunion | [API ODD](https://unstats.un.org/SDGAPI/swagger/), série `SH_ALC_CONSPT` (OMS GISAH) | Adultes, pas élèves ; valeurs 2023 = 2024 partout (report d'estimation probable) ; modélisé par l'OMS |

Valeurs A4 (litres, 2024) : NC 8,19 (10,32 en 2010), France 11,19, La Réunion 10,55, Martinique 10,93, Guadeloupe 9,95, Polynésie 7,41, Nouvelle-Zélande 8,85, Australie 10,51, monde 4,86. Selon ces estimations de l'OMS, la NC consomme moins d'alcool par adulte que la France et les DROM. Cela va dans le sens du constat de la 3ᵉ, où l'alcool n'est pas plus élevé. À l'inverse, la mesure à 17 ans (ESCAPAD 2023 : 65,1 % en NC contre 58,6 % dans l'Hexagone) va dans l'autre sens. Ces repères portent sur des populations différentes et ne se comparent pas entre eux : le rapprochement reste thématique.

**Tabac à l'ONU (3.a.1)** : la série existe pour la France (33,6 % des 15 ans et plus, standardisé, 2024) et les États du Pacifique, **mais pas pour la NC ni pour les outre-mer**. On peut le montrer, mais sans point calédonien.

### Axe B — Écrans : le seul thème avec une échelle internationale commune

Question : que peut-on dire de l'exposition aux écrans et de l'usage problématique des réseaux sociaux en 3ᵉ, et comment le situer ?

| # | Graphique | Données | Limites |
|---|---|---|---|
| B1 | **Distribution du temps d'écran BDMC 2025** (jour de cours, week-end), en barres empilées par genre | BDMC `SD1`, `SD2` (2025 seulement) | Non comparable à 2022 (règle du projet) ; temps déclaré |
| B2 | **Usage problématique des réseaux sociaux (SMDS ≥ 6/9)**, par sexe : NC 10-18 ans et 13-15 ans (BSJ) ; France et moyenne HBSC à 11, 13 et 15 ans | BSJ 2025 (rapport) ; [OMS Europe, HBSC 2021/2022, vol. 6, annexe p. 26-27](https://iris.who.int/server/api/core/bitstreams/f787fae6-e564-477c-a0e6-d54f24b38f0b/content) | Même échelle, mais pas la même population (10-18 contre 11-15 ans), ni la même année (2025 contre 2022), ni peut-être le même dénominateur ; pas d'intervalle : ne pas classer ; BSJ ≠ BDMC |
| B3 | **Évolution 2019 → 2025 publiée par l'ASS-NC** de l'écran ≥ 2 h de temps libre (BSJ), par province : un graphique en haltères | Rapport BSJ 2025 (Sud 72 → 78 %, Nord 53 → 63 %, îles Loyauté 45 → 56 %) | Évolution BSJ, **pas BDMC** (les écrans BDMC sont 2025 seulement) ; significativité par province non publiée ; temps libre seulement |

Chiffres clés :

- BDMC 2025 : 78,5 % des élèves déclarent au moins 2 h d'écran un jour de cours, et 24,2 % 6 h ou plus (n = 2 398).
- BSJ 2025 : 74 % des 10-18 ans passent au moins 2 h d'écran sur leur temps libre (67 % en 2019, évolution BSJ), 78 % en province Sud.
- Usage problématique des réseaux sociaux : 12,5 % des 10-18 ans en NC (13 % des filles, 12 % des garçons), 14 % des 13-15 ans. HBSC 2022, lu dans l'annexe du rapport OMS (vérifié le 2026-11-08) : en France, 10 % des filles et 6 % des garçons de 11 ans, 14 % et 8 % à 13 ans, 10 % et 4 % à 15 ans ; moyenne HBSC 9 %, 12 % et 11 % à 11, 13 et 15 ans. Le rapport ne publie pas de valeur France tous âges : les « 9 % » de la source secondaire ne sont pas à citer. À 15 ans, la France est parmi les plus basses pour les garçons (4 %) ; pour les filles (10 %), elle est sous la moyenne HBSC (14 %) sans être parmi les plus basses.

**Limite à écrire.** BDMC ne contient pas l'échelle SMDS. La comparaison internationale se fait donc par le BSJ, et BDMC ne sert qu'à décrire la 3ᵉ. Un pont plus précis (BSJ, province Sud, 14-15 ans au collège, n = 208 avec poids) est possible. Mais le CSV ouvert (`bsj_2025_data_gouv_v1`) ne reproduit pas les chiffres publiés (vérifié le 2026-11-08) : pour l'écran ≥ 2 h, 68,0 % pondéré (67,5 % brut) contre 73 % chez les 13-15 ans, 72,1 % contre 74 % au total. Le CSV donne des taux supérieurs au publié dans les trois provinces (Sud 80 % contre 78 %, Nord 68 % contre 63 %, îles Loyauté 60 % contre 56 %), mais inférieurs pour le total. Les tests simples (brut contre pondéré, exclusion des non-réponses, tranches d'âge) n'expliquent pas ces écarts. Une piste : les poids du CSV donnent 47 % du total à la province Sud, alors que les taux publiés par province ne redonnent les 74 % publiés qu'avec une part du Sud d'environ trois quarts. Les poids du fichier ouvert et ceux du rapport peuvent donc différer ; c'est une hypothèse, non confirmée. **Seuls les chiffres publiés par l'ASS-NC sont cités** ; la question est à poser à l'ASS-NC. L'ONU n'a **aucun indicateur ODD sur les écrans** : le rattachement n'est que contextuel (cible 3.4, santé mentale).

### Axe C — Bien-être et santé mentale : des ordres de grandeur, pas des écarts

Question : comment situer le mal-être déclaré en 3ᵉ, sachant que BDMC n'utilise aucune échelle standard sauf Rosenberg ?

| # | Graphique | Données | Limites |
|---|---|---|---|
| C1 | **Mal-être déclaré selon l'exposition aux violences** (association, déjà dans l'article) | BDMC 2025 | Association, pas cause |
| C2 | **Idées et tentatives de suicide, Pacifique français** : NC, Polynésie, Wallis ; et lycéens de l'Hexagone pour les idées | Rapport BSJ 2025 ; [EnCLASS 2022, SpF](https://www.santepubliquefrance.fr/sante-mentale/depression-et-anxiete/enquetesetudes/la-sante-mentale-et-le-bien-etre-des-collegiens-et-lyceens-en-france-hexagonale-resultats-de) | Âges différents ; « pensées » contre « envisagé sérieusement » ; question non posée aux collégiens dans l'Hexagone ; **pas de donnée BDMC équivalente** |
| C3 | **Repère ONU 3.4.2** (mortalité par suicide pour 100 000) : France, Australie, Nouvelle-Zélande, Fidji, monde, 2000-2021 | API ODD `SH_STA_SCIDE` | **NC et outre-mer absents** ; taux national par sexe, sans détail d'âge dans l'extraction (standardisation à vérifier), sans rapport direct avec les déclarations d'élèves ; sujet sensible, à traiter avec précaution |

Chiffres :

- BDMC 2025 (n = 2 408, « plutôt » et « tout à fait » d'accord réunis) : 73,3 % se disent d'accord avec « je me sens utile ; je suis satisfait(e) de ma vie », et 29,4 % avec « j'ai parfois envie de me faire du mal ».
- EnCLASS 2022 (collégiens de l'Hexagone) : 82 % satisfaits de leur vie (échelle de Cantril), 14 % à risque important de dépression.
- BSJ 2025 (NC, 10-18 ans) : 14 % ont sérieusement envisagé de se suicider (Polynésie 19 %, Wallis 25 %, chez les 13-17 ans), et 7 % ont fait une tentative.
- Mortalité par suicide en 2021 (ONU 3.4.2) : France 16,6, monde 9,2.

**Ce qu'on peut écrire** : BDMC ne contient pas d'indicateur d'idées suicidaires. Les 29,4 % d'élèves d'accord avec une envie de se faire du mal ne se comparent pas aux idées suicidaires sérieuses du BSJ (14 % en NC, 19 % en Polynésie, 25 % à Wallis, à des âges différents). Les chiffres du Pacifique et de l'Hexagone donnent donc un contexte, sans comparaison de niveau possible. Les taux de tentative (7, 19, 22 %) se présentent toujours avec le rappel des âges. **Ce qu'on ne peut pas écrire** : « les jeunes calédoniens vont plus mal que les Français ». Les questions diffèrent (accord avec une phrase contre échelle validée) et la question BDMC « satisfait de ma vie » fusionne deux idées.

Une limite des données ouvertes est à signaler : dans le CSV BSJ 2025, la variable « comment te sens-tu » (`sm1`) vaut `False` pour tous les répondants. Elle est inutilisable, à signaler à l'ASS-NC.

### Axe D — Violences : situer la Nouvelle-Calédonie par l'ODD 4.a.2 de l'UNESCO

Question : la violence subie par les collégiens calédoniens est-elle hors norme ?

| # | Graphique | Données | Limites |
|---|---|---|---|
| D1 | **Harcèlement à l'école 12 mois, Pacifique français** : NC (7 %), Sud 14-15 ans au collège (5 %, mon calcul), Polynésie (11 %), Wallis (11 %) | Rapport et microdonnées BSJ 2025 | Âges différents ; BDMC ne demande pas « à l'école » ; ni le BSJ ni BDMC ne reproduisent la définition de 4.a.2 |
| D2 | **Un indicateur ONU instable** : 4.a.2 pour la France, 28,8 % (2014), 48,7 % (2018), 80,4 % (2019), 58,9 % (2022), 84,6 % (2023) | [API UNESCO-ISU](https://api.uis.unesco.org/api/public/data/indicators?indicator=PER.BULLIED.2&geoUnit=FRA), `PER.BULLIED.2` | Toutes les valeurs sont des estimations de l'ISU (`UIS_EST`) ; l'explication probable des sauts, un changement d'enquête source (HBSC, PISA, TIMSS) ou de méthode, est à vérifier dans les métadonnées de l'ISU ; Australie et Nouvelle-Zélande oscillent de même ; NC absente ; Polynésie : 25,1 % en 2015 seulement |
| D3 | **Violences BDMC selon le genre**, 2022 → 2025, rattachées à 16.1.3 | BDMC `harmonise` | Recodé entre éditions ; évolution indiquée seulement si l'IC à 95 % de l'écart exclut 0 ; 16.1.3 vise la population générale |

Le graphique D2 pourrait être le plus pédagogique de la proposition. Pour un même pays, l'indicateur ODD publié varie de 29 % à 85 % d'une année à l'autre. Il illustre la difficulté de comparer des niveaux de violence d'une enquête à l'autre, à condition d'avoir vérifié l'origine des sauts avant de l'écrire.

### Axe E — Ce que l'ONU sait de la jeunesse calédonienne (axe « données »)

| # | Graphique | Données | Limites |
|---|---|---|---|
| E1 | **Carte de chaleur** : nombre d'observations de la base ODD par objectif (1 à 17) et par territoire : NC, France, Polynésie, Wallis, 5 DROM, Fidji, Vanuatu, Australie, Nouvelle-Zélande | API ODD, `Goal/Data` (`totalElements`), 2026-11-08 | Compte des observations, pas des indicateurs ; une série longue pèse plus qu'une série courte |
| E2 | **Tableau de couverture** des 17 rattachements de `correspondance_odd` : série ONU disponible pour la NC ? pour la France ? source alternative ? | `correspondance_odd` + API ODD + ISU | Construit à la main |

Valeurs E1 (observations), extrait :

| Objectif | NC | France | Polynésie | Wallis | La Réunion | Fidji | Vanuatu |
|---|---|---|---|---|---|---|---|
| 3 Santé | 95 | 1 413 | 89 | 109 | 76 | 1 207 | 1 236 |
| 4 Éducation | 56 | 3 833 | 0 | 56 | 0 | 512 | 573 |
| 5 Égalité de genre | 2 | 288 | 0 | 3 | 7 | 273 | 89 |
| 16 Paix, justice | 23 | 1 747 | 17 | 6 | 36 | 1 012 | 400 |

Selon le nombre d'observations de la base ONU, **les outre-mer français sont bien moins documentés que la France et que leurs voisins indépendants du Pacifique sur la santé, l'éducation et la violence**. Ce n'est pas uniforme : La Réunion n'a aucune observation pour l'objectif 4, la NC en a 56. L'égalité exacte entre la NC et Wallis (56) est à vérifier : série partagée ou artefact ? Pour la NC, la seule série sur la violence est le taux d'homicides de 2006 à 2009. Pour le Pacifique, la [base ODD de la CPS (Pacific Data Hub)](https://pacificdata.org/data/dataset/sdg-country-package-for-new-caledonia-dv-sdg-nc) couvre mieux la NC, déjà citée dans l'article. La comparer à la base ONU serait un prolongement naturel de l'axe E.

## 3. Proposition de plan pour l'article final

1. **Introduction** : BDMC, deux éditions, ce qu'on peut comparer et à quoi.
2. **Consommations** : A1, A2, A4 ; encart A3.
3. **Écrans** : B1, B2, B3.
4. **Bien-être et violences** : C1, D1, D3 ; encart C2.
5. **La Nouvelle-Calédonie dans les ODD** : E1, D2, E2, puis ce qu'il faudrait mesurer.
6. **Limites et sources.**

Soit environ 12 graphiques, dont 3 déjà faits (A1, C1, D3 partiellement).

## 4. Limites transversales

- **Aucun comparateur n'est BDMC.** Seules les consommations ont un comparateur en 3ᵉ. Ailleurs, on compare des tranches d'âge (10-18, 13-17, 11-15, 15 ans, 15 ans et plus), des périodes de rappel (30 jours, 12 mois) et des libellés différents. La règle du rapport v0.3.0 s'applique : même classe avant même âge, même indicateur, et conclusion en « même sens » seulement.
- **Comparabilité 2022-2025** : le temps d'écran, l'estime de soi et le bien-être restent 2025 seulement (règle du projet).
- **Microdonnées BSJ** : pondération fournie (`pond`) mais pas le plan de sondage ; mes intervalles seraient trop étroits ; non-réponses parfois codées `False`.
- **Base ODD de l'ONU** : beaucoup de valeurs modélisées (OMS) ou estimées (ISU) ; valeurs 2024 souvent reportées de 2023 ; extraction du 2026-11-08, susceptible d'évoluer.
- **Sources secondaires** : la valeur France HBSC est désormais lue dans le rapport de l'OMS ; les valeurs secondaires (blog, MILDECA 2018) ont été retirées du CSV. Les calculs BSJ maison (`verifie = non`) ne sont pas à citer tels quels : par exemple, les idées suicidaires, dont les non-réponses sont codées `False`, sont sous-estimées. Les résultats EnCLASS 2022 sur la santé mentale sont repris d'un résumé, pas du PDF.
- **Non trouvé** : temps d'écran publié par l'Arcom pour les 11-17 ans (le volet quantitatif 2025 n'a pas été lu), données écrans EnCLASS 2022, mortalité par suicide en NC.

## 5. Sources et extractions

| Source | Date d'accès | Fichier |
|---|---|---|
| API ODD de l'ONU, `Indicator/Data` (21 indicateurs, 20 zones) et `Goal/Data` | 2026-11-08 | `onu_sdg_extrait.csv`, `onu_sdg_disponibilite.csv` |
| API UNESCO-ISU, `PER.BULLIED.2` (ODD 4.a.2), publication de février 2026 | 2026-11-08 | `unesco_4a2_harcelement.csv` |
| Rapport et microdonnées BSJ 2025, ASS-NC, Licence Ouverte v2.0 | 2026-11-08 | `comparateurs_externes.csv` |
| EnCLASS, ESCAPAD, DEPP, GSHS | rapport v0.3.0 | `reports/Comparaisons BDMC outre mer et régions.md` |
| EnCLASS 2022 santé mentale, OMS Europe HBSC 2022 | 2026-11-08 | `comparateurs_externes.csv` |
