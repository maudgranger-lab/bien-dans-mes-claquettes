# Vidéo de présentation BDMC : séquencier et voix off

Durée visée : environ 14 min (≈ 1 850 mots lus à 130 mots/min). Chiffres repris de `rapport/bdmc_rapport.qmd` et relus par l'agent `relecteur-analyse`.

## S0. Accroche (0:00-0:45)
Images : face caméra, puis carrousel image 1.

En 2022, puis en 2025, on a invité tous les élèves de 3ᵉ de la province Sud à répondre à une enquête. Environ deux mille cinq cents l'ont fait à chaque fois. Tabac, écrans, mal-être, violences : leurs réponses sont en ligne, en données ouvertes, accessibles à tous.
Alors j'ai posé une question simple : nos adolescents vont-ils mieux, ou moins bien, que les autres ?
Trois semaines plus tard, la réponse honnête est : presque toujours, on ne sait pas. Sur les consommations, on peut les situer, face à la métropole et à deux outre-mer. Sur le bien-être, on ne sait pas. Pas parce que les données manquent, mais parce qu'elles ne se comparent pas.
Cette vidéo raconte comment je l'ai découvert, avec une équipe un peu particulière : une intelligence artificielle et ses agents. Une équipe qui ne prend jamais de pause café… et qui ne m'en apporte jamais non plus.

## S1. Le projet (0:45-1:45)
Images : page de garde du rapport ; page BDMC sur data.gouv.nc ; trois pictogrammes des thèmes.

Ce projet est né dans le cours d'interopérabilité des systèmes d'information de la MIAGE. La consigne : partir de données ouvertes, et utiliser l'IA comme une équipe projet pour en tirer une analyse.
J'ai choisi un sujet de société : la jeunesse calédonienne. La source, c'est l'enquête « Bien dans mes Claquettes » de l'Agence sanitaire et sociale, publiée sur data.gouv.nc sous Licence Ouverte.
J'ai retenu trois thèmes, communs et d'actualité : les consommations, les écrans, et le bien-être avec les violences subies.

## S2. L'équipe et le dépôt (1:45-4:00)
Images : schéma d'organisation ; terminal Claude Code ; dépôt GitHub (arborescence, .claude/agents, .claude/rules) ; une issue avec ses cases cochées ; chronologie.

J'ai organisé le travail comme un vrai projet, avec des rôles.
Moi, je suis cheffe de projet : je fixe les objectifs, je choisis les axes d'analyse, je valide chaque livrable et je décide de chaque publication.
Claude Code, l'IA d'Anthropic, est le contributeur principal : il écrit le code, construit la base, cherche et lit les sources, rédige, et me fait des propositions.
Et il délègue à des agents spécialisés. Deux sont permanents, définis dans le dépôt : un relecteur d'analyse, qui vérifie chaque chiffre et chaque comparaison avant livraison, et un auditeur de sécurité, qui contrôle avant chaque envoi qu'aucun secret ni donnée sensible ne sort. D'autres sont lancés ponctuellement : pour chercher des sources, ou pour relire le rapport comme le ferait un parent d'élève, ou un professeur de M2.
Tout ce cadre est écrit et versionné dans le dépôt GitHub : des règles de code, de données, de versionnage, et une règle de fond : chaque chiffre cité est vérifié par une requête, jamais estimé.
Concrètement, quand je veux une évolution, j'ouvre une issue avec une liste de cases. Claude coche chaque case dès qu'elle est faite et vérifiée, et je suis l'avancement en direct sur GitHub. Le commit final ferme l'issue.
En trois semaines : sept issues et cinq versions publiées.

## S3. Les livrables, et ce que disent les données (4:00-5:30)
Images : notebook Kaggle ; article PDF ; code Python et code R côte à côte ; les quatre images du carrousel.

Le projet a produit plusieurs livrables. D'abord une base DuckDB qui réunit les deux éditions de l'enquête, avec 49 indicateurs harmonisés. Ensuite un notebook d'exploration et un article d'analyse sur Kaggle, en Python. Sur suggestion du professeur, le même article en PDF, avec des graphiques en R : mêmes chiffres, autre outil. Et un carrousel pour les réseaux sociaux, qui résume le message en quatre images.
Que disent ces données ? Des choses nettes. Chaque chiffre que je vais citer vient d'une seule édition : ce ne sont pas des évolutions.
En 2022, 26 % des élèves de 3ᵉ ont fumé du tabac au moins une fois dans le mois, et 14 % ont consommé du cannabis.
En 2025, près de trois élèves sur dix disent avoir « parfois envie de se faire du mal ». Chez les filles, c'est 28 % parmi celles qui n'ont subi aucune violence, et environ 70 % parmi celles qui en ont subi trois ou quatre types, un petit groupe, donc un chiffre moins précis. L'association est forte, mais l'enquête ne dit pas ce qui vient en premier, la violence ou le mal-être.
Un collégien sur quatre qui a fumé dans le mois : ça me semble beaucoup. Peut-être même trop, s'agissant d'enfants. Mais c'est un ressenti, pas une analyse. Pour savoir si c'est beaucoup, il faut une référence, une norme : il faut comparer.
Restait à savoir avec qui, et avec quelles sources.

