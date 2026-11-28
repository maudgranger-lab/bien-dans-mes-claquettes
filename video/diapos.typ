// Diapositives 16:9 de la vidéo de présentation, une par temps fort de la voix off (script_voix_off.md).
// Les figures viennent du rapport : cd rapport && pixi run quarto render bdmc_rapport.qmd -M keep-typ:true,
// puis copie de rapport/bdmc_rapport_files/figure-typst/*.png dans video/figures/.
// Compilation (depuis rapport/, où pixi est installé) :
//   pixi run quarto typst compile ../video/diapos.typ "../video/diapos/diapo-{p}.png" --ppi 144   (1920 x 1080)
//   pixi run quarto typst compile ../video/diapos.typ ../video/diapos.pdf
// Les captures d'écran (GitHub, issue, terminal, Kaggle) s'enregistrent à part, au montage.

#let ink = rgb("#0b0b0b")
#let ink2 = rgb("#52514e")
#let muted = rgb("#898781")
#let orange = rgb("#eb6834")
#let orange-texte = rgb("#c4501f")
#let bleu = rgb("#2a78d6")
#let bleu-texte = rgb("#1f5fb0")
#let peche = rgb("#fbe3d6")
#let ciel = rgb("#dfe8f4")
#let gris = rgb("#f3f2ee")
#let fond = rgb("#fcfcfb")

#set page(width: 33.867cm, height: 19.05cm, margin: 0pt, fill: fond)
#set text(font: "Segoe UI", lang: "fr", fill: ink, size: 20pt)
#set par(leading: 0.6em)

#let barre = [#box(width: 2.6cm, height: 6pt, fill: orange)#box(width: 1.3cm, height: 6pt, fill: bleu)]

// Apparition progressive pour le montage : --input etape=k n'affiche que les éléments d'étape ≤ k
// (les autres gardent leur place, invisibles). Sans paramètre, tout est affiché.
#let etape = int(sys.inputs.at("etape", default: "99"))
#let montre(k, corps) = if etape >= k { corps } else { hide(corps) }

// Diapositive standard : bandeau, titre, contenu, pied avec la séquence.
#let diapo(sequence, titre, corps) = {
  place(top + left, dx: 1.6cm, dy: 0.8cm, block(width: 30.6cm)[
    #barre
    #v(0.3cm)
    #text(size: 34pt, weight: "bold")[#titre]
  ])
  place(top + left, dx: 1.6cm, dy: 4.7cm, block(width: 30.6cm, height: 12.8cm, corps))
  place(bottom + left, dx: 1.6cm, dy: -0.7cm, text(size: 12pt, fill: muted)[#sequence])
  place(bottom + right, dx: -1.6cm, dy: -0.7cm, text(size: 12pt, fill: muted)[Bien dans mes Claquettes · données ouvertes])
  pagebreak(weak: true)
}

#let carte(chiffre, quoi, fond: peche, teinte: orange-texte, largeur: 6.9cm, hauteur: 4cm) = box(
  width: largeur, height: hauteur, inset: (x: 12pt, top: 16pt, bottom: 10pt), radius: 6pt, fill: fond)[
  #align(center + top)[#text(size: 36pt, weight: "bold", fill: teinte)[#chiffre] \ #text(size: 16pt, fill: ink2)[#quoi]]]

#let encart(corps, fond: peche) = block(width: 100%, inset: (x: 18pt, y: 14pt), radius: 6pt, fill: fond, corps)

// ---------- S0 · Accroche ----------
#place(top + left, block(width: 100%, height: 19.05cm, clip: true)[
  #place(top + right, dx: 0cm, dy: -1.5cm, image("figures/couverture.svg", height: 22cm))
])
#place(top + left, dx: 1.6cm, dy: 3.7cm, block(width: 18cm)[
  #text(size: 15pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[DONNÉES OUVERTES · NOUVELLE-CALÉDONIE]
  #v(0.3cm)
  #text(size: 46pt, weight: "bold")[Des données ouvertes, mais parcellaires]
  #v(0.5cm)
  #text(size: 22pt, fill: ink2)[Nos adolescents vont-ils mieux, ou moins bien, que les autres ?]
  #v(0.6cm)
  #text(size: 14pt, fill: muted)[Maud Granger, cheffe de projet, avec Claude Code (Anthropic) \ Master MIAGE · Interopérabilité des systèmes d'information · 2026]
])
#pagebreak()

