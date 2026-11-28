// Éléments animés du montage vidéo : cartons pleins (fond opaque) et calques (fond transparent),
// à superposer aux illustrations. Chaque page porte un nom (métadonnée <nom>) lu par `typst query`.
// Apparition progressive : --input etape=k n'affiche que les éléments d'étape ≤ k.
// Compilation (depuis la racine du dépôt) :
//   typst compile --root . --input etape=k video/anim.typ "<dossier>/anim-{p}-e<k>.png" --ppi 144
//   typst query --root . video/anim.typ "<nom>" --field value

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
#let nuit = rgb("#13233f")
#let rouge = rgb("#d93b3b")
#let vert = rgb("#1baf7a")

#set page(width: 33.867cm, height: 19.05cm, margin: 0pt)
#set text(font: "Segoe UI", lang: "fr", fill: ink, size: 20pt)
#set par(leading: 0.6em)
#show raw: set text(font: "Consolas")

#let etape = int(sys.inputs.at("etape", default: "99"))
#let montre(k, corps) = if etape >= k { corps } else { hide(corps) }
#let barre = [#box(width: 2.6cm, height: 6pt, fill: orange)#box(width: 1.3cm, height: 6pt, fill: bleu)]
#let at(x, y, corps) = place(top + left, dx: x, dy: y, corps)
#let logo(f, h) = image("logos/utiles/" + f, height: h)

// Une page pleine, une page transparente
#let carton(n, corps, fill: fond) = page(fill: fill)[#metadata(n) <nom>#corps]
#let calque(n, corps) = page(fill: none)[#metadata(n) <nom>#corps]

#let titre-diapo(t) = at(1.6cm, 0.8cm, block(width: 30.6cm)[#barre #v(0.3cm) #text(size: 34pt, weight: "bold")[#t]])
#let panneau(corps, largeur: auto, fond: white.transparentize(5%)) = block(width: largeur, inset: (x: 22pt, y: 16pt), radius: 12pt, fill: fond, corps)
#let puce(t, fond: orange, taille: 24pt) = box(inset: (x: 22pt, y: 12pt), radius: 40pt, fill: fond, text(fill: white, weight: "bold", size: taille, t))
#let chapitre(n, petit, grand, sous) = carton(n, fill: nuit)[
  #at(2.4cm, 6.2cm, block(width: 29cm)[
    #barre
    #v(0.5cm)
    #text(size: 18pt, weight: "semibold", fill: rgb("#f6b08f"), tracking: 0.08em)[#upper(petit)]
    #v(0.2cm)
    #text(size: 58pt, weight: "bold", fill: white)[#grand]
    #v(0.3cm)
    #text(size: 22pt, fill: rgb("#c9d3e3"))[#sous]
  ])]

// =============================== S0 · Accroche ===============================

#calque("titre")[
  #at(19.2cm, 2.4cm, montre(1, panneau(largeur: 13.4cm)[
    #text(size: 15pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[DONNÉES OUVERTES · NOUVELLE-CALÉDONIE]
    #v(0.1cm)
    #text(size: 46pt, weight: "bold", fill: nuit)[Bien dans mes] \
    #text(size: 52pt, weight: "bold", fill: orange)[Claquettes]
    #v(0.1cm)
    #montre(2)[#text(size: 24pt, weight: "semibold", fill: bleu-texte)[Nos adolescents en Province Sud]]
  ]))
  #at(19.2cm, 12.6cm, montre(3, panneau(largeur: 13.4cm, fond: nuit.transparentize(8%))[
    #text(size: 28pt, weight: "bold", fill: white)[Vont-ils mieux ou moins bien qu'ailleurs ?]]))
]

#calque("enquete")[
  #at(1.2cm, 13.2cm, montre(1, panneau(largeur: 17cm)[
    #text(size: 14pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[ENQUÊTE · ASS-NC · PROVINCE SUD]
    #v(0.05cm)
    #text(size: 26pt, weight: "bold")[« Bien dans mes Claquettes »] \
    #text(size: 18pt, fill: ink2)[tous les élèves de 3ᵉ invités, en 2022 et en 2025]
    #montre(2)[#v(0.1cm) #text(size: 22pt, weight: "bold", fill: bleu-texte)[≈ 2 500 réponses à chaque édition]]
  ]))
  #at(1.2cm, 1.2cm, stack(spacing: 0.35cm,
    montre(3, puce[Tabac]), montre(4, puce(fond: bleu)[Écrans]), montre(5, puce(fond: rgb("#6250d6"))[Mal-être]),
    montre(6, puce(fond: rouge)[Violences])))
  #at(22.4cm, 1.2cm, montre(7, panneau(largeur: 10.3cm)[
    #align(center)[#logo("datagouvnc.png", 1.6cm) \ #text(size: 17pt, fill: ink2)[réponses en ligne, en données ouvertes \ Licence Ouverte v2.0]]]))
]

#carton("onnesaitpas", fill: nuit)[
  #at(2.4cm, 4.2cm, block(width: 29cm)[
    #montre(1)[#text(size: 30pt, fill: rgb("#c9d3e3"))[Trois semaines plus tard…]]
    #v(0.6cm)
    #montre(2)[#text(size: 30pt, fill: rgb("#c9d3e3"))[la réponse honnête est :]]
    #v(0.4cm)
    #montre(3)[#text(size: 64pt, weight: "bold", fill: white)[presque toujours, \ #text(fill: rgb("#f6b08f"))[on ne sait pas.]]]
  ])]