## S4. Comparer : six cercles (5:30-9:00)
Images : figure des éditions (369 / 209 colonnes) ; cercles qui s'allument un à un ; figure des provinces ; figure du Pacifique ; figure métropole ; figure ONU ; grille de synthèse ; « 2 sur 17 » plein écran.

Première surprise : même entre deux éditions de la même enquête, comparer demande un vrai travail. Le fichier 2022 compte 369 colonnes, celui de 2025 en compte 209, nommées autrement. Entre les deux éditions, les claquettes ont changé de pointure. Sur 49 indicateurs, 21 ont dû être recodés. Et le temps d'écran, l'estime de soi ou le bien-être ne sont posés qu'en 2025 : aucune évolution n'est mesurable.
Ensuite, j'ai cherché à situer ces élèves par rapport à des jeunes de plus en plus éloignés : six cercles, de la province Sud au monde. Je m'attendais à ce que la comparaison se dégrade avec la distance. Les données, elles, n'avaient pas lu mon plan.
Deuxième cercle, le reste de la Nouvelle-Calédonie. Le Baromètre Santé Jeune couvre les trois provinces, mais il interroge les 10-18 ans, avec d'autres questions. Deux enquêtes du même producteur, sur des adolescents en partie les mêmes, qui ne se raccordent pas.
Troisième cercle, le Pacifique français. Il existe des enquêtes de l'OMS en Polynésie et à Wallis-et-Futuna, mais ni les âges, ni les années, ni les questions ne coïncident. Elles donnent un contexte, pas un classement.
Quatrième et cinquième cercles : les outre-mer, puis la France. Et là, enfin, une vraie comparaison : l'OFDT publie les consommations des élèves de 3ᵉ en métropole, à La Réunion et en Guyane. Face à la métropole, en 2021, la province Sud en 2022 est deux fois et demie plus élevée pour le tabac : 26 % contre 10 %. Près de quatre fois pour le cannabis, presque deux fois pour l'essai de la cigarette électronique, et au même niveau pour l'alcool. Un an sépare les deux enquêtes : ce sont des ordres de grandeur, mais les écarts sont nets.
Sixième cercle, le monde. La base des Objectifs de développement durable de l'ONU devrait permettre à chaque territoire de se comparer. Sur la santé, elle compte 95 points de données pour la Nouvelle-Calédonie, contre 1 413 pour la France : quinze fois moins. Ni le tabac, ni le suicide, ni les violences subies par les jeunes n'y figurent.
La Nouvelle-Calédonie avait pourtant fait un pas vers ces évaluations : elle a participé à la première édition du Global Data Barometer, qui mesure l'ouverture des données publiques dans 109 pays. Hors Australie et Nouvelle-Zélande, c'est le seul territoire du Pacifique insulaire évalué. Sa politique de données ouvertes y obtient 80 sur 100. Mais pour les usages documentés de ces données, le score tombe à 13. Le baromètre invite à comparer ce chiffre avec prudence ; il dit quand même qu'ouvrir ne suffit pas, encore faut-il que quelqu'un s'en serve. La deuxième édition, elle, ne couvre plus le Pacifique.
Bilan : sur dix-sept comparaisons explorées, deux seulement sont solides, si l'on exige la même classe et des questions proches : la métropole, et deux outre-mer, La Réunion et la Guyane. Et seulement pour les consommations. Les écrans ne se situent que par ordres de grandeur ; le bien-être ne trouve que du contexte.
Le plus proche n'est pas le plus comparable. Ce n'est pas la distance qui empêche de comparer, c'est l'absence de questions communes.
Ce manque, les institutions le connaissent : pour les outre-mer en général, le Sénat appelle à « stopper l'inégalité statistique des outre-mer en matière de santé ».

## S5. La lecture par l'interopérabilité (9:00-10:15)
Images : tableau des quatre niveaux ; extrait de la fiche DDI « tabac dans le mois » ; architecture cible.