// ---------- S1 · Le projet ----------
#diapo([S1 · Le projet], [Un exercice de cours, une question de société])[
  #grid(columns: (1fr, 1fr), column-gutter: 1.2cm,
    [
      #montre(1)[
      #text(size: 17pt, weight: "bold", fill: orange-texte)[LA CONSIGNE]
      #v(0.2cm)
      Partir de données ouvertes et utiliser l'IA comme une équipe projet pour en tirer une analyse.]
      #v(0.8cm)
      #montre(2)[
      #text(size: 17pt, weight: "bold", fill: orange-texte)[LA SOURCE]
      #v(0.2cm)
      L'enquête « Bien dans mes Claquettes » de l'Agence sanitaire et sociale (ASS-NC) : les élèves de 3ᵉ de la
      Province Sud, en 2022 et en 2025. Publiée sur data.gouv.nc, sous Licence Ouverte v2.0.]
    ],
    [
      #montre(3)[#text(size: 17pt, weight: "bold", fill: orange-texte)[TROIS THÈMES]]
      #v(0.3cm)
      #let theme(t) = block(width: 100%, inset: 16pt, radius: 6pt, fill: ciel)[#text(size: 22pt, weight: "bold", fill: bleu-texte)[#t]]
      #montre(3, theme[Les consommations])
      #montre(4, theme[Les écrans])
      #montre(5, theme[Le bien-être et les violences subies])
    ])
]

// ---------- S2 · L'équipe ----------
#diapo([S2 · L'équipe et le dépôt], [Une équipe humaine et IA])[
  #align(center)[#image("figures/fig-organisation-1.png", height: 12.4cm)]
]

#diapo([S2 · L'équipe et le dépôt], [Un cadre écrit, versionné, vérifiable])[
  #montre(1, grid(columns: (1fr, 1fr), column-gutter: 1.2cm, row-gutter: 0.5cm,
    encart(fond: gris)[#text(weight: "bold")[Des règles] \ #text(size: 17pt, fill: ink2)[code, données, versionnage, contrôles avant livraison, suivi des issues]],
    encart(fond: gris)[#text(weight: "bold")[Deux agents permanents] \ #text(size: 17pt, fill: ink2)[un relecteur d'analyse avant chaque livraison, un auditeur de sécurité avant chaque envoi]],
    encart(fond: gris)[#text(weight: "bold")[Des issues GitHub] \ #text(size: 17pt, fill: ink2)[une liste de cases, cochées au fil de l'eau ; le commit final ferme l'issue]],
    encart(fond: gris)[#text(weight: "bold")[Deux procédures automatisées] \ #text(size: 17pt, fill: ink2)[publication sur Kaggle, publication d'une version]],
  ))
  #v(0.7cm)
  #montre(2, encart[#text(size: 24pt, weight: "bold", fill: orange-texte)[Chaque chiffre cité est vérifié par une requête, jamais estimé.]])
]

#diapo([S2 · L'équipe et le dépôt], [Trois semaines, sept issues, cinq versions])[
  #align(center)[#image("figures/fig-chronologie-1.png", width: 30cm)]
]

// ---------- S3 · Livrables et données ----------
#diapo([S3 · Les livrables], [Quatre livrables, les mêmes chiffres])[
  #let livrable(titre, outil, detail) = box(width: 7.05cm, height: 9.5cm, inset: 16pt, radius: 6pt, fill: gris)[
    #text(size: 14pt, weight: "bold", fill: orange-texte)[#upper(outil)] \
    #v(0.1cm)
    #text(size: 22pt, weight: "bold")[#titre] \
    #v(0.2cm)
    #text(size: 16pt, fill: ink2)[#detail]]
  #grid(columns: 4, column-gutter: 0.8cm,
    livrable([Une base de données], [DuckDB · SQL], [les deux éditions réunies, 49 indicateurs harmonisés]),
    livrable([Un notebook et un article], [Kaggle · Python], [exploration et analyse, publiées en privé]),
    livrable([Un rapport PDF], [R · Quarto], [le même article, graphiques en R, sur suggestion du professeur]),
    livrable([Un carrousel], [réseaux sociaux], [le message en quatre images]),
  )
]

