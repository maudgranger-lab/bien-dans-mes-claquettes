// Gabarit local qui remplace typst-show.typ de Quarto (template-partials dans bdmc_rapport.qmd).
// Il ajoute une page de titre (visuel couverture.svg, titre, sous-titre, autrice, date) avant le rapport ;
// le bloc de titre de Quarto n'est plus affiché, le sommaire passe en page 2.
#set document(title: [$title$], author: "$for(by-author)$$it.name.literal$$sep$, $endfor$")
#page(margin: 0pt, numbering: none)[
  #set text(font: ("$mainfont$",), lang: "$lang$")
  #image("couverture.svg", width: 100%)
  #pad(x: 2cm, top: 1.3cm)[
    #text(size: 34pt, weight: "bold", fill: rgb("#0b0b0b"))[$title$]
    #v(0.1cm)
    #box(width: 3.2cm, height: 4pt, fill: rgb("#eb6834"))#box(width: 1.6cm, height: 4pt, fill: rgb("#2a78d6"))
    #v(0.5cm)
    #block(width: 15cm)[#text(size: 15pt, fill: rgb("#52514e"))[$subtitle$]]
    #v(1.2cm)
    #text(size: 11pt, fill: rgb("#0b0b0b"))[$for(by-author)$$it.name.literal$$sep$, $endfor$]
    #linebreak()
    #text(size: 11pt, fill: rgb("#898781"))[$date$]
  ]
  #place(bottom + left, dx: 2cm, dy: -1.5cm)[
    #block(width: 17cm)[#text(size: 8.5pt, fill: rgb("#898781"))[Données ouvertes : ASS-NC et province Sud,
    enquêtes « Bien dans mes Claquettes » 2022 et 2025, data.gouv.nc, Licence Ouverte v2.0. Autres sources : voir
    les références en fin de rapport.]]
  ]
]

#show: doc => article(
$if(lang)$
  lang: "$lang$",
$endif$
$if(region)$
  region: "$region$",
$endif$
$if(mainfont)$
  font: ("$mainfont$",),
  heading-family: ("$mainfont$",),
$endif$
$if(fontsize)$
  fontsize: $fontsize$,
$endif$
$if(section-numbering)$
  sectionnumbering: "$section-numbering$",
$endif$
$if(linestretch)$
  linestretch: $linestretch$,
$endif$
$if(toc)$
  toc: $toc$,
$endif$
$if(toc-title)$
  toc_title: [$toc-title$],
$endif$
  toc_depth: $toc-depth$,
  doc,
)