#carton("consobien")[
  #titre-diapo[Ce que l'on peut situer… et ce que l'on ne peut pas]
  #at(1.6cm, 5.4cm, block(width: 30.6cm, grid(columns: (1fr, 1fr), column-gutter: 1.2cm,
    montre(1, block(width: 100%, height: 7.6cm, inset: 22pt, radius: 10pt, fill: peche)[
      #text(size: 17pt, weight: "bold", fill: orange-texte)[LES CONSOMMATIONS]
      #v(0.3cm)
      #text(size: 30pt, weight: "bold")[Comparables] \
      #v(0.2cm)
      #text(size: 21pt, fill: ink2)[face à la métropole, à La Réunion et à la Guyane]]),
    montre(2, block(width: 100%, height: 7.6cm, inset: 22pt, radius: 10pt, fill: ciel)[
      #text(size: 17pt, weight: "bold", fill: bleu-texte)[LE BIEN-ÊTRE]
      #v(0.3cm)
      #text(size: 30pt, weight: "bold")[On ne sait pas] \
      #v(0.2cm)
      #text(size: 21pt, fill: ink2)[les données ne manquent pas : elles ne se comparent pas]]),
  )))
  #at(1.6cm, 13.8cm, montre(3, block(width: 30.6cm, inset: (x: 22pt, y: 16pt), radius: 10pt, fill: rgb("#e2f1e9"))[
    #text(size: 17pt, weight: "bold", fill: rgb("#1d7a4f"))[LES ÉCRANS] #h(0.4cm)
    #text(size: 21pt, fill: ink2)[des repères en 2025 seulement : des ordres de grandeur, pas de comparaison solide]]))
]

#calque("bulle-cafe")[
  #at(1.4cm, 2.2cm, montre(1, block(width: 12.5cm, inset: (x: 26pt, y: 20pt), radius: 22pt, fill: white, stroke: 2.5pt + nuit)[
    #text(size: 28pt, weight: "bold", fill: nuit)[Une pause café ?] \
    #text(size: 22pt, fill: ink2)[Je ne connais pas cette fonctionnalité.]]))
  #at(13.5cm, 5.4cm, montre(1, polygon(fill: white, stroke: 2.5pt + nuit, (0cm, 0cm), (2.6cm, 1.6cm), (0.2cm, 1.3cm))))
]

// =============================== S1-S2 · Le projet, l'équipe ===============================

#carton("cours")[
  #at(2.4cm, 3.2cm, block(width: 29cm)[
    #barre
    #v(0.4cm)
    #text(size: 17pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[UN EXERCICE DE COURS]
    #v(0.2cm)
    #text(size: 46pt, weight: "bold")[Interopérabilité des \ systèmes d'information]
    #v(0.3cm)
    #text(size: 24pt, fill: ink2)[Master MIAGE · Université de la Nouvelle-Calédonie]
  ])
  #at(2.4cm, 13.4cm, montre(1, grid(columns: 2, column-gutter: 1.6cm, align: horizon, logo("unc.svg", 3cm), logo("iae.png", 3cm))))
]

#calque("nom")[
  #at(1.2cm, 14.6cm, montre(1, panneau(largeur: 13cm)[
    #box(width: 0.35cm, height: 1.9cm, fill: orange) #h(0.3cm)
    #box(baseline: 30%)[#text(size: 30pt, weight: "bold")[Maud Granger] \ #text(size: 18pt, fill: ink2)[cheffe de projet · Master 2 MIAGE]]]))
]

#calque("tampon")[
  #at(15.2cm, 8.6cm, montre(1, rotate(-12deg, box(inset: (x: 22pt, y: 10pt), radius: 8pt, stroke: 5pt + rouge, fill: white.transparentize(15%),
    text(size: 40pt, weight: "bold", fill: rouge, tracking: 0.08em)[VALIDÉ ✓]))))
]

#calque("equipe")[
  #at(1.6cm, 0.9cm, montre(1, panneau[#text(size: 34pt, weight: "bold")[Une équipe humaine et IA]]))
  #let etiquette(nomx, role, couleur) = block(width: 8.6cm, height: 3.1cm, inset: (x: 16pt, y: 12pt), radius: 12pt, fill: white.transparentize(5%))[
    #align(center + horizon)[#text(size: 23pt, weight: "bold", fill: couleur)[#raw(nomx)] \ #text(size: 16pt, fill: ink2)[#role]]]
  #at(3.6cm, 15.5cm, montre(2, etiquette("relecteur-analyse", [vérifie chaque chiffre avant livraison], bleu-texte)))
  #at(12.6cm, 15.5cm, montre(1, etiquette("Claude Code", [contributeur principal (Anthropic)], orange-texte)))
  #at(21.6cm, 15.5cm, montre(3, etiquette("auditeur-securite", [contrôle chaque envoi], vert)))
]

#calque("c-anthropic")[
  #at(19.6cm, 14.6cm, montre(1, panneau(largeur: 12.8cm)[
    #box(baseline: 20%, logo("claude-symbole.svg", 1.1cm)) #h(0.3cm)
    #box(baseline: 30%)[#text(size: 26pt, weight: "bold")[Claude Code] \ #text(size: 18pt, fill: ink2)[l'IA d'Anthropic, contributeur principal]]]))
]

#calque("une-edition")[
  #at(1.2cm, 12.6cm, montre(1, panneau(largeur: 15.5cm)[
    #text(size: 14pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[CE QUE DISENT LES DONNÉES]
    #v(0.05cm)
    #text(size: 26pt, weight: "bold")[Chaque chiffre : une seule édition]
    #montre(2)[#v(0.1cm) #text(size: 21pt, weight: "bold", fill: rouge)[2022 ou 2025, pas une évolution]]
  ]))
]