#diapo([S3 · Ce que disent les données], [Des chiffres nets… mais isolés])[
  #grid(columns: 4, column-gutter: 0.6cm,
    montre(1, carte([26 %], [ont fumé du tabac dans le mois (2022)], largeur: 7.2cm, hauteur: 4.4cm)),
    montre(2, carte([14 %], [ont consommé du cannabis dans le mois (2022)], largeur: 7.2cm, hauteur: 4.4cm)),
    montre(3, carte([24 %], [6 h d'écran ou plus un jour de cours (2025)], largeur: 7.2cm, hauteur: 4.4cm,
                    fond: rgb("#e2f1e9"), teinte: rgb("#1d7a4f"))),
    montre(4, carte([29 %], [ont « parfois envie de se faire du mal » (2025)], largeur: 7.2cm, hauteur: 4.4cm, fond: ciel, teinte: bleu-texte)),
  )
  #v(0.5cm)
  #montre(5)[#text(size: 18pt, fill: ink2)[Chez les filles, « envie de se faire du mal » : 28 % sans violence subie, environ 70 % avec 3 ou 4 types de
  violences (petit groupe). Une association forte : l'enquête ne dit pas ce qui vient en premier.]]
  #v(0.6cm)
  #montre(6)[#align(center)[#text(size: 40pt, weight: "bold", fill: orange-texte)[Un fumeur sur quatre : est-ce beaucoup ?]]]
]

// ---------- S4 · Six cercles ----------
#diapo([S4 · Comparer], [Les claquettes ont changé de pointure])[
  #align(center)[#image("figures/fig-editions-1.png", width: 29cm)]
  #v(0.4cm)
  #text(size: 18pt, fill: ink2)[Temps d'écran, estime de soi, bien-être : posés en 2025 seulement. Aucune évolution mesurable.]
]

#diapo([S4 · Comparer], [Six cercles, de la Province Sud au monde])[
  #align(center)[#image("figures/fig-cercles-1.png", height: 11.5cm)]
  #align(center)[#text(size: 20pt, fill: ink2, style: "italic")[« Je m'attendais à ce que la comparaison se dégrade avec la distance. »]]
]

#diapo([S4 · Cercle 2 · Nouvelle-Calédonie], [Trois provinces couvertes, mais d'autres questions])[
  #align(center)[#image("figures/fig-provinces-1.png", width: 28cm)]
  #v(0.4cm)
  #text(size: 18pt, fill: ink2)[10-18 ans au lieu de la 3ᵉ, temps libre seulement pour les écrans : deux enquêtes du même producteur qui ne se
  raccordent pas.]
]

#diapo([S4 · Cercle 3 · Pacifique français], [Un contexte, pas un classement])[
  #align(center)[#image("figures/fig-pacifique-1.png", width: 28cm)]
  #v(0.4cm)
  #text(size: 18pt, fill: ink2)[Enquêtes de l'OMS en Polynésie et à Wallis-et-Futuna : ni les mêmes âges, ni les mêmes années, ni les mêmes
  questions.]
]