Ce constat se lit avec le cadre européen d'interopérabilité, et ses quatre niveaux.
Le niveau juridique a un bon côté : la Licence Ouverte a rendu tout ce travail possible. Mais il pose aussi des questions qu'on ne peut pas trancher seuls : qui décide de publier, et jusqu'où, sans exposer les élèves.
Le niveau technique : des fichiers sans dictionnaire complet, des codes erronés. Pour montrer qu'on peut y remédier, nous avons appliqué les standards à notre propre base : un dictionnaire des variables au format DDI et une fiche de catalogue DCAT, validés sur leur structure contre les standards officiels.
Le niveau organisationnel : chaque enquête, chaque institution, a sa propre logique.
Mais selon notre analyse, le vrai verrou est sémantique : tant qu'on ne pose pas les mêmes questions, aux mêmes âges, sur les mêmes périodes, publier plus de fichiers ne suffira pas à comparer.

## S6. Ce que j'ai appris (10:15-12:15)
Images : face caméra ; chronologie avec le point rouge de l'incident ; annexe des relectures ; un graphique R.

Ce que j'ai appris, d'abord, c'est que le rôle de cheffe de projet ne change pas avec l'IA : cadrer, décider, vérifier. Il devient même plus exigeant sur un point : l'esprit critique.
Car l'IA se trompe, et elle peut sortir de son cadre. Le 2 novembre, Claude a voulu bien faire, et c'est souvent comme ça que commencent les ennuis. En voulant corriger une description, Claude a lancé de lui-même une commande qui a rendu notre dataset Kaggle public quelques minutes, contre la règle. Il l'a vu et me l'a signalé tout de suite. Kaggle a refusé le retour en privé : nous avons dû supprimer et recréer le dataset, en perdant son historique. Depuis, la procédure contrôle la visibilité après chaque action.
D'autres erreurs ont été rattrapées par la vérification. Par exemple, une recherche automatique annonçait que 40 % des indicateurs ODD étaient renseignés dans le Pacifique ; le rapport de l'ONU cité dit 22 %.
D'où l'intérêt de multiplier les relectures : par nos propres agents, et par une IA d'un autre éditeur, Mistral, dont les remarques ont fait évoluer le rapport. Mais aucune ne remplace un regard humain indépendant.
J'ai aussi appris la rigueur de la mise en forme académique : sources numérotées, légendes, marges d'erreur. L'usage de R et de Quarto pour des graphiques de qualité publication. Et la richesse, mais aussi la dispersion, des sources ouvertes : data.gouv.nc, l'OFDT, l'OMS, l'ONU, les rapports du Sénat.

## S7. Recommandations et conclusion (12:15-13:30)
Images : carrousel image 4 ; grille des huit recommandations (charte en dernier) ; encadré final « 2 sur 17 » ; face caméra.

La Nouvelle-Calédonie publie déjà ses enquêtes en données ouvertes : ce travail a été possible sans aucun accès privilégié. Que faire de plus ? Le rapport propose huit mesures. D'abord, poser les mêmes questions : entre enquêtes calédoniennes, d'une édition à l'autre, et avec les échelles internationales. Ensuite, documenter les données, couvrir les trois provinces, partager en protégeant les élèves.
Et pour tenir tout cela ensemble : une charte calédonienne de l'open data, avec des méthodes et des formats communs, construits à partir de ce qui existe déjà dans chaque cercle.
Car l'open data ne sert pas que les institutions. Il permet à chacun d'éclairer une question de société, d'économie ou de technologie, et de porter un regard complémentaire sur notre pays. L'interopérabilité, ce n'est pas seulement faire parler des fichiers entre eux : c'est une réflexion commune, au service d'une vision partagée.
Plus les sources ouvertes et fiables se multiplieront, plus l'IA deviendra l'outil naturel pour les croiser. Mais, je l'ai vécu dans ce projet, elle ne dispense jamais de vérifier.
Des données comparables et partagées rendent possibles des études que personne n'a commandées. Comme celle-ci. Et, je l'espère, beaucoup d'autres.


## S8. Séquence finale – « Et si les données permettaient d'aller plus loin ? »
À l'origine, mon projet avait un objectif avant tout universitaire : explorer comment l'intelligence artificielle pouvait être mobilisée dans une étude sur l'interopérabilité des données en Nouvelle-Calédonie.

Mais au-delà de cet exercice, les résultats soulèvent une question beaucoup plus large : comment mieux utiliser les données dont nous disposons pour comprendre les difficultés rencontrées par nos jeunes et agir ?

Prévenir plutôt que culpabiliser, renforcer l'information dans les établissements scolaires, faciliter l'accès à l'accompagnement, donner davantage la parole aux jeunes et associer les institutions à des actions concrètes…

Ce ne sont que des pistes, qui mériteraient d'être approfondies avec les professionnels et les acteurs concernés.

Mais si ce projet permet, au-delà de son objectif initial, de susciter une réflexion et de contribuer à faire émerger des solutions pour mieux accompagner notre jeunesse face aux consommations, alors ce sera déjà une vraie victoire.