#calque("s-causal")[
  #at(1.6cm, 12.2cm, montre(1, block(width: 30.6cm, inset: (x: 24pt, y: 18pt), radius: 10pt, fill: gris, stroke: (left: 6pt + rgb("#6250d6")))[
    #text(size: 17pt, weight: "bold", fill: rgb("#6250d6"))[CE QUI VIENT EN PREMIER ?] \
    #v(0.1cm)
    #text(size: 23pt)[Les violences subies entraînent-elles l'envie de se faire du mal ? Ou l'inverse ?] \
    #text(size: 19pt, fill: ink2)[L'enquête interroge chaque élève une seule fois : elle montre une association, pas une cause.]]))
]

#calque("github")[
  #at(24.6cm, 14.2cm, montre(1, panneau(largeur: 8.2cm)[#align(center)[#logo("github.png", 1.3cm) \ #text(size: 16pt, fill: ink2)[règles et agents versionnés]]]))
]

// =============================== D · Démonstration ===============================

#chapitre("chap-demo", [Démonstration], [Le projet en fonctionnement], [Architecture · formats · démo réelle · code · robustesse])

#let boite(x, y, w, h, k, titre, detail, fond: gris, trait: none) = at(x, y, montre(k,
  block(width: w, height: h, inset: 14pt, radius: 8pt, fill: fond, stroke: trait)[#titre #v(0.15cm) #text(size: 15pt, fill: ink2)[#detail]]))
#let fleche(x, y, k, f, etiquette: none) = at(x, y, montre(k, align(center)[#text(size: 40pt, fill: orange, weight: "bold")[#f] #if etiquette != none [\ #text(size: 12pt, fill: muted)[#etiquette]]]))

#carton("archi")[
  #titre-diapo[Architecture : du portail ouvert à la base partagée]
  #boite(1.6cm, 5.0cm, 6.4cm, 3.9cm, 1, [#logo("datagouvnc.png", 1.1cm)], [API Explore v2.1 \ Licence Ouverte v2.0])
  #fleche(8.1cm, 5.6cm, 2, [→], etiquette: [HTTPS])
  #boite(9.9cm, 5.0cm, 6.0cm, 3.9cm, 2, text(weight: "bold")[#raw("telecharger.py")], [2 fichiers Excel \ + 2 questionnaires])
  #fleche(16.0cm, 5.6cm, 3, [→], etiquette: [XLSX])
  #boite(17.8cm, 5.0cm, 6.0cm, 3.9cm, 3, text(weight: "bold")[#raw("build_bdmc.py")], [lecture DuckDB, recodages en macros SQL])
  #fleche(23.9cm, 5.6cm, 3, [→])
  #at(25.6cm, 5.0cm, montre(3, block(width: 6.7cm, height: 8.6cm, inset: 14pt, radius: 8pt, fill: ciel)[
    #text(size: 20pt, weight: "bold", fill: bleu-texte)[#raw("bdmc.duckdb")]
    #v(0.2cm)
    #set text(size: 15pt)
    #raw("reponse_2022") \ #raw("reponse_2025") #text(fill: muted)[ brut] \
    #montre(4)[#raw("harmonise") #text(fill: muted)[ 49 indic.] \
    #box(fill: peche, inset: 4pt, radius: 4pt)[#text(fill: orange-texte, weight: "bold")[#raw("comparabilite")]] \
    #raw("correspondance_odd")]]))
  #fleche(27.9cm, 13.4cm, 5, [↓], etiquette: [API Kaggle (jeton)])
  #boite(25.6cm, 15.2cm, 6.7cm, 2.7cm, 5, [#logo("kaggle.svg", 0.9cm)], [dataset privé, notebook, article])
  #fleche(23.4cm, 11.2cm, 6, [←], etiquette: [CSV · Parquet])
  #boite(13.8cm, 10.6cm, 9.4cm, 3.4cm, 6, text(weight: "bold")[R · Quarto], [lit les CSV ; rapport PDF, graphiques ggplot2])
  #at(1.6cm, 10.6cm, montre(4, block(width: 11.6cm, inset: 18pt, radius: 8pt, fill: peche)[
    #text(size: 16pt, weight: "bold", fill: orange-texte)[CONTRAT D'ÉCHANGE] \
    #text(size: 17pt)[la table #raw("comparabilite") : pour chacun des 49 indicateurs, son niveau de comparabilité et la note de recodage]]))
]

#carton("formats")[
  #titre-diapo[Pourquoi ces formats ?]
  #let ligne(k, quoi, choix, pourquoi, ecarte) = montre(k, block(width: 100%, inset: (x: 18pt, y: 14pt), radius: 8pt, fill: gris)[
    #grid(columns: (5.2cm, 6.8cm, 1fr), column-gutter: 0.5cm, align: horizon,
      text(size: 15pt, weight: "bold", fill: muted)[#upper(quoi)], text(size: 24pt, weight: "bold")[#choix],
      [#text(size: 17pt)[#pourquoi] #if ecarte != none [\ #text(size: 15pt, fill: rouge)[✗ #ecarte]]])])
  #at(1.6cm, 4.8cm, block(width: 30.6cm, stack(spacing: 0.4cm,
    ligne(1, [Source], [Excel (XLSX)], [imposé par le producteur, sur data.gouv.nc], none),
    ligne(1, [Stockage], [DuckDB], [un seul fichier, rien à installer, interrogeable en SQL par n'importe quel analyste], [PostgreSQL : un serveur à installer et à administrer]),
    ligne(2, [Échange], [Parquet · CSV], [Parquet pour les outils de data science, CSV pour tous les autres (R, tableurs)], none),
    ligne(2, [Publication], [API Kaggle], [dataset privé, versionné ; accès par jeton, jamais affiché], none),
  )))
]

