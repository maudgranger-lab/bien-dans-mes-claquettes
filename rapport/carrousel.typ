// Carrousel de 4 images carrées (1080 x 1080 px avec --ppi 144) pour les réseaux sociaux. Public : institutions
// et public intéressé par les données ouvertes en Nouvelle-Calédonie. Le message clé figure dès l'image 1.
// Prérequis : pixi run Rscript carrousel.R (graphiques). Compilation :
//   pixi run quarto typst compile carrousel.typ "carrousel/carrousel-{p}.png" --ppi 144
// Chiffres repris du rapport d'exercice (bdmc_rapport.qmd).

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

// ---------- 1/4 : accroche et message clé ----------
#block(width: 100%, height: 6.3cm, clip: true)[#move(dy: -0.6cm, image("couverture.svg", width: 100%))]
#pad(x: 1.1cm, top: 0.05cm)[
  #text(size: 10.5pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[DONNÉES OUVERTES · NOUVELLE-CALÉDONIE]
  #v(0.05cm)
  #text(size: 31pt, weight: "bold")[Des données ouvertes, mais parcellaires]
  #v(0.1cm)
  #text(size: 13.5pt, fill: ink2)[Nous avons comparé les élèves de 3ᵉ de la province Sud (enquête « Bien dans mes
  Claquettes ») à d'autres jeunes : Calédonie, Pacifique, outre-mer, France, monde.]
  #v(0.3cm)
  #block(width: 100%, inset: (x: 14pt, y: 11pt), radius: 5pt, fill: rgb("#fbe3d6"))[
    #grid(columns: (auto, 1fr), column-gutter: 14pt, align: horizon,
      [#text(size: 44pt, weight: "bold", fill: orange)[2] #text(size: 21pt, weight: "bold")[sur 17]],
      [#text(size: 14pt, weight: "bold", fill: orange-texte)[comparaisons seulement sont solides] \
       #text(size: 11.5pt, fill: ink2)[(même classe, questions proches)] \
       #v(0.1cm)
       #text(size: 12pt, fill: ink)[Hors consommations, on ne sait pas si les élèves de 3ᵉ de la province Sud vont
       mieux ou moins bien qu'ailleurs.]])
  ]
]
#pied(1, [Maud Granger, avec l'IA Claude Code (Anthropic) · novembre 2026 · données : ASS-NC, data.gouv.nc])

#pagebreak()
// ---------- 2/4 : pourquoi ----------
#entete[Presque partout, la comparaison s'arrête]
#pad(x: 1.1cm, top: 0.1cm)[
  #text(size: 12pt, fill: ink2)[Six cercles, de la province Sud au monde. Trois thèmes : consommations, écrans,
  bien-être et violences.]
]
#v(0.1cm)
#align(center)[#image("carrousel/cercles.png", width: 13.6cm)]
#v(0.15cm)
#pad(x: 1.1cm)[
  #text(size: 13pt, weight: "bold")[D'une enquête à l'autre, rien ne coïncide :]
  #v(0.05cm)
  #let motif(quoi) = box(width: 5.35cm, height: 1.25cm, radius: 4pt, fill: rgb("#dfe8f4"))[
    #align(center + horizon)[#text(size: 14pt, weight: "bold", fill: rgb("#1f5fb0"))[#quoi]]]
  #grid(columns: 3, column-gutter: 0.3cm, motif[les questions], motif[les âges], motif[les années])
  #v(0.2cm)
  #text(size: 12pt, fill: ink2)[Seules la métropole et deux outre-mer (La Réunion, Guyane) se comparent vraiment, et seulement pour les consommations. Sur les écrans, on n'a que des ordres de grandeur ; sur le bien-être, aucune vraie comparaison.]
]
#pied(2, [Sources : enquêtes « Bien dans mes Claquettes » (BDMC) 2022 et 2025 (ASS-NC, data.gouv.nc, Licence Ouverte v2.0) ; OFDT ; Baromètre Santé Jeune 2025 ; OMS ; base ODD de l'ONU.])

