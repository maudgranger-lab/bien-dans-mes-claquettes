// Gabarit local qui remplace typst-show.typ de Quarto (template-partials dans bdmc_rapport.qmd et bdmc_exercice.qmd).
// Il ajoute une page de titre (visuel couverture.svg, titre, sous-titre) avant le rapport ; le bloc de titre de
// Quarto n'est plus affiché. Deux mises en page :
// - sans `abstract` : autrice et date sous le sous-titre (rapport d'analyse) ;
// - avec `abstract` : autrice, contributeurs (`en-tete`) et date en en-tête de page, puis le résumé, le lien vers
//   les ODD et les icônes des objectifs utilisés (`odd`, liste de numéros ; fichiers odd/odd_XX.png).
#set document(title: [$title$], author: "$for(by-author)$$it.name.literal$$sep$, $endfor$")
#show link: set text(fill: rgb("#1f5fb0"))
// Tableaux : en-tête en gras sur fond gris clair, filet sous l'en-tête.
#show table.cell.where(y: 0): set text(weight: "bold", fill: rgb("#0b0b0b"))
#set table(fill: (x, y) => if y == 0 { rgb("#ecebe6") }, stroke: (x, y) => if y == 0 { (bottom: 0.8pt + rgb("#898781")) })
#page(margin: 0pt, numbering: none)[
  #set text(font: ("$mainfont$",), lang: "$lang$")
$if(abstract)$
  #block(width: 100%, inset: (x: 2cm, top: 0.45cm, bottom: 0.4cm))[
    #grid(columns: (1fr, auto), align: (left, right),
      text(size: 9pt, fill: rgb("#52514e"))[$en-tete$],
      text(size: 9pt, fill: rgb("#898781"))[$date$])
  ]
$endif$
  #image("couverture.svg", width: 100%)
$if(abstract)$
  #pad(x: 2cm, top: 0.8cm)[
    #text(size: 30pt, weight: "bold", fill: rgb("#0b0b0b"))[$title$]
    #v(0.05cm)
    #box(width: 3.2cm, height: 4pt, fill: rgb("#eb6834"))#box(width: 1.6cm, height: 4pt, fill: rgb("#2a78d6"))
    #v(0.35cm)
    #block(width: 16cm)[#text(size: 13pt, fill: rgb("#52514e"))[$subtitle$]]
    #v(0.35cm)
    #block(width: 100%, inset: 11pt, radius: 4pt, fill: rgb("#f3f2ee"))[
      #set par(justify: true)
      #text(size: 9.5pt, fill: rgb("#0b0b0b"))[#text(weight: "bold")[Résumé.] $abstract$]
    ]
    #v(0.3cm)
    #grid(columns: ($for(odd)$1.55cm, $endfor$1fr), column-gutter: 5pt, align: horizon,
$for(odd)$
      image("odd/odd_$odd$.png", width: 1.55cm),
$endfor$
      pad(left: 6pt)[#text(size: 9pt, fill: rgb("#52514e"))[Objectifs de développement durable des Nations unies
        utilisés dans l'analyse. Les 17 objectifs : #link("https://sdgs.un.org/goals")[sdgs.un.org/goals]]])
  ]
$else$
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
$endif$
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