// Bulles d'explication posées sur l'enregistrement d'écran
#let bulle(n, corps, y: 14.4cm) = calque(n)[#at(19.4cm, y, montre(1, block(width: 13.2cm, inset: (x: 22pt, y: 14pt), radius: 10pt, fill: nuit.transparentize(4%), stroke: (left: 6pt + orange))[#set text(fill: white, size: 22pt); #corps]))]
#let etiquette-demo(n, t) = calque(n)[#at(24.4cm, 0.6cm, box(inset: (x: 16pt, y: 8pt), radius: 6pt, fill: orange)[#text(size: 17pt, weight: "bold", fill: white)[#t]])]
// sur le terminal, les étiquettes tiennent dans la barre de titre de la fenêtre (y 28 à 78 px) : aucune ligne n'est cachée
#calque("tag-demo")[#at(23.2cm, 0.52cm, box(inset: (x: 14pt, y: 4pt), radius: 6pt, fill: orange)[#text(size: 15pt, weight: "bold", fill: white)[● DÉMO · terminal réel]])]
#calque("tag-acc")[#at(15.6cm, 0.52cm, box(inset: (x: 12pt, y: 5pt), radius: 5pt, fill: rgb("#2b3a55"))[#text(size: 14pt, fill: white)[frappe accélérée, résultats réels]])]
#etiquette-demo("tag-code", [CODE · build_bdmc.py])
#bulle("b-dl")[#text(weight: "bold")[API data.gouv.nc] \ #text(size: 18pt)[4 fichiers téléchargés]]
#bulle("b-build")[#text(weight: "bold")[9 tables] \ #text(size: 18pt)[2 481 réponses en 2022, 2 411 en 2025]]
// Surlignages (coordonnées en pixels de la vidéo 1920 x 1080 : 1 px = 33.867 cm / 1920)
#let px(v) = v * 33.867cm / 1920
#let surligne(n, x, y, w, h) = calque(n)[#at(px(x), px(y), montre(1, rect(width: px(w), height: px(h), radius: 8pt, stroke: 6pt + orange, fill: orange.transparentize(88%))))]
#surligne("s-code8", 36, 664, 1250, 92)
#surligne("s-tabac", 0, 790, 300, 190)
#let surligne-fin(n, x, y, w, h) = calque(n)[#at(px(x), px(y), montre(1, rect(width: px(w), height: px(h), radius: 5pt, stroke: 4pt + orange, fill: orange.transparentize(82%))))]
// construction : lignes reponse_2022 / reponse_2025 ; contrat : lignes du tableau comparabilite
#surligne-fin("s-b2481", 0, 586, 300, 34)
#surligne-fin("s-b2411", 0, 619, 300, 34)
#surligne-fin("s-c22", 18, 852, 530, 33)
#surligne-fin("s-c21", 18, 918, 530, 33)
#surligne-fin("s-c5", 18, 885, 530, 33)
#surligne-fin("s-c1", 18, 819, 530, 33)
#bulle("b-check")[#text(weight: "bold")[Contrôle qualité] \ #text(size: 18pt)[code 8 non documenté : 783 réponses, signalé plutôt que deviné]]
#bulle("b-contrat")[#text(weight: "bold")[Le contrat : 49 indicateurs] \ #text(size: 18pt)[22 identiques · 21 recodés · 5 libellés modifiés · 1 en 2025 seulement]]
#bulle("b-recod")[#text(weight: "bold")[Chaque recodage documenté] \ #text(size: 18pt)[dans la table #raw("comparabilite")]]
#bulle("b-tabac")[#text(weight: "bold")[26,2 %] \ #text(size: 18pt)[des élèves ont fumé du tabac dans le mois (2022) : le chiffre de l'article]]
#bulle("b-kaggle", y: 3.0cm)[#text(weight: "bold")[Jeton jamais affiché] \ #text(size: 18pt)[on vérifie seulement que le dataset répond]]
#bulle("b-code0")[#text(weight: "bold")[Écrit par Claude] \ #text(size: 18pt)[à partir des consignes de la cheffe de projet]]
#bulle("b-code1")[#text(weight: "bold")[2022 : un nombre de fois] \ #text(size: 18pt)[de « 1 fois » à « plus de 5 fois »]]
#bulle("b-code2")[#text(weight: "bold")[2025 : trois classes] \ #text(size: 18pt)[jamais · 1 à 2 fois · 3 fois ou plus]]
#bulle("b-code3")[#text(weight: "bold")[Une macro DuckDB] \ #text(size: 18pt)[ramène 2022 dans les classes de 2025 : moins de détail, mais comparable]]
#bulle("b-code4")[#text(weight: "bold")[Le choix est documenté] \ #text(size: 18pt)[niveau « recodé » et note dans #raw("comparabilite")]]

#carton("robustesse")[
  #titre-diapo[Robustesse : accès, sources, traçabilité]
  #let point(k, ico, titre, detail, teinte) = montre(k, block(width: 100%, height: 5.4cm, inset: 20pt, radius: 10pt, fill: gris, stroke: (left: 6pt + teinte))[
    #text(size: 34pt)[#ico] #h(0.2cm) #text(size: 24pt, weight: "bold")[#titre] \ #v(0.1cm) #text(size: 18pt, fill: ink2)[#detail]])
  #at(1.6cm, 4.8cm, block(width: 30.6cm, grid(columns: (1fr, 1fr), column-gutter: 1cm, row-gutter: 0.8cm,
    point(1, [🔑], [Jeton jamais affiché], [ni par la cheffe de projet, ni par Claude : la règle est écrite dans les consignes du dépôt], orange),
    point(2, [🗂], [Sources jamais modifiées], [les fichiers de #raw("data/raw/") restent tels que publiés], bleu),
    point(3, [🛠], [Corrections tracées], [dans #raw("build_bdmc.py") : #raw("VS15b → VSC15b"), seconde #raw("VF4b → VF4c")], vert),
    point(4, [🔒], [Visibilité contrôlée], [depuis l'incident, la procédure de publication impose de vérifier que le dataset reste privé], rouge),
  )))
]

// =============================== S4 · Comparer ===============================

#chapitre("chap-comparer", [Comparer], [Six cercles], [de la Province Sud au monde : avec qui peut-on se comparer ?])

#calque("cercles")[
  #for (k, r) in ((1, 1.3cm), (2, 3.2cm), (3, 6.0cm), (4, 9.5cm), (5, 13.5cm), (6, 18.5cm)) {
    place(top + left, dx: 24.3cm - r, dy: 15.2cm - r, montre(k, circle(radius: r, stroke: (paint: white.transparentize(15%), thickness: 3pt, dash: if k > 2 { "dashed" } else { none }))))
  }
  #at(1.2cm, 1.2cm, montre(1, panneau(largeur: 11.4cm)[
    #text(size: 15pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[SIX CERCLES]
    #v(0.1cm)
    #set text(size: 21pt)
    #let c(k, t) = montre(k)[#box(width: 1cm)[#text(weight: "bold", fill: orange)[#k]] #t \ ]
    #c(1)[Province Sud] #c(2)[Nouvelle-Calédonie] #c(3)[Pacifique français] #c(4)[Outre-mer] #c(5)[France métropolitaine] #c(6)[Le monde]
  ]))
]