#diapo([S4 · Cercles 4 et 5 · Outre-mer et France], [Enfin une vraie comparaison : la 3ᵉ face à la métropole])[
  #align(center)[#image("figures/fig-metropole-1.png", width: 21cm)]
  #v(0.3cm)
  #align(center)[#grid(columns: 4, column-gutter: 0.6cm,
    montre(1, carte([× 2,6], [tabac], hauteur: 3.2cm)), montre(2, carte([× 3,7], [cannabis], hauteur: 3.2cm)),
    montre(3, carte([× 1,8], [cigarette électronique], hauteur: 3.2cm)), montre(4, carte(fond: rgb("#ecebe6"), teinte: ink2, hauteur: 3.2cm)[=][alcool]))]
  #v(0.2cm)
  #montre(5)[#text(size: 13pt, fill: muted)[Province Sud 2022, métropole 2021 (OFDT, EnCLASS) ; La Réunion et la Guyane aussi comparables. Un an d'écart : des ordres de grandeur.]]
]

#diapo([S4 · Cercle 6 · Le monde], [Que voient les Nations unies de nos adolescents ?])[
  #grid(columns: (1.35fr, 1fr), column-gutter: 1cm,
    [#image("figures/fig-onu-1.png", width: 100%)
     #montre(1)[#text(size: 17pt, fill: ink2)[Santé : 95 points de données pour la Nouvelle-Calédonie, 1 413 pour la France. Ni tabac, ni suicide, ni
     violences subies. Et aucun indicateur ODD ne porte sur les écrans.]]],
    montre(2, encart(fond: ciel)[
      #text(size: 15pt, weight: "bold", fill: bleu-texte)[GLOBAL DATA BAROMETER · 1ʳᵉ ÉDITION]
      #v(0.2cm)
      #text(size: 17pt)[La Nouvelle-Calédonie y participe : seul territoire du Pacifique insulaire évalué, hors Australie et
      Nouvelle-Zélande.]
      #v(0.3cm)
      #grid(columns: 2, column-gutter: 0.4cm,
        montre(3, carte([80], [politique de données ouvertes], largeur: 5.2cm, hauteur: 4.4cm, fond: white)),
        montre(4, carte([13], [usages documentés], largeur: 5.2cm, hauteur: 4.4cm, fond: white)))
      #v(0.2cm)
      #montre(4)[#text(size: 14pt, fill: ink2)[Score sur 100. La 2ᵉ édition ne couvre plus le Pacifique.]]
    ]))
]

#diapo([S4 · Bilan], [Le plus proche n'est pas le plus comparable])[
  #grid(columns: (1fr, 1.25fr), column-gutter: 1cm, align: horizon,
    [
      #text(size: 110pt, weight: "bold", fill: orange)[2] #text(size: 44pt, weight: "bold")[sur 17]
      #v(0.2cm)
      #text(size: 20pt, fill: ink2)[comparaisons solides (même classe, questions proches) : la métropole, La Réunion et la Guyane,
      pour les seules consommations.]
      #v(0.6cm)
      #text(size: 22pt, weight: "bold", fill: orange-texte)[Ce n'est pas la distance qui empêche de comparer, c'est l'absence de questions communes.]
    ],
    image("figures/fig-synthese-1.png", width: 100%))
]

// ---------- S5 · Interopérabilité ----------
#diapo([S5 · Interopérabilité], [Quatre niveaux, un verrou d'abord sémantique])[
  #let niveau(nom, teinte, texte) = block(width: 100%, inset: (x: 16pt, y: 12pt), radius: 6pt, fill: gris,
    stroke: (left: 5pt + teinte))[#text(size: 20pt, weight: "bold", fill: teinte)[#nom] #h(0.4cm) #text(size: 18pt, fill: ink2)[#texte]]
  // dans l'ordre de la voix off
  #montre(1, niveau([Juridique], orange-texte, [la Licence Ouverte a rendu ce travail possible ; reste à décider qui publie, et jusqu'où]))
  #montre(2, niveau([Technique], rgb("#1baf7a"), [pas de dictionnaire complet ; nous avons produit un dictionnaire DDI et une fiche DCAT, validés sur leur structure]))
  #montre(3, niveau([Organisationnel], rgb("#6250d6"), [chaque enquête, chaque institution a sa propre logique]))
  #montre(4, niveau([Sémantique], bleu, [les mêmes questions, aux mêmes âges, sur les mêmes périodes : sans cela, publier plus ne suffit pas]))
]

