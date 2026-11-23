// Carrousel de 4 images carrées (1080 x 1080 px avec --ppi 144) : réseaux sociaux et équipe pédagogique.
// Prérequis : pixi run Rscript carrousel.R (graphiques). Compilation :
//   pixi run quarto typst compile carrousel.typ "carrousel/carrousel-{p}.png" --ppi 144
// Chiffres repris du rapport d'exercice (bdmc_exercice.qmd).

#let ink = rgb("#0b0b0b")
#let ink2 = rgb("#52514e")
#let muted = rgb("#898781")
#let orange = rgb("#eb6834")
#let orange-texte = rgb("#c4501f")
#let bleu = rgb("#2a78d6")
#let fond = rgb("#fcfcfb")

#set page(width: 7.5in, height: 7.5in, margin: 0pt, fill: fond)
#set text(font: "Segoe UI", lang: "fr", fill: ink)
#set par(leading: 0.55em)

#let barre = [#box(width: 2.2cm, height: 5pt, fill: orange)#box(width: 1.1cm, height: 5pt, fill: bleu)]

#let pied(n, source) = place(bottom + left, dx: 1.1cm, dy: -0.8cm, block(width: 16.85cm)[
  #grid(columns: (1fr, auto), align: (left + bottom, right + bottom), column-gutter: 0.6cm,
    text(size: 9pt, fill: muted)[#source],
    text(size: 13pt, weight: "bold", fill: orange)[#n / 4 #if n < 4 [→]])
])

#let entete(titre) = [
  #v(1.1cm)
  #pad(x: 1.1cm)[
    #barre
    #v(0.35cm)
    #text(size: 23pt, weight: "bold", fill: ink)[#titre]
  ]
]

// ---------- 1/4 : accroche ----------
#image("couverture.svg", width: 100%)
#pad(x: 1.1cm, top: 0.6cm)[
  #text(size: 10.5pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[BIEN DANS MES CLAQUETTES · NOUVELLE-CALÉDONIE]
  #v(0.1cm)
  #text(size: 33pt, weight: "bold")[Des données ouvertes, mais parcellaires]
  #v(0.15cm)
  #text(size: 14pt, fill: ink2)[Peut-on comparer les ados de la province Sud à ceux d'ailleurs ? Presque jamais.]
]
#pied(1, [Maud Granger, MIAGE · avec Claude Code (Anthropic) et ses agents · novembre 2026])

#pagebreak()
// ---------- 2/4 : le constat ----------
#entete[Plus on s'éloigne, moins on peut comparer]
#pad(x: 1.1cm, top: 0.1cm)[
  #text(size: 12pt, fill: ink2)[Nous avons comparé les élèves de 3ᵉ de la province Sud à des jeunes de plus en plus
  éloignés, sur trois thèmes : consommations, écrans, bien-être et violences.]
]
#v(0.1cm)
#align(center)[#image("carrousel/cercles.png", width: 15.2cm)]
#v(0.05cm)
#align(center)[
  #text(size: 46pt, weight: "bold", fill: orange)[2] #h(0.15cm) #text(size: 24pt, weight: "bold", fill: ink)[sur 17]
  #v(-0.25cm)
  #block(width: 15cm)[#text(size: 12.5pt, fill: ink2)[comparaisons explorées sont vraiment solides. Ailleurs,
  questions, âges et années ne coïncident pas.]]
]
#pied(2, [Sources : enquêtes BDMC 2022 et 2025 (ASS-NC, data.gouv.nc, Licence Ouverte v2.0) ; OFDT ; Baromètre Santé Jeune 2025 ; OMS ; base ODD de l'ONU.])

#pagebreak()
// ---------- 3/4 : la preuve ----------
#entete[La seule comparaison solide : la 3ᵉ face à la métropole]
#pad(x: 1.1cm, top: 0.1cm)[
  #text(size: 14pt, fill: ink2)[#text(fill: orange-texte, weight: "bold")[● province Sud 2022] #h(0.5cm) #text(fill: ink2, weight: "bold")[● métropole 2021] #h(0.3cm) part des élèves de 3ᵉ]
]
#align(center)[#image("carrousel/metropole.png", width: 16.6cm)]
#pad(x: 1.1cm)[
  #let carte(chiffre, quoi) = box(width: 3.95cm, inset: 8pt, radius: 4pt, fill: rgb("#fbe3d6"))[
    #align(center)[#text(size: 24pt, weight: "bold", fill: orange-texte)[#chiffre] \ #text(size: 11pt, fill: ink2)[#quoi]]]
  #grid(columns: 4, column-gutter: 0.3cm,
    carte[× 2,6][tabac], carte[× 3,7][cannabis], carte[× 1,8][cigarette électronique],
    box(width: 3.95cm, inset: 8pt, radius: 4pt, fill: rgb("#ecebe6"))[#align(center)[#text(size: 24pt, weight: "bold", fill: ink2)[=] \ #text(size: 11pt, fill: ink2)[alcool]]])
]
#pied(3, [Sources : BDMC 2022, 2 481 élèves (ASS-NC) ; OFDT, EnCLASS 2021, tableau 3. Un an d'écart ; marge d'erreur d'environ 2 points.])

#pagebreak()
// ---------- 4/4 : l'appel ----------
#entete[Pour que ces données servent]
#pad(x: 1.1cm, top: 0.3cm)[
  #let reco(n, titre, detail) = block(width: 100%, inset: (y: 7pt))[
    #grid(columns: (1.3cm, 1fr), column-gutter: 0.3cm, align: (center + horizon, left + horizon),
      circle(radius: 0.55cm, fill: orange)[#align(center + horizon)[#text(size: 18pt, weight: "bold", fill: white)[#n]]],
      [#text(size: 17pt, weight: "bold")[#titre] \ #text(size: 12.5pt, fill: ink2)[#detail]])
  ]
  #reco(1)[Poser les mêmes questions][entre enquêtes calédoniennes, d'une édition à l'autre, et comme en France et dans le Pacifique]
  #reco(2)[Publier le mode d'emploi des données][dictionnaire des variables, taux de participation, pondérations ; #text(fill: rgb("#1b8f63"), weight: "semibold")[fait pour BDMC : dictionnaire DDI et fiche DCAT, validés]]
  #reco(3)[Couvrir les trois provinces][pour savoir si la province Sud est dans la norme]
  #v(0.35cm)
  #block(width: 100%, inset: 10pt, radius: 4pt, fill: rgb("#f3f2ee"))[
    #grid(columns: (auto, auto, auto, auto, 1fr), column-gutter: 5pt, align: horizon,
      image("odd/odd_03.png", width: 1.5cm), image("odd/odd_04.png", width: 1.5cm),
      image("odd/odd_05.png", width: 1.5cm), image("odd/odd_16.png", width: 1.5cm),
      pad(left: 8pt)[#text(size: 11.5pt, fill: ink2)[Dans la base ODD de l'ONU, la santé compte #text(weight: "bold", fill: ink)[95 observations] pour la Nouvelle-Calédonie, contre #text(weight: "bold", fill: ink)[1~413] pour la France.]])
  ]
  #v(0.3cm)
  #text(size: 13pt, weight: "bold", fill: orange-texte)[Partager des données anonymisées et comparables rend possibles des études que personne n'a commandées.]
]
#pied(4, [Rapport « Des données ouvertes, mais parcellaires », Maud Granger, MIAGE, 2026 : disponible sur demande. Icônes ODD : Nations unies.])