#pagebreak()
// ---------- 3/4 : la preuve ----------
#entete[Quand on peut comparer : la 3ᵉ face à la métropole]
#place(top + right, dx: -1.1cm, dy: 1.15cm)[#text(size: 10.5pt, fill: muted)[l'une des 2 comparaisons solides]]
#pad(x: 1.1cm, top: 0.1cm)[
  #text(size: 14pt, fill: ink2)[#text(fill: orange-texte, weight: "bold")[● province Sud 2022] #h(0.5cm) #text(fill: ink2, weight: "bold")[● métropole 2021] #h(0.3cm) part des élèves de 3ᵉ]
]
#align(center)[#image("carrousel/metropole.png", width: 15.4cm)]
#pad(x: 1.1cm)[
  // Quatre étiquettes de même taille : hauteur fixe, chiffres alignés en haut.
  #let carte(chiffre, quoi, fond: rgb("#fbe3d6"), teinte: orange-texte) = box(width: 3.95cm, height: 2.45cm,
    inset: (x: 8pt, top: 12pt, bottom: 8pt), radius: 4pt, fill: fond)[
    #align(center + top)[#text(size: 24pt, weight: "bold", fill: teinte)[#chiffre] \ #text(size: 11pt, fill: ink2)[#quoi]]]
  #grid(columns: 4, column-gutter: 0.3cm,
    carte[× 2,6][tabac], carte[× 3,7][cannabis], carte[× 1,8][cigarette électronique],
    carte(fond: rgb("#ecebe6"), teinte: ink2)[=][alcool])
]
#pied(3, [Sources : BDMC 2022, 2 481 élèves (ASS-NC) ; Observatoire français des drogues (OFDT), EnCLASS 2021. Un an d'écart et marge d'environ 2 points : des ordres de grandeur.])

#pagebreak()
// ---------- 4/4 : l'appel ----------
#entete[Ce que les institutions peuvent faire]
#pad(x: 1.1cm, top: 0.3cm)[
  #let reco(n, titre, detail) = block(width: 100%, inset: (y: 7pt))[
    #grid(columns: (1.3cm, 1fr), column-gutter: 0.3cm, align: (center + horizon, left + horizon),
      circle(radius: 0.55cm, fill: orange)[#align(center + horizon)[#text(size: 18pt, weight: "bold", fill: white)[#n]]],
      [#text(size: 17pt, weight: "bold")[#titre] \ #text(size: 12.5pt, fill: ink2)[#detail]])
  ]
  #reco(1)[Poser les mêmes questions][entre enquêtes calédoniennes, d'une édition à l'autre, et avec les enquêtes nationales et régionales]
  #reco(2)[Publier le mode d'emploi des données][dictionnaire des variables, taux de participation, méthode de calcul ; #text(fill: rgb("#1b8f63"), weight: "semibold")[fait pour BDMC, aux normes internationales de description des données]]
  #reco(3)[Couvrir les trois provinces][la même enquête, ou l'ouverture des données qui existent déjà, pour savoir si la province Sud est dans la norme]
  #v(0.35cm)
  #block(width: 100%, inset: 10pt, radius: 4pt, fill: rgb("#f3f2ee"))[
    #grid(columns: (auto, auto, auto, auto, 1fr), column-gutter: 5pt, align: horizon,
      image("odd/odd_03.png", width: 1.5cm), image("odd/odd_04.png", width: 1.5cm),
      image("odd/odd_05.png", width: 1.5cm), image("odd/odd_16.png", width: 1.5cm),
      pad(left: 8pt)[#text(size: 11.5pt, fill: ink2)[Dans la base des Objectifs de développement durable de l'ONU, la santé compte #text(weight: "bold", fill: ink)[95 observations] pour la Nouvelle-Calédonie, contre #text(weight: "bold", fill: ink)[1~413] pour la France : 15 fois moins.]])
  ]
  #v(0.3cm)
  #text(size: 13pt, weight: "bold", fill: orange-texte)[Partager des données anonymisées et comparables rend possibles des études que personne n'a commandées.]
]
#pied(4, [Rapport « Des données ouvertes, mais parcellaires », Maud Granger, master MIAGE, 2026 : disponible sur demande. Icônes ODD : Nations unies.])