#calque("pacifique")[
  #at(1.2cm, 1.2cm, montre(1, panneau(largeur: 15cm)[
    #text(size: 15pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[CERCLE 3 · PACIFIQUE FRANÇAIS]
    #v(0.1cm)
    #text(size: 24pt, weight: "bold")[Enquêtes de l'OMS en Polynésie et à Wallis-et-Futuna]]))
  #at(1.2cm, 10.6cm, stack(spacing: 0.4cm,
    montre(2, puce(fond: rouge)[ni les mêmes âges]), montre(3, puce(fond: rouge)[ni les mêmes années]), montre(4, puce(fond: rouge)[ni les mêmes questions])))
]

#let badge(n, x, y, corps) = calque(n)[#at(x, y, montre(1, panneau(largeur: 8.4cm)[#align(center)[#corps]]))]
#badge("logo-ofdt", 24.3cm, 13.6cm)[#logo("ofdt.png", 1.9cm)]
#badge("logo-odd", 24.3cm, 12.2cm)[#logo("roue_odd.png", 2.2cm) \ #text(size: 15pt, fill: ink2)[Objectifs de développement durable]]
#badge("logo-gdb", 24.3cm, 15.2cm)[#logo("gdb.png", 1.2cm)]
#badge("logo-eif", 24.3cm, 13.6cm)[#logo("commission_europeenne.svg", 1.3cm) \ #text(size: 14pt, fill: ink2)[cadre européen d'interopérabilité]]
#badge("logo-mistral", 24.3cm, 12.6cm)[#logo("mistral.png", 1.6cm) \ #text(size: 15pt, fill: ink2)[relecture par Mistral, une IA d'un autre éditeur]]

#carton("2sur17")[
  #titre-diapo[Bilan : 17 comparaisons explorées]
  #at(1.6cm, 6.0cm, montre(1, stack(dir: ltr, spacing: 0.32cm, ..range(17).map(i => {
    let solide = i < 2 and etape >= 2
    box(width: 1.5cm, height: 1.5cm, radius: 5pt, fill: if solide { orange } else { rgb("#d9d7d0") })
  }))))
  #at(1.6cm, 8.9cm, montre(2, block(width: 30.6cm)[
    #text(size: 96pt, weight: "bold", fill: orange)[2] #h(0.3cm) #text(size: 40pt, weight: "bold")[seulement sont solides]]))
  #at(1.6cm, 14.0cm, montre(3, block(width: 30.6cm)[
    #text(size: 22pt, fill: ink2)[même classe, questions proches : la métropole, et deux outre-mer, La Réunion et la Guyane. \ Et seulement pour les consommations.]]))
]

#carton("senat")[
  #at(2.4cm, 3.4cm, block(width: 29cm)[
    #logo("senat.svg", 2.6cm)
    #v(0.8cm)
    #text(size: 22pt, fill: ink2)[Ce manque, les institutions le connaissent.]
    #v(0.3cm)
    #montre(1)[#text(size: 44pt, weight: "bold", fill: nuit)[« Stopper l'inégalité statistique des outre-mer en matière de santé »]]
    #v(0.4cm)
    #montre(1)[#text(size: 18pt, fill: ink2)[Sénat, commission d'enquête sur les inégalités systémiques des outre-mer, \ rapport n° 810 (2025-2026), tome I, 30 juin 2026 · recommandation n° 19]]
  ])]

// =============================== S5 · Interopérabilité ===============================

#chapitre("chap-interop", [Interopérabilité], [Lire le constat], [avec les quatre niveaux du cadre européen d'interopérabilité])

#carton("standards")[
  #titre-diapo[Les standards appliqués à notre propre base]
  #let code(titre, corps) = block(width: 100%, height: 11.6cm, inset: 18pt, radius: 8pt, fill: rgb("#0d1117"), clip: true)[
    #text(size: 15pt, weight: "bold", fill: rgb("#f6b08f"))[#titre] #v(0.2cm)
    #set text(size: 13.5pt, fill: rgb("#e6edf3")); #corps]
  #at(1.6cm, 4.8cm, block(width: 30.6cm, grid(columns: (1.15fr, 1fr), column-gutter: 0.8cm,
    montre(1, code([DDI-Codebook · dictionnaire des variables], raw(block: true, lang: "xml",
"<var ID=\"V_tabac_30j\" name=\"tabac_30j\">
  <labl>Tabac au cours des 30 derniers
        jours</labl>
  <qstn><qstnLit>TB1. Dans les 30 derniers
    jours, as-tu fumé du tabac ou une
    cigarette ?</qstnLit></qstn>
  <txt>Comparabilité 2022-2025 :
       identique.</txt>
  <catgry><catValu>false</catValu>…"))),
    montre(2, code([DCAT · fiche de catalogue], raw(block: true, lang: "json",
"\"@type\": \"dcat:Dataset\",
\"dct:title\": {
  \"@value\": \"Bien dans mes Claquettes
   2022-2025 : base harmonisée\",
  \"@language\": \"fr\" },
\"dct:publisher\": {
  \"foaf:name\": \"Maud Granger
   (cheffe de projet), avec
   Claude Code\" }"))),
  )))
  #at(1.6cm, 17.0cm, montre(2, text(size: 16pt, fill: ink2)[Fichiers #raw("catalogue/bdmc_ddi_codebook.xml") et #raw("catalogue/bdmc_dcat.jsonld"), validés sur leur structure contre les standards officiels.]))
]