#diapo([S5 · Interopérabilité], [Une architecture cible])[
  #align(center)[#image("figures/fig-architecture-1.png", height: 12.4cm)]
]

// ---------- S6 · Ce que j'ai appris ----------
#diapo([S6 · Ce que j'ai appris], [L'IA propose, la cheffe de projet décide])[
  #grid(columns: (1fr, 1fr), column-gutter: 1.2cm, row-gutter: 0.6cm,
    montre(1, encart(fond: rgb("#fde4e3"))[#text(weight: "bold")[2 novembre : un incident] \ #text(size: 17pt, fill: ink2)[une commande lancée par l'IA rend le dataset Kaggle public quelques minutes ; supprimé, recréé en privé, procédure renforcée]]),
    montre(2, encart(fond: gris)[#text(weight: "bold")[Des erreurs rattrapées] \ #text(size: 17pt, fill: ink2)[« 40 % » d'indicateurs ODD renseignés dans le Pacifique selon une recherche automatique ; 22 % selon la source]]),
    montre(3, encart(fond: gris)[#text(weight: "bold")[Des relectures croisées] \ #text(size: 17pt, fill: ink2)[nos agents, puis Mistral, une IA d'un autre éditeur ; aucune ne remplace un regard humain]]),
    montre(4, encart(fond: gris)[#text(weight: "bold")[Des savoir-faire] \ #text(size: 17pt, fill: ink2)[mise en forme académique, R et Quarto, la carte des sources ouvertes]]),
  )
  #v(0.6cm)
  #montre(5)[#align(center)[#text(size: 26pt, weight: "bold", fill: orange-texte)[La confiance vient de la traçabilité.]]]
]

// ---------- S7 · Recommandations et conclusion ----------
#diapo([S7 · Recommandations], [Huit mesures pour des données qui se comparent])[
  #let reco(n, t) = block(width: 100%, inset: (y: 5pt))[
    #grid(columns: (1.1cm, 1fr), column-gutter: 0.3cm, align: (center + horizon, left + horizon),
      circle(radius: 0.45cm, fill: if n == 8 { bleu } else { orange })[#align(center + horizon)[#text(size: 15pt, weight: "bold", fill: white)[#n]]],
      text(size: 18pt, weight: if n == 8 { "bold" } else { "regular" })[#t])]
  #grid(columns: (1fr, 1fr), column-gutter: 1cm,
    [
      #montre(1, reco(1)[Un tronc commun de questions, aligné sur les échelles internationales])
      #montre(1, reco(2)[Les mêmes questions d'une édition à l'autre])
      #montre(2, reco(3)[Un dictionnaire des variables avec chaque fichier])
      #montre(2, reco(4)[Des microdonnées qui reproduisent les chiffres publiés])
    ],
    [
      #montre(3, reco(5)[La même enquête dans les trois provinces])
      #montre(4, reco(6)[Rejoindre les dispositifs régionaux et nationaux])
      #montre(4, reco(7)[Un partage responsable : anonymiser, regrouper])
      #montre(5, reco(8)[Une charte calédonienne de l'open data])
    ])
]

#diapo([S7 · Conclusion], [L'interopérabilité, une vision partagée])[
  // dans l'ordre de la voix off
  #montre(1)[#text(size: 21pt)[L'open data ne sert pas que les institutions : il permet à chacun d'éclairer une question de société,
  d'économie ou de technologie, et de porter un regard complémentaire sur notre pays.]]
  #v(0.4cm)
  #montre(2)[#text(size: 21pt)[L'interopérabilité n'est pas qu'une affaire de fichiers : c'est une réflexion commune.]]
  #v(0.4cm)
  #montre(3)[#text(size: 21pt)[Plus les sources ouvertes et fiables se multiplieront, plus l'IA deviendra l'outil naturel pour les
  croiser. #text(weight: "bold")[Elle ne dispense jamais de vérifier.]]]
  #v(0.6cm)
  #montre(4, encart[#text(size: 25pt, weight: "bold", fill: orange-texte)[Des données comparables et partagées rendent possibles des études que personne n'a commandées.]])
]