#calque("claquettes")[
  #at(1.6cm, 0.9cm, montre(1, panneau[#text(size: 34pt, weight: "bold")[Pas la même pointure]]))
  // la grande claquette (bleue, à droite) porte l'édition la plus riche : 2022, 369 colonnes contre 209 en 2025
  #at(18.6cm, 16.3cm, montre(2, panneau[#align(center)[#text(size: 24pt, weight: "bold", fill: bleu-texte)[2022] \ #text(size: 18pt)[369 colonnes]]]))
  #at(11.9cm, 16.3cm, montre(3, panneau[#align(center)[#text(size: 24pt, weight: "bold", fill: orange-texte)[2025] \ #text(size: 18pt)[209 colonnes]]]))
]

// =============================== S6 · Ce que j'ai appris ===============================

#carton("cadrer", fill: nuit)[
  #at(2.4cm, 3.4cm, block(width: 29cm)[
    #text(size: 24pt, fill: rgb("#c9d3e3"))[Avec l'IA, le rôle de cheffe de projet ne change pas :]
    #v(0.6cm)
    #montre(1)[#text(size: 72pt, weight: "bold", fill: white)[Cadrer.]] \
    #montre(2)[#text(size: 72pt, weight: "bold", fill: white)[Décider.]] \
    #montre(3)[#text(size: 72pt, weight: "bold", fill: rgb("#f6b08f"))[Vérifier.]]
  ])]

#calque("incident")[
  #at(1.2cm, 1.2cm, montre(1, panneau[#text(size: 16pt, weight: "semibold", fill: orange-texte, tracking: 0.06em)[2 NOVEMBRE] \ #text(size: 30pt, weight: "bold")[Claude a voulu bien faire…]]))
  #at(1.2cm, 7.2cm, montre(2, box(inset: (x: 22pt, y: 12pt), radius: 8pt, fill: rouge)[#text(size: 30pt, weight: "bold", fill: white)[⚠ Dataset Kaggle PUBLIC] \ #text(size: 21pt, fill: white)[pendant quelques minutes, contre la règle]]))
  #at(1.2cm, 10.9cm, stack(spacing: 0.4cm,
    montre(3, puce(fond: nuit)[signalé tout de suite]), montre(4, puce(fond: nuit)[supprimé, recréé en privé]),
    montre(5, puce(fond: vert)[procédure renforcée])))
]

#carton("couvertures")[
  #titre-diapo[Deux versions, les mêmes chiffres]
  #at(2.2cm, 4.6cm, grid(columns: 2, column-gutter: 1.4cm,
    montre(1, block(stroke: 1pt + rgb("#d9d7d0"))[#image("/rapport/bdmc_rapport.pdf", page: 1, height: 13.2cm)]),
    montre(2, block(stroke: 1pt + rgb("#d9d7d0"))[#image("/rapport/bdmc_article.pdf", page: 1, height: 13.2cm)])))
  #at(23.4cm, 6.2cm, block(width: 9cm)[
    #montre(1)[#text(size: 15pt, weight: "bold", fill: orange-texte)[LE RAPPORT] \ #text(size: 18pt)[la démarche, les comparaisons, huit recommandations]]
    #v(0.8cm)
    #montre(2)[#text(size: 15pt, weight: "bold", fill: orange-texte)[L'ARTICLE] \ #text(size: 18pt)[R et Quarto, graphiques ggplot2 ; publié aussi sur Kaggle en Python]]])
]

// Pages réelles du rapport PDF (R, Quarto) : références numérotées (p. 18), tableau des marges d'erreur et figure légendée (p. 5)
// (extraits rastérisés depuis rapport/bdmc_rapport.pdf dans video/extraits/ : typst rogne mal une page PDF)
#let extrait(f, w) = box(stroke: 1pt + rgb("#c8c5be"), radius: 4pt, clip: true, image("extraits/" + f, width: w))
#let etiq(t, teinte: orange) = box(inset: (x: 14pt, y: 7pt), radius: 6pt, fill: teinte)[#text(size: 17pt, weight: "bold", fill: white)[#t]]
#carton("pages-rapport")[
  #titre-diapo[La mise en forme académique, dans le rapport]
  #at(1.6cm, 4.4cm, montre(1, stack(spacing: 0.25cm, extrait("rapport-references.png", 8.6cm), etiq[Sources numérotées])))
  #at(11.6cm, 4.4cm, montre(2, stack(spacing: 0.25cm, extrait("rapport-figure.png", 14.6cm),
    [#etiq[Figure légendée · graphique R] #h(0.2cm) #montre(4, etiq(teinte: bleu)[ggplot2 · Quarto])])))
  #at(11.6cm, 12.6cm, montre(3, stack(spacing: 0.25cm, extrait("rapport-ic.png", 20.6cm),
    etiq(teinte: rgb("#6250d6"))[Marges d'erreur : intervalle de confiance à 95 %])))
]

#calque("sources")[
  #at(1.2cm, 0.9cm, montre(1, panneau[#text(size: 30pt, weight: "bold")[Des sources riches… mais dispersées]]))
  #let ligne(k, corps) = montre(k, block(width: 9.6cm, height: 2.3cm, inset: 10pt, radius: 10pt, fill: white)[#align(center + horizon)[#corps]])
  #at(23.4cm, 3.4cm, stack(spacing: 0.3cm,
    ligne(1, logo("datagouvnc.png", 1.2cm)), ligne(2, logo("ofdt.png", 1.6cm)),
    ligne(3, text(size: 24pt, weight: "bold", fill: bleu-texte)[OMS]),
    ligne(4, [#box(baseline: 25%, logo("roue_odd.png", 1.5cm)) #h(0.3cm) #text(size: 22pt, weight: "bold", fill: bleu-texte)[ONU]]),
    ligne(5, logo("senat.svg", 1.8cm))))
]

// =============================== S4 · Cartes (Natural Earth, rendu par cartes.py) ===============================

#let carte-img(nom, k, h) = image("cartes/carte-" + nom + "-" + str(if etape >= k { 1 } else { 0 }) + ".png", height: h)
#let medaillon(x, y, nom, k, titre, detail, couleur: orange-texte) = at(x, y, block(width: 8.4cm)[
  #box(clip: true, radius: 8pt, stroke: 1pt + rgb("#c8c5be"), carte-img(nom, k, 5.0cm)) \
  #v(-0.2cm)
  #text(size: 20pt, weight: "bold", fill: if etape >= k { couleur } else { ink2 })[#titre]
  #h(0.2cm) #montre(k, text(size: 15pt, fill: ink2)[#detail])])

#carton("carte-france")[
  #titre-diapo[Cercles 4 et 5 : les outre-mer et la France]
  #at(1.6cm, 4.5cm, block(width: 12cm)[
    #box(clip: true, radius: 8pt, stroke: 1pt + rgb("#c8c5be"), carte-img("metropole", 2, 11.6cm))
    #v(-0.2cm)
    #text(size: 20pt, weight: "bold", fill: if etape >= 2 { orange-texte } else { ink2 })[Métropole]
    #h(0.2cm) #montre(2, text(size: 15pt, fill: ink2)[OFDT, élèves de 3ᵉ])])
  #medaillon(15.0cm, 4.5cm, "reunion", 3, [La Réunion], [OFDT, élèves de 3ᵉ])
  #medaillon(24.0cm, 4.5cm, "guyane", 4, [Guyane], [OFDT, élèves de 3ᵉ])
  #at(15.0cm, 11.2cm, block(width: 8.4cm)[
    #box(clip: true, radius: 8pt, stroke: 1pt + rgb("#c8c5be"), image("cartes/carte-caledonie-0.png", height: 5.0cm)) \
    #v(-0.2cm)
    #text(size: 20pt, weight: "bold", fill: bleu-texte)[Province Sud] #h(0.2cm) #text(size: 15pt, fill: ink2)[BDMC, 3ᵉ]])
  #at(24.0cm, 11.2cm, montre(5, block(width: 8.4cm, height: 5.6cm, inset: 16pt, radius: 8pt, fill: orange)[
    #text(size: 22pt, weight: "bold", fill: white)[Même classe, questions proches] \
    #v(0.1cm)
    #text(size: 18pt, fill: white)[une vraie comparaison, pour les consommations seulement]]))
  #at(15.0cm, 18.2cm, text(size: 11pt, fill: muted)[Échelles différentes selon les cartes. Fond de carte : Natural Earth.])
]

#carton("carte-monde")[
  #titre-diapo[Cercle 6 : le monde]
  #let (mx, my, mw, mh) = (1.6cm, 4.4cm, 30.6cm, 30.6cm * 680 / 1800)
  #at(mx, my, box(clip: true, radius: 8pt, image("cartes/carte-monde-" + str(if etape >= 2 { 1 } else { 0 }) + ".png", width: mw)))
  // Nouméa et Paris (fractions données par cartes.py)
  #at(mx + 0.5179 * mw - 0.6cm, my + 0.7373 * mh - 0.6cm, circle(radius: 0.6cm, stroke: 3pt + orange))
  #at(mx + 0.5179 * mw + 0.9cm, my + 0.7373 * mh - 0.2cm, montre(1, panneau(fond: white)[
    #text(size: 19pt, weight: "bold", fill: orange-texte)[Nouvelle-Calédonie] \
    #text(size: 16pt, fill: ink2)[95 points de données santé (base ODD de l'ONU)]]))
  #at(mx + 0.0621 * mw - 0.7cm, my + 0.2143 * mh - 0.7cm, montre(2, circle(radius: 0.7cm, stroke: 3pt + bleu)))
  #at(mx + 0.0621 * mw + 1.0cm, my + 0.2143 * mh + 0.6cm, montre(2, panneau(fond: white)[
    #text(size: 19pt, weight: "bold", fill: bleu-texte)[France] \
    #text(size: 16pt, fill: ink2)[1 413 points de données santé]]))
  #at(1.6cm, 18.1cm, text(size: 11pt, fill: muted)[Fond de carte : Natural Earth. Source des chiffres : base des Objectifs de développement durable de l'ONU.])
]

// =============================== S8 · Épilogue ===============================

#calque("epilogue")[
  #at(0cm, 6.4cm, montre(1, block(width: 33.867cm, inset: (x: 2.4cm, y: 1cm), fill: nuit.transparentize(18%))[
    #text(size: 18pt, weight: "semibold", fill: rgb("#f6b08f"), tracking: 0.08em)[POUR ALLER PLUS LOIN]
    #v(0.2cm)
    #text(size: 50pt, weight: "bold", fill: white)[Et si les données permettaient \ d'aller plus loin ?]]))
]

#let pistes(n, ..items) = calque(n)[#at(1.2cm, 1.2cm, stack(spacing: 0.4cm, ..items.pos().enumerate().map(((i, t)) => montre(i + 1, puce(fond: nuit.transparentize(5%), taille: 26pt)[#t]))))]
#pistes("p-prevenir", [Prévenir plutôt que culpabiliser], [Informer dans les établissements])
#pistes("p-accompagner", [Faciliter l'accès à l'accompagnement], [Donner la parole aux jeunes])
#pistes("p-actions", [Associer les institutions à des actions concrètes])
#calque("p-pistes")[#at(1.2cm, 15.6cm, montre(1, panneau[#text(size: 22pt)[Des pistes, à approfondir avec les professionnels et les acteurs concernés]]))]
#let bandeau(n, petit, grand) = calque(n)[#at(0cm, 13.0cm, montre(1, block(width: 33.867cm, inset: (x: 2.4cm, y: 0.8cm), fill: nuit.transparentize(15%))[
  #text(size: 17pt, weight: "semibold", fill: rgb("#f6b08f"), tracking: 0.08em)[#upper(petit)] \
  #text(size: 34pt, weight: "bold", fill: white)[#grand]]))]
#bandeau("e-ia", [L'exercice], [Mobiliser l'IA, sous contrôle humain, pour étudier \ l'interopérabilité des données calédoniennes])
#bandeau("e-question", [Au-delà de l'exercice], [Mieux utiliser nos données \ pour comprendre nos jeunes et agir])
#calque("final")[#at(0cm, 13.2cm, montre(1, block(width: 33.867cm, inset: (x: 2.4cm, y: 0.9cm), fill: nuit.transparentize(15%))[
  #text(size: 46pt, weight: "bold", fill: white)[Comprendre pour mieux agir.]]))]

// =============================== Générique ===============================

#let boite-logo(corps, h: 2.6cm) = box(width: 6.4cm, height: h, inset: 12pt, radius: 10pt, fill: white)[#align(center + horizon)[#corps]]
#let generique(n, sur, corps) = carton(n, fill: nuit)[
  #at(2.4cm, 2.2cm, block(width: 29cm)[
    #barre #v(0.4cm)
    #text(size: 18pt, weight: "semibold", fill: rgb("#f6b08f"), tracking: 0.08em)[#upper(sur)]
    #v(0.4cm)
    #set text(fill: white)
    #corps])]

#generique("g-merci", [Remerciements])[
  #text(size: 54pt, weight: "bold")[Merci]
  #v(0.4cm)
  #text(size: 30pt)[à Adrien Sales,] \
  #text(size: 22pt, fill: rgb("#c9d3e3"))[professeur d'interopérabilité des systèmes d'information, \ Master 2 MIAGE, Université de la Nouvelle-Calédonie]
  #v(1cm)
  #grid(columns: 2, column-gutter: 0.8cm, boite-logo(logo("unc.svg", 2cm)), boite-logo(logo("iae.png", 2cm)))
]

#generique("g-sources", [Sources des données citées])[
  #set text(size: 21pt)
  Enquêtes « Bien dans mes Claquettes » 2022 et 2025 : ASS-NC pour la Province Sud, data.gouv.nc, Licence Ouverte v2.0 \
  OFDT (EnCLASS 2021) · OMS · Nations unies (base des ODD) · Global Data Barometer · \
  Sénat, rapport n° 810 (2025-2026), commission d'enquête sur les outre-mer
  #v(0.7cm)
  #grid(columns: 4, column-gutter: 0.6cm, boite-logo(logo("datagouvnc.png", 1.3cm), h: 2.4cm), boite-logo(logo("ofdt.png", 1.7cm), h: 2.4cm),
    boite-logo(logo("gdb.png", 1.0cm), h: 2.4cm), boite-logo(logo("senat.svg", 1.8cm), h: 2.4cm))
  #v(0.6cm)
  #text(size: 17pt, fill: rgb("#c9d3e3"))[Ces organismes sont cités comme sources ; ils n'ont pas participé à ce travail.]
]

#generique("g-outils", [Réalisé avec])[
  #text(size: 30pt, weight: "bold")[Claude Code (Anthropic) et ses agents] \
  #text(size: 22pt, fill: rgb("#c9d3e3"))[relecture croisée par Mistral]
  #v(0.5cm)
  #text(size: 22pt)[GitHub · Kaggle · DuckDB · Python · R et Quarto · Typst · ffmpeg]
  #v(0.5cm)
  #text(size: 20pt, fill: rgb("#c9d3e3"))[Illustrations générées avec ChatGPT · musique générée par programme \ Démonstration enregistrée sur le dépôt réel du projet]
  #v(0.7cm)
  #let b(corps) = box(width: 5.4cm, height: 2.2cm, inset: 10pt, radius: 10pt, fill: white)[#align(center + horizon)[#corps]]
  #grid(columns: 5, column-gutter: 0.5cm, b(logo("claude.svg", 0.9cm)),
    b[#box(baseline: 22%, logo("chatgpt.svg", 1.0cm)) #h(0.15cm) #text(size: 22pt, weight: "bold", fill: ink)[ChatGPT]],
    b(logo("github.png", 0.95cm)), b(logo("kaggle.svg", 1.1cm)), b(logo("mistral.png", 1.4cm)))
]

#carton("g-fin", fill: nuit)[
  #at(2.4cm, 5.4cm, block(width: 29cm)[
    #barre #v(0.6cm)
    #text(size: 44pt, weight: "bold", fill: white)[Des données ouvertes et comparables \ pour mieux comprendre notre jeunesse.]
    #v(1.2cm)
    #text(size: 24pt, fill: rgb("#c9d3e3"))[Maud Granger · Master 2 MIAGE · novembre 2026]])]
