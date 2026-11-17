# %% [hide-input]
# Bandeau de titre : même visuel que la page de titre du rapport PDF (rapport/couverture.svg, recopié dans le
# notebook par scripts/py_to_ipynb.py).
import base64

from IPython.display import HTML, display

COUVERTURE = """@@inclure:../rapport/couverture.svg@@"""
fond = "data:image/svg+xml;base64," + base64.b64encode(COUVERTURE.encode("utf-8")).decode("ascii")
display(HTML(f"""
<div style="position:relative; aspect-ratio:2/1; max-height:520px; border-radius:6px; overflow:hidden;
            background:#f7f1e4 url('{fond}') center/cover no-repeat;
            font-family:system-ui, -apple-system, 'Segoe UI', sans-serif;">
  <div style="position:absolute; left:0; bottom:0; width:54%; padding:26px 30px 28px;
              background:linear-gradient(90deg, rgba(252,252,251,0.95) 72%, rgba(252,252,251,0));">
    <div style="font-size:13px; letter-spacing:0.08em; text-transform:uppercase; font-weight:600; color:#c4501f;">
      Bien dans mes Claquettes · 2022-2025</div>
    <h1 style="margin:8px 0 10px; font-size:28px; line-height:1.18; color:#0b0b0b;">
      Santé, consommations et écrans des élèves de 3ᵉ de la province Sud</h1>
    <div style="font-size:15px; line-height:1.35; color:#52514e;">
      situés en France, dans le Pacifique et dans les ODD</div>
  </div>
</div>
"""))

# %% [markdown]
# L'enquête **« Bien dans mes Claquettes »** (BDMC) interroge tous les élèves de 3ᵉ de la province Sud
# (Nouvelle-Calédonie) : 2 481 en 2022, 2 411 en 2025. Cet article situe trois de ses thèmes, les consommations,
# les écrans, et le bien-être avec les violences, par rapport à la France, au Pacifique et aux Objectifs de
# développement durable (ODD) de l'ONU. Il se demande aussi ce que les bases internationales savent de la jeunesse
# calédonienne.
#
# **Ce qu'il faut retenir :**
#
# - **Consommations** : dès la 3ᵉ, la province Sud dépasse nettement la métropole sur le tabac, le cannabis et la
#   cigarette électronique. Sur l'alcool, elle était au même niveau en 2022.
# - **Écrans** : en 2025, près d'un quart des élèves déclarent 6 heures d'écran ou plus un jour de cours. Pour
#   l'usage problématique des réseaux sociaux, les jeunes calédoniens sont dans l'ordre de grandeur de la moyenne des
#   pays de l'enquête HBSC de l'OMS.
# - **Bien-être** : 29,4 % des élèves de 2025 sont d'accord avec la phrase « J'ai parfois envie de me faire du mal ».
#   Cette part est bien plus haute chez les élèves qui cumulent plusieurs types de violences.
# - **Nations unies** : la base ODD ne contient presque rien sur la Nouvelle-Calédonie pour ces thèmes. On y trouve
#   l'alcool consommé par les adultes (et des homicides de 2006 à 2009), mais ni le tabac, ni le suicide, ni le harcèlement à l'école, ni les violences
#   subies. BDMC comble en partie ce manque, sans mesurer les indicateurs officiels.
#
# Les comparaisons avec d'autres enquêtes donnent des **ordres de grandeur**, pas des classements : âges, années et
# questions diffèrent. Les rapprochements entre l'enquête et les autres sources sont des **associations
# observées**, pas des causes.
#
# *Données : enquêtes BDMC 2022 et 2025 de l'ASS-NC pour la province Sud [1, 2], Licence Ouverte v2.0 ; comparateurs
# publiés : OFDT [3-5], Baromètre Santé Jeune 2025 [6], base ODD de l'ONU [7], HBSC 2022 [8], UNESCO [9], Communauté
# du Pacifique [10], baromètres de la donnée ouverte [11, 12].*
#
# *Les numéros entre crochets renvoient aux références de la section 6. Les mêmes chiffres alimentent la version PDF de cet article (R, ggplot2). Analyse réalisée avec une équipe d'agents IA, dans le cadre d'un exercice de cours de
# MIAGE.*

# %% [hide-all]
import glob
import os

import duckdb
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
from IPython.display import display
from plotly.subplots import make_subplots

pio.renderers.default = "notebook"  # embarque plotly.js : graphiques visibles dans la visionneuse Kaggle, sans réseau


def trouver(nom, variable):
    """Chemin d'un fichier de données : variable d'environnement en local, dataset Kaggle sinon."""
    if os.environ.get(variable):
        return os.environ[variable] if nom == "" else os.path.join(os.environ[variable], nom)
    return glob.glob(f"/kaggle/input/**/{nom or 'bdmc.duckdb'}", recursive=True)[0]


DB = trouver("", "BDMC_DB")
EXT = lambda nom: trouver(nom, "BDMC_EXT")  # comparateurs externes (research_notes/ en local)
db = duckdb.connect(DB, read_only=True)

# Charte commune au notebook d'exploration, à l'article v0.4.0 et au rapport PDF.
INK, INK2, MUTED, GRID, AXIS, SURFACE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
EDITION = {2022: "#eb6834", 2025: "#2a78d6"}
GENRE = {"Fille": "#6250d6", "Garçon": "#1baf7a"}

pio.templates["bdmc"] = go.layout.Template(layout=dict(
    font=dict(family="system-ui, -apple-system, 'Segoe UI', sans-serif", size=13, color=INK2),
    title=dict(font=dict(size=16, color=INK), x=0, xanchor="left"),
    paper_bgcolor=SURFACE, plot_bgcolor=SURFACE,
    xaxis=dict(gridcolor=GRID, linecolor=AXIS, zeroline=False, ticks="", tickfont=dict(color=MUTED), automargin=True),
    yaxis=dict(gridcolor=GRID, linecolor=AXIS, zeroline=False, ticks="", tickfont=dict(color=INK2), automargin=True),
    legend=dict(orientation="h", x=1, xanchor="right", y=1.06, yanchor="bottom", title_text=""),
    hoverlabel=dict(bgcolor="white", bordercolor=GRID, font=dict(color=INK)),
    margin=dict(l=10, r=20, t=110, b=40),
))
pio.templates.default = "bdmc"


def virgule(v):
    return f"{v:g}".replace(".", ",")


def q(sql):
    return db.sql(sql).df()


def pct(x, d=1):
    return f"{100 * x:.{d}f} %".replace(".", ",")


def wilson(k, n, z=1.96):
    """Intervalle de confiance à 95 % d'une proportion (Wilson), comme dans le rapport PDF."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    m = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return c - m, c + m


# Les requêtes BDMC ci-dessous sont celles de scripts/export_rapport.py : le rapport PDF trace les mêmes tables.
ACCORD = "('Plutôt en accord', 'Tout à fait en accord')"
VICT = ["victime_verbale", "victime_verbale_en_ligne", "victime_physique", "victime_sexuelle"]

# %% [markdown]
# ## 1. Consommations
#
# *Repères ODD : cibles 3.a (tabac) et 3.5 (alcool, cannabis).*
#
# Les consommations sont le seul thème de BDMC qui se compare en 3ᵉ avec d'autres territoires. La note de l'OFDT sur
# l'enquête EnCLASS 2021 dans les outre-mer [3] publie, pour les élèves de 3ᵉ, quatre indicateurs proches de ceux de
# BDMC, pour la métropole, La Réunion et la Guyane. Les élèves sont dans la même classe et remplissent le
# questionnaire en établissement. Pour la Martinique, la note ne donne en 3ᵉ que des expérimentations, sur un
# échantillon qu'elle juge très peu précis. Aucun chiffre publié ne porte sur la seule 3ᵉ pour la Guadeloupe, la
# Polynésie française, Wallis-et-Futuna ou les régions françaises.

# %% [markdown]
# ### 1.1. Face à la métropole, la province Sud est plus haute sur le tabac, le cannabis et la cigarette électronique, proche sur l'alcool

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part des élèves de 3ᵉ qui ont fumé du tabac ou consommé du cannabis au cours des
#   30 derniers jours, ou qui ont déjà essayé la cigarette électronique.
# - **Sur qui** : 2 481 élèves en province Sud en 2022, 1 972 en métropole, 214 à La Réunion et 190 en Guyane en 2021.
# - **Comment lire** : le cercle en pointillés représente 100 % des élèves de 3ᵉ. Chaque bulle pleine représente la
#   part des élèves concernés dans un territoire : sa surface est proportionnelle à cette part. Plus la bulle orange
#   (province Sud) dépasse les bulles grises, plus l'écart est grand ; le rapport à la métropole est écrit sous chaque
#   produit.
# - **À garder en tête** : l'œil sous-estime les écarts de surface, d'où le rapport écrit en clair. Un an sépare les
#   deux enquêtes, et le tabac de BDMC inclut le tabac roulé et le cigare. La marge d'erreur atteint 7 points à
#   La Réunion et en Guyane (environ 200 élèves chacune), environ 2 points en province Sud et en métropole. L'alcool,
#   au même niveau dans les deux territoires, n'est pas représenté.

# %% [hide-input]
sub = q("""
UNPIVOT (SELECT edition, count(tabac_30j) AS n_tabac, sum(tabac_30j::INT) AS k_tabac,
                count(alcool_30j) AS n_alcool, sum(alcool_30j::INT) AS k_alcool,
                count(cannabis_30j) AS n_cannabis, sum(cannabis_30j::INT) AS k_cannabis,
                count(vapotage_vie) AS n_vapotage, sum(vapotage_vie::INT) AS k_vapotage
         FROM harmonise GROUP BY 1)
ON (n_tabac, k_tabac) AS tabac, (n_alcool, k_alcool) AS alcool, (n_cannabis, k_cannabis) AS cannabis,
   (n_vapotage, k_vapotage) AS vapotage
INTO NAME indicateur VALUE n, k
ORDER BY edition, indicateur
""")
sub["p"] = sub.k / sub.n
LIB = {"tabac": "Tabac, 30 jours", "cannabis": "Cannabis, 30 jours",
       "vapotage": "Cigarette électronique,<br>déjà essayée"}  # l'alcool, au même niveau, reste dans le texte
ps = sub[sub.edition == 2022].assign(territoire="Province Sud 2022")[["territoire", "indicateur", "n", "p"]]
# Tableau 3, p. 9, de la note OFDT EnCLASS 2021 en outre-mer, référence [3] (valeurs imprimées).
ofdt = pd.DataFrame({"territoire": ["Métropole 2021", "La Réunion 2021", "Guyane 2021"], "n": [1972, 214, 190],
                     "tabac": [10.2, 7.8, 5.7], "alcool": [31.8, 21.7, 41.2], "cannabis": [3.9, 5.8, 3.1],
                     "vapotage": [34.2, 46.5, 36.9]})
ofdt = ofdt.melt(["territoire", "n"], var_name="indicateur", value_name="v").assign(p=lambda d: d.v / 100).drop(columns="v")
a1 = pd.concat([ps, ofdt], ignore_index=True)
a1["bas"], a1["haut"] = wilson(a1.p * a1.n, a1.n)
a1["marge"] = (a1.haut - a1.bas) / 2
# Bulles imbriquées : l'aire de chaque bulle est proportionnelle à la part d'élèves (rayon = racine de la part),
# avec la même échelle pour les trois produits ; le cercle en pointillés vaut 100 %.
BULLE = {"Province Sud 2022": EDITION[2022], "Métropole 2021": INK2, "La Réunion 2021": "#9a988f", "Guyane 2021": "#cfcdc5"}
ORANGE_TEXTE = "#c4501f"
R100, PAS, Y0 = 10.0, 40.0, 30.0
# Disposition en triangle : tabac et cigarette électronique en haut, cannabis centré en dessous.
POS = {"tabac": (R100, Y0), "vapotage": (R100 + PAS, Y0), "cannabis": (R100 + PAS / 2, 0.0)}
fig = go.Figure()
for ind, lib in LIB.items():
    cx, y0 = POS[ind]
    d = a1[a1.indicateur == ind].set_index("territoire")
    fig.add_shape(type="circle", x0=cx - R100, x1=cx + R100, y0=y0, y1=y0 + 2 * R100, fillcolor="white",
                  line=dict(color="#a8a69d", width=1, dash="dot"))
    fig.add_annotation(x=cx, y=y0 + 2 * R100 - 1.2, yanchor="top", showarrow=False, text="100 % des élèves de 3ᵉ",
                       font=dict(size=11, color=MUTED))
    ordre = d.p.sort_values(ascending=False).index
    for t in ordre:  # la plus grande bulle d'abord, donc derrière
        r = R100 * np.sqrt(d.p[t])
        fig.add_shape(type="circle", x0=cx - r, x1=cx + r, y0=y0, y1=y0 + 2 * r, fillcolor=BULLE[t],
                      line=dict(color="white", width=1.5))
    # Étiquettes à droite, à la hauteur du sommet de chaque bulle, écartées si elles se chevauchent.
    hauts = [y0 + 2 * R100 * np.sqrt(d.p[t]) for t in ordre]
    ys = hauts[:]
    for j in range(1, len(ys)):
        ys[j] = min(ys[j], ys[j - 1] - 2.3)
    xe = cx + R100 + 0.6
    for t, h, y in zip(ordre, hauts, ys):
        nom = t.rsplit(" ", 1)[0]
        fig.add_shape(type="line", x0=cx, x1=xe, y0=h, y1=h, line=dict(color=BULLE[t] if t != "Guyane 2021" else "#a8a69d", width=1))
        if abs(y - h) > 0.01:
            fig.add_shape(type="line", x0=xe, x1=xe + 0.4, y0=h, y1=y, line=dict(color=AXIS, width=1))
        sud = t.startswith("Province")
        fig.add_annotation(x=xe + 0.5, y=y, xanchor="left", showarrow=False,
                           text=f"<b>{nom} {pct(d.p[t])}</b>" if sud else f"{nom} {pct(d.p[t])}",
                           font=dict(size=12, color=ORANGE_TEXTE if sud else INK2))
    # Survol : un point invisible au sommet de chaque bulle donne la valeur, la marge et l'effectif.
    fig.add_scatter(x=[cx] * len(ordre), y=hauts, mode="markers", marker=dict(size=14, opacity=0), showlegend=False,
                    customdata=np.stack([[t for t in ordre], [pct(d.p[t]) for t in ordre], [pct(d.marge[t]) for t in ordre],
                                         [f"{int(d.n[t]):,}".replace(",", " ") for t in ordre]], axis=-1),
                    hovertemplate="%{customdata[0]} : %{customdata[1]} (± %{customdata[2]}), %{customdata[3]} élèves<extra></extra>")
    fig.add_annotation(x=cx - R100, y=y0 + 2 * R100 + 1.2, xanchor="left", yanchor="bottom", showarrow=False, align="left",
                       text=f"<b>{lib}</b>", font=dict(size=14, color=INK))
    ratio = d.p["Province Sud 2022"] / d.p["Métropole 2021"]
    fig.add_annotation(x=cx, y=y0 - 1.0, yanchor="top", showarrow=False, text=f"<b>{virgule(round(ratio, 1))} fois</b> la métropole",
                       font=dict(size=14, color=ORANGE_TEXTE))
fig.update_xaxes(visible=False, range=[-0.5, PAS + 2 * R100 + 17])
fig.update_yaxes(visible=False, range=[-3.5, Y0 + 2 * R100 + 7], scaleanchor="x", scaleratio=1)
fig.update_layout(height=640, margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
fig.show()

# %% [markdown]
# *Figure 1. – Tabac, cannabis et cigarette électronique chez les élèves de 3ᵉ, province Sud et territoires publiés
# par l'OFDT.*
#
# *Sources : enquête BDMC 2022 [1] (n = 2 481) ; OFDT, EnCLASS 2021 [3], tableau 3, p. 9 (n = 1 972, 214, 190). Aire des
# bulles proportionnelle à la part d'élèves ; cercle en pointillés = 100 %. Marge d'erreur à 95 % (Wilson) : jusqu'à
# 7 points à La Réunion et en Guyane, environ 2 points en province Sud et en métropole ; sans doute plus large pour les
# échantillons en grappes de l'OFDT.*

# %% [hide-input]
display(a1.assign(p=lambda d: (100 * d.p).round(1), marge=lambda d: (100 * d.marge).round(1))[["territoire", "indicateur", "n", "p", "marge"]])
sub.assign(p=lambda d: (100 * d.p).round(1))

# %% [markdown]
# En 2022, la province Sud dépasse nettement la métropole sur le tabac (26,2 % contre 10,2 %), le cannabis (14,4 %
# contre 3,9 %) et la cigarette électronique (60,3 % contre 34,2 %). Sur l'alcool, les deux niveaux sont proches
# (32,0 % et 31,8 %). L'écart du cannabis se retrouve en 2025 : 10,1 % en province Sud contre 3,3 % en 3ᵉ dans
# l'Hexagone en 2024 (EnCLASS 2024 [4], étiquette de la figure 9). BDMC interroge les élèves plus tôt dans leur année de 3ᵉ que l'enquête de l'OFDT : si les
# consommations augmentent en cours d'année, les niveaux de BDMC pourraient être sous-estimés, sans que l'effet soit
# chiffrable. Les écarts sur le tabac, le cannabis et la cigarette électronique n'en seraient que plus nets, et
# l'alcool pourrait être au même niveau ou un peu plus haut qu'en métropole.
#
# **Et à 17 ans ?** L'enquête ESCAPAD de l'OFDT [5] est la seule à interroger les jeunes de 17 ans en
# Nouvelle-Calédonie et dans l'Hexagone, mais pas la même année : 2023 en Nouvelle-Calédonie (360 jeunes), 2022
# dans l'Hexagone (tableau 6).
# L'alcool au cours des 30 derniers jours y vaut 65,1 % en Nouvelle-Calédonie contre 58,6 % dans l'Hexagone, et le
# cannabis 29,2 % contre 13,9 % ; l'OFDT juge ces deux écarts significatifs. En 3ᵉ, l'alcool n'est pas plus élevé
# en province Sud ; à 17 ans, il l'est. Cela suggère que l'alcool progresse plus vite entre 14 et 17 ans en
# Nouvelle-Calédonie, à moins que le calendrier scolaire n'explique l'écart en 3ᵉ ou que l'année d'écart entre les
# deux collectes n'explique celui à 17 ans. Ce n'est qu'une hypothèse : ce ne sont ni les
# mêmes jeunes, ni la même enquête, ni le même territoire (toute la Nouvelle-Calédonie à 17 ans).
#
# **Dans le Pacifique français**, le seul tableau publié porte sur des tranches d'âge plus larges, sans la 3ᵉ. Le
# rapport du Baromètre Santé Jeune 2025 de l'ASS-NC [6] donne :
#
# | % | Nouvelle-Calédonie (13-18 ans, 2025) | Polynésie française (13-17 ans, 2024) | Wallis-et-Futuna (13-17 ans, 2023) |
# |---|---|---|---|
# | Tabac, 30 jours | 24 | 14 | 44 |
# | Alcool, 30 jours | 29 | 34 | 47 |
# | Cannabis, vie entière | 28 | 24 | 7 |
#
# *Source : rapport BSJ 2025 [6], p. 56 (tabac), 69 (alcool) et 83 (cannabis), qui reprend les enquêtes GSHS de l'OMS
# pour la Polynésie et Wallis.* Ces chiffres situent le contexte et ne se comparent pas directement à la 3ᵉ de la
# province Sud.

# %% [markdown]
# ### 1.2. Repère ONU : l'alcool consommé par les adultes (cible 3.5)

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : l'indicateur ODD 3.5.2, les litres d'alcool pur consommés par an et par habitant de
#   15 ans ou plus, de 2010 à 2024.
# - **Sur qui** : toute la population adulte de chaque territoire, pas les élèves.
# - **Comment lire** : la courbe bleue est la Nouvelle-Calédonie, les courbes grises les territoires de comparaison.
# - **À garder en tête** : ce sont des estimations modélisées par l'OMS. Les valeurs 2024 sont identiques à celles de
#   2023 pour tous ces territoires, ce qui suggère une estimation reportée.

# %% [hide-input]
onu = pd.read_csv(EXT("onu_sdg_extrait.csv"))
NOMS = {"New Caledonia": "Nouvelle-Calédonie", "France": "France", "Réunion": "La Réunion", "Martinique": "Martinique",
        "French Polynesia": "Polynésie française", "New Zealand": "Nouvelle-Zélande", "World": "Monde"}
alc = onu[(onu.serie == "SH_ALC_CONSPT") & (onu.sexe == "BOTHSEX") & (onu.annee >= 2010) & onu.zone.isin(NOMS)].copy()
alc["zone"] = alc.zone.map(NOMS)
fin = alc[alc.annee == alc.annee.max()].sort_values("valeur").copy()
y = fin.valeur.to_list()
for i in range(1, len(y)):  # écarte les étiquettes de fin de courbe pour qu'elles ne se chevauchent pas
    y[i] = max(y[i], y[i - 1] + 0.62)
fin["y_etiq"] = y
fig = go.Figure()
for zone, d in alc.sort_values("annee").groupby("zone"):
    nc = zone == "Nouvelle-Calédonie"
    fig.add_scatter(x=d.annee, y=d.valeur, mode="lines", name=zone, showlegend=False,
                    line=dict(color=EDITION[2025] if nc else AXIS, width=3 if nc else 1.5),
                    hovertemplate=zone + ", %{x} : %{y:.2f} litres<extra></extra>")
for _, r in fin.iterrows():
    nc = r.zone == "Nouvelle-Calédonie"
    fig.add_annotation(x=r.annee, y=r.y_etiq, xanchor="left", xshift=8, showarrow=False,
                       text=("<b>%s  %s</b>" if nc else "%s  %s") % (r.zone, virgule(round(r.valeur, 1))),
                       font=dict(size=11, color=EDITION[2025] if nc else INK2))
fig.update_xaxes(tickvals=list(range(2010, 2025, 2)), range=[2009.5, 2028.5], showgrid=False)
fig.update_yaxes(title="litres d'alcool pur par habitant de 15 ans ou plus", rangemode="tozero")
fig.update_layout(height=400, margin=dict(t=30))
fig.show()

# %% [markdown]
# *Figure 2. – Alcool pur consommé par habitant de 15 ans ou plus, 2010-2024 (indicateur ODD 3.5.2).*
#
# *Source : ONU, base mondiale des indicateurs ODD [7], indicateur 3.5.2, série `SH_ALC_CONSPT`
# (estimations modélisées par l'OMS, GISAH), extraite le 8 novembre 2026. Valeurs 2024 identiques à 2023 pour tous
# ces territoires : estimation reportée probable. Adultes, pas élèves : repère de contexte, pas comparaison.*

# %% [hide-input]
display(alc[alc.zone == "Nouvelle-Calédonie"][["annee", "valeur"]].T)
fin[["zone", "annee", "valeur"]].sort_values("valeur", ascending=False)

# %% [markdown]
# Selon ces estimations, la Nouvelle-Calédonie compte 8,19 litres d'alcool pur par adulte en 2024, contre 11,19 en
# France et 10,55 à La Réunion ; elle était de 10,32 litres en 2010. Cela va dans le sens du constat en 3ᵉ, où l'alcool n'est pas plus
# élevé qu'en métropole, mais ne dit rien des élèves : populations, mesures et années diffèrent. C'est le seul
# indicateur ODD de la base de l'ONU qui touche aux consommations pour la Nouvelle-Calédonie (voir la section 4).


# %% [markdown]
# ## 2. Écrans
#
# *Repère ODD : aucun indicateur ODD ne porte sur les écrans. Le thème ne se rattache qu'à la santé mentale
# (cible 3.4), comme contexte.*
#
# BDMC a posé pour la première fois en 2025 deux questions sur le temps d'écran par jour, un jour de cours (SD1) et
# un jour de week-end ou de vacances (SD2). Elles n'existent pas en 2022 : aucune évolution n'est mesurable.

# %% [markdown]
# ### 2.1. Près d'un quart des élèves déclarent 6 heures ou plus d'écran un jour de cours

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le temps d'écran quotidien déclaré par l'élève, tous usages confondus.
# - **Sur qui** : les filles et les garçons de 2025 (effectifs entre parenthèses) ; les 13 élèves ayant répondu
#   « Autre » et les non-réponses sont écartés.
# - **Comment lire** : chaque barre totalise 100 %. Plus la couleur est foncée, plus le temps d'écran est long.
# - **À garder en tête** : les classes n'ont pas la même largeur dans les deux panneaux. C'est un temps déclaré, pas
#   mesuré.

# %% [hide-input]
ecr = q("""
SELECT h.genre, q.question, q.modalite, count(*) AS n
FROM (SELECT '2025-' || IDENTIFIANT AS id_eleve, 'SD1' AS question, SD1 AS modalite FROM reponse_2025
      UNION ALL SELECT '2025-' || IDENTIFIANT, 'SD2', SD2 FROM reponse_2025) q
JOIN harmonise h USING (id_eleve)
WHERE q.modalite IS NOT NULL AND h.genre IN ('Fille', 'Garçon')
GROUP BY 1, 2, 3 ORDER BY 1, 2, 3
""")
# Réponses ponctuelles du questionnaire (« Moins d'1h », « 1h », « 2h »…) : les classes reprennent ces réponses.
CLASSES = {"SD1": {"Moins d'1h": "Moins d'1 h ou 1 h", "1h": "Moins d'1 h ou 1 h", "2h": "2 h ou 3 h",
                   "3h": "2 h ou 3 h", "4h": "4 h ou 5 h", "5h": "4 h ou 5 h", "6h ou plus": "6 h ou plus"},
           "SD2": {"Moins de 2h": "Moins de 4 h", "2h à 4h": "Moins de 4 h", "4h à 6h": "4 à 8 h", "6h à 8h": "4 à 8 h",
                   "8h à 10h": "8 à 10 h", "Plus de 10h": "Plus de 10 h"}}
SEQ4 = ["#cfe0f8", "#86b6ef", "#2a78d6", "#104281"]
ecr["classe"] = [CLASSES[qq][m] for qq, m in zip(ecr.question, ecr.modalite)]
e = ecr.groupby(["question", "genre", "classe"], as_index=False).n.sum()
e["tot"] = e.groupby(["question", "genre"]).n.transform("sum")
e["p"] = e.n / e.tot
TITRES = {"SD1": "Jours de cours : temps d'écran par jour", "SD2": "Week-end et vacances : temps d'écran par jour"}
fig = make_subplots(rows=2, cols=1, subplot_titles=list(TITRES.values()), vertical_spacing=0.28)
for r, qq in enumerate(TITRES, 1):
    for i, cl in enumerate(dict.fromkeys(CLASSES[qq].values())):
        d = e[(e.question == qq) & (e.classe == cl)].sort_values("genre", ascending=False)
        fig.add_bar(x=d.p, y=[f"{g}s ({t:,})".replace(",", " ") for g, t in zip(d.genre, d.tot)], orientation="h",
                    name=cl, legendgroup=qq, legendgrouptitle_text=None, showlegend=True,
                    marker=dict(color=SEQ4[i], line=dict(color=SURFACE, width=1.5)),
                    text=[pct(p) if p >= 0.06 else "" for p in d.p], textposition="inside", insidetextanchor="middle",
                    textfont=dict(size=11, color=INK if i < 2 else "white"),
                    hovertemplate=cl + " : %{x:.1%}<extra></extra>", row=r, col=1)
fig.update_layout(barmode="stack", height=520, legend=dict(orientation="h", y=-0.08, yanchor="top", x=0, xanchor="left", traceorder="grouped"),
                  margin=dict(t=50, b=90))
fig.update_xaxes(tickformat=".0%", range=[0, 1], showgrid=False)
fig.update_annotations(font=dict(size=13, color=INK), x=0, xanchor="left")
fig.show()

# %% [markdown]
# *Figure 3. – Temps d'écran déclaré par les élèves de 3ᵉ en 2025, selon le genre.*
#
# *Source : enquête BDMC 2025 [2], questions SD1 et SD2, élèves ayant répondu « fille » ou « garçon »
# (effectifs entre parenthèses ; 13 « autre » et 13 non-réponses écartés). Temps déclaré par l'élève, non mesuré.
# Question non posée en 2022 : aucune évolution n'est mesurable.*

# %% [hide-input]
tous = q("SELECT count(SD1) AS n, avg((SD1 = '6h ou plus')::INT) AS six_h_ou_plus, avg((SD1 NOT IN ('Moins d''1h', '1h'))::INT) AS deux_h_ou_plus FROM reponse_2025")
display(tous)
six = e[(e.question == "SD1") & (e.classe == "6 h ou plus")].set_index("genre")
ecart = six.p["Fille"] - six.p["Garçon"]
se = np.sqrt(sum(six.p[g] * (1 - six.p[g]) / six.tot[g] for g in GENRE))
print(f"6 h ou plus, filles - garçons : {ecart:.3f} [{ecart - 1.96 * se:.3f} ; {ecart + 1.96 * se:.3f}]")
e.pivot_table(index=["question", "classe"], columns="genre", values="p").round(3)

# %% [markdown]
# Sur l'ensemble des répondants de 2025, 24,2 % déclarent 6 heures d'écran ou plus un jour de cours, et 78,5 % au
# moins 2 heures. L'écart entre filles et garçons sur la classe « 6 h ou plus » (25 % contre 23 %) n'est pas significatif :
# son intervalle de confiance à 95 % contient 0.
#
# BDMC ne mesure pas l'usage problématique des réseaux sociaux. Pour
# situer la Nouvelle-Calédonie, on passe par le Baromètre Santé Jeune (BSJ) 2025 de l'ASS-NC [6], qui utilise la même
# échelle que l'enquête internationale HBSC coordonnée par l'OMS [8] : la *Social Media Disorder Scale*, neuf questions
# en oui ou non, avec un usage dit problématique à partir de six « oui ».

# %% [markdown]
# ### 2.2. Usage problématique des réseaux sociaux : proche de la moyenne des pays HBSC

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part des jeunes en usage problématique des réseaux sociaux (au moins 6 symptômes sur 9).
# - **Sur qui** : les 10-18 ans de toute la Nouvelle-Calédonie en 2025 (BSJ), les élèves de 11, 13 et 15 ans de France
#   et la moyenne de 44 pays et régions en 2022 (HBSC).
# - **Comment lire** : chaque ligne est un groupe d'âge ; les points violets sont les filles, les verts les garçons,
#   les losanges l'ensemble.
# - **À garder en tête** : même échelle, mais ni les mêmes âges ni la même année (2025 contre 2022). Ce sont des valeurs
#   publiées, sans intervalle de confiance : un ordre de grandeur, pas un classement.

# %% [hide-input]
s = pd.read_csv(EXT("smds_comparaison.csv"))
s["panneau"] = s.territoire + " · " + s.source
PANNEAUX = ["Nouvelle-Calédonie · BSJ 2025 (ASS-NC)", "France · HBSC 2022 (OMS Europe)", "Moyenne HBSC · HBSC 2022 (OMS Europe)"]
AGES = {"Nouvelle-Calédonie · BSJ 2025 (ASS-NC)": ["10-12 ans", "13-15 ans", "16-18 ans", "10-18 ans"]}
STYLE = {"Fille": ("Filles", GENRE["Fille"], "circle", "top center"),
         "Garçon": ("Garçons", GENRE["Garçon"], "circle", "bottom center"),
         "Ensemble": ("Ensemble", INK2, "diamond", "top center")}
lignes = [len(AGES.get(p, ["11 ans", "13 ans", "15 ans"])) for p in PANNEAUX]
fig = make_subplots(rows=3, cols=1, shared_xaxes=True, row_heights=lignes, vertical_spacing=0.09,
                    subplot_titles=PANNEAUX)
for r, p in enumerate(PANNEAUX, 1):
    d = s[s.panneau == p]
    ages = AGES.get(p, ["11 ans", "13 ans", "15 ans"])
    for age in ages:  # trait gris entre filles et garçons
        v = d[(d.age == age) & d.sexe.isin(["Fille", "Garçon"])].valeur_pct
        if len(v) == 2:
            fig.add_scatter(x=v / 100, y=[age, age], mode="lines", line=dict(color=AXIS, width=2),
                            showlegend=False, hoverinfo="skip", row=r, col=1)
    for sexe, (nom, couleur, symbole, pos) in STYLE.items():
        e = d[d.sexe == sexe]
        detaille = e.age.map(lambda a: d[d.age == a].shape[0] > 1).to_numpy()
        # L'ensemble d'une ligne où le sexe est détaillé s'étiquette à droite du point le plus haut de la ligne.
        texte = ["" if sexe == "Ensemble" and x else virgule(v) for v, x in zip(e.valeur_pct, detaille)]
        if sexe == "Ensemble" and detaille.any():
            droite = e[detaille].age.map(lambda a: d[d.age == a].valeur_pct.max())
            fig.add_scatter(x=(droite + 0.6) / 100, y=e[detaille].age, mode="text", showlegend=False, hoverinfo="skip",
                            text=[f"ensemble {virgule(v)}" for v in e[detaille].valeur_pct], textposition="middle right",
                            textfont=dict(size=11, color=couleur), cliponaxis=False, row=r, col=1)
        fig.add_scatter(x=e.valeur_pct / 100, y=e.age, mode="markers+text", name=nom, legendgroup=nom,
                        showlegend=(r == 3), text=texte, textposition=pos,
                        textfont=dict(size=11, color=couleur), cliponaxis=False,
                        marker=dict(size=11 if symbole == "diamond" else 10, color=couleur, symbol=symbole,
                                    line=dict(color=SURFACE, width=2)),
                        customdata=e[["age", "precision"]],
                        hovertemplate=p + "<br>%{customdata[0]}, " + nom.lower() + " : %{x:.1%}<br>%{customdata[1]}<extra></extra>",
                        row=r, col=1)
    fig.update_yaxes(categoryorder="array", categoryarray=ages[::-1], showgrid=False, row=r, col=1)
fig.update_xaxes(range=[0, 0.2], tickformat=".0%", row=3, col=1, title="part des jeunes interrogés")
fig.update_xaxes(range=[0, 0.2], tickformat=".0%")
fig.update_annotations(font=dict(size=13, color=INK), x=0, xanchor="left")
fig.update_layout(height=580, margin=dict(t=70))
fig.show()

# %% [markdown]
# *Figure 4. – Part des jeunes en usage problématique des réseaux sociaux (au moins 6 symptômes sur 9, échelle
# SMDS).*
#
# *Sources : rapport du Baromètre Santé Jeune 2025 [6] (10-18 ans, toute la Nouvelle-Calédonie) ; OMS Europe, HBSC
# 2021/2022, vol. 6 [8], annexe p. 26-27 (élèves de 11, 13 et 15 ans ; moyenne de 44 pays et régions). Valeurs
# publiées, sans intervalle de confiance.*

# %% [hide-input]
s[["territoire", "source", "age", "sexe", "valeur_pct", "precision"]]

# %% [markdown]
# Chez les 13-15 ans calédoniens, 14 % sont en usage problématique, un peu au-dessus de la moyenne HBSC à 13 ans
# (12 %) et à 15 ans (11 %) : un écart de 2 à 3 points, non testable sans intervalles. À 13 ans, la France compte
# 14 % des filles et 8 % des garçons. Pour les 10-18 ans calédoniens, les valeurs des filles et des garçons sont
# proches (13 % et 12 % ; 12,5 % pour l'ensemble d'après une figure du rapport, 12 % dans son texte), alors que
# HBSC publie un écart net à 13 et 15 ans (16 % contre 9 %, 14 % contre 8 % en moyenne). Les tranches d'âge
# n'étant pas les mêmes, on ne peut pas dire que l'écart entre filles et garçons est plus faible en Nouvelle-
# Calédonie.
#
# Les deux enquêtes interrogent des élèves en classe, en 2025 pour le BSJ et en 2022 pour HBSC. Aucun des deux
# rapports ne précise si le pourcentage porte sur tous les élèves ou sur les seuls utilisateurs de réseaux
# sociaux. Les 16-18 ans calédoniens n'ont pas d'équivalent HBSC. Les élèves de 3ᵉ de la province Sud (14-15 ans)
# tombent dans la tranche 13-15 ans du BSJ, mais celle-ci couvre toute la Nouvelle-Calédonie et d'autres classes :
# le rattachement reste indicatif, et BDMC ne pose pas ces questions. Le CSV ouvert du BSJ ne reproduit pas
# exactement les chiffres publiés : seuls ceux-ci sont repris.


# %% [markdown]
# ## 3. Bien-être et violences
#
# *Repères ODD : cible 3.4 (santé mentale) pour le bien-être ; cibles 4.a (cadre scolaire sûr) et 16.1 (réduire
# les violences) pour les violences.*
#
# BDMC n'utilise qu'une échelle standard de bien-être, celle d'estime de soi de Rosenberg. Ses autres questions
# sont des phrases auxquelles l'élève dit adhérer ou non. En 2025, sur 2 408 élèves, 73,3 % sont plutôt ou tout à
# fait d'accord avec « Je me sens utile ; je suis satisfait(e) de ma vie », et 29,4 % avec « J'ai parfois envie de me
# faire du mal ». Ces questions ne sont posées qu'en 2025 : elles ne se comparent pas à 2022. Elles prennent leur
# sens quand on les croise avec les violences subies.

# %% [markdown]
# ### 3.1. Le bien-être est plus bas quand les violences se cumulent

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le score moyen d'estime de soi (Rosenberg, de 10 à 40) et la part d'élèves d'accord avec
#   la phrase « J'ai parfois envie de me faire du mal », selon le nombre de types de violences subies en 12 mois
#   (verbale, verbale en ligne, physique, sexuelle).
# - **Sur qui** : les 2 394 filles et garçons de 2025 qui ont répondu à ces questions.
# - **Comment lire** : chaque point est une moyenne ou une part, avec son intervalle de confiance à 95 %. Un bien-être
#   plus bas se lit par un score qui baisse (panneau de gauche) et une part d'accord qui monte (panneau de droite).
# - **À garder en tête** : quatre types de violences sont comptés, sans tenir compte de leur fréquence. L'enquête
#   observe une seule fois chaque élève : c'est une association, pas un lien de cause.

# %% [hide-input]
nb = " + ".join(f"coalesce(h.{v} <> 'Jamais', true)::INT" for v in VICT)
bv = q(f"""
WITH s AS (SELECT '2025-' || IDENTIFIANT AS id_eleve, * FROM reponse_2025),
l AS (SELECT id_eleve, item, CASE v WHEN 'Tout à fait en désaccord' THEN 1 WHEN 'Plutôt en désaccord' THEN 2
                                    WHEN 'Plutôt en accord' THEN 3 WHEN 'Tout à fait en accord' THEN 4 END AS v
      FROM s UNPIVOT (v FOR item IN (SM1a, SM1b, SM1c, SM1d, SM1e, SM1f, SM1g, SM1h, SM1i, SM1j))),
e AS (SELECT id_eleve, sum(CASE WHEN item IN ('SM1c', 'SM1e', 'SM1h', 'SM1i', 'SM1j') THEN 5 - v ELSE v END) AS score
      FROM l GROUP BY 1 HAVING count(v) = 10),
b AS (SELECT h.genre, least({nb}, 3) AS nb_violences, e.score, s.SM2g IN {ACCORD} AS mal_soi
      FROM s JOIN harmonise h USING (id_eleve) LEFT JOIN e USING (id_eleve)
      WHERE s.SM2g IS NOT NULL AND h.victime_verbale IS NOT NULL AND h.genre IN ('Fille', 'Garçon'))
SELECT genre, nb_violences, count(score) AS n_score, avg(score) AS score_moyen, stddev_samp(score) AS score_et,
       count(*) AS n_mal_soi, sum(mal_soi::INT) AS k_mal_soi
FROM b GROUP BY 1, 2 ORDER BY 1, 2
""")
bv["x"] = bv.nb_violences.map({0: "Aucune", 1: "1 type", 2: "2 types", 3: "3 ou 4 types"})
bv["se"] = 1.96 * bv.score_et / np.sqrt(bv.n_score)
bv["p"] = bv.k_mal_soi / bv.n_mal_soi
bv["bas"], bv["haut"] = wilson(bv.k_mal_soi, bv.n_mal_soi)
fig = make_subplots(rows=1, cols=2, horizontal_spacing=0.12,
                    subplot_titles=["Score moyen d'estime de soi (10 à 40)", "« J'ai parfois envie de me faire du mal »"])
for genre, c in GENRE.items():
    s = bv[bv.genre == genre]
    fig.add_scatter(x=s.x, y=s.score_moyen, name=genre + "s", mode="lines+markers", legendgroup=genre,
                    line=dict(color=c, width=2), marker=dict(size=9, color=c, line=dict(color=SURFACE, width=2)),
                    error_y=dict(type="data", array=s.se, color=c, thickness=1.25, width=0), customdata=s.n_score,
                    hovertemplate=genre + "s, %{x} : score moyen %{y:.1f}, %{customdata} élèves<extra></extra>", row=1, col=1)
    fig.add_scatter(x=s.x, y=s.p, name=genre + "s", mode="lines+markers", legendgroup=genre, showlegend=False,
                    line=dict(color=c, width=2), marker=dict(size=9, color=c, line=dict(color=SURFACE, width=2)),
                    error_y=dict(type="data", array=s.haut - s.p, arrayminus=s.p - s.bas, color=c, thickness=1.25, width=0),
                    customdata=s.n_mal_soi,
                    hovertemplate=genre + "s, %{x} : %{y:.1%}, %{customdata} élèves<extra></extra>", row=1, col=2)
fig.update_xaxes(title="types de violences subies en 12 mois")
fig.update_yaxes(range=[20, 32], col=1)
fig.update_yaxes(tickformat=".0%", rangemode="tozero", col=2)
fig.update_annotations(font=dict(size=13, color=INK))
fig.update_layout(height=430, margin=dict(t=70))
fig.show()

# %% [markdown]
# *Figure 5. – Estime de soi et envie de se faire du mal selon le nombre de types de violences subies, 2025.*
#
# *Types de violences subies en 12 mois : verbale, verbale en ligne, physique, sexuelle. Traits : intervalle de
# confiance à 95 %. Source : enquête BDMC 2025 [2], 2 394 filles et garçons. Association observée une seule
# fois : pas un lien de cause.*

# %% [hide-input]
bv[["genre", "x", "n_score", "score_moyen", "n_mal_soi", "p", "bas", "haut"]].round(3)

# %% [markdown]
# Chez les filles, 27,7 % de celles qui ne déclarent aucune violence sont d'accord avec « J'ai parfois envie de me
# faire du mal », contre 71,0 % de celles qui en déclarent 3 ou 4 types. Chez les garçons, ces parts sont de 13,8 %
# et 42,3 %. Chez les filles, le score d'estime de soi baisse globalement avec le nombre de violences, mais l'écart
# entre 1 et 2 types n'est pas significatif ; la part d'envie de se faire du mal, elle, augmente nettement à chaque
# palier. Chez les garçons, rien ne change entre 1 et 2 types, et seul le palier « 3 ou 4 types » se détache. L'axe du score est resserré entre 20 et 32.
# L'enquête ne dit pas ce qui vient en premier : une violence peut abîmer le bien-être, et un mal-être peut aussi
# exposer davantage ou faire déclarer davantage.
#
# *Pour un élève concerné, en parler à un adulte de confiance ou à l'infirmerie du collège peut aider.*
#
# **Situer ces chiffres ?** Aucune autre enquête ne pose les mêmes questions. Le Baromètre Santé Jeune 2025 (BSJ) [6]
# et les enquêtes de l'OMS en Polynésie française et à Wallis-et-Futuna (GSHS, citées d'après [6]) mesurent les idées suicidaires
# sérieuses et les tentatives de suicide au cours des 12 derniers mois, que BDMC ne mesure pas :
#
# | % | Nouvelle-Calédonie (13-18 ans, 2025) | Polynésie française (13-17 ans, 2024) | Wallis-et-Futuna (13-17 ans, 2023) |
# |---|---|---|---|
# | A sérieusement envisagé de se suicider | 14 | 19 | 25 |
# | A fait une tentative de suicide | 8 | 19 | 22 |
#
# *Source : rapport du Baromètre Santé Jeune 2025 [6], p. 101-102, qui reprend les enquêtes GSHS pour la Polynésie et
# Wallis.*
#
# Ces chiffres ne se comparent pas aux 29,4 % de BDMC : « envie de me faire du mal » n'est pas une idée suicidaire,
# et les âges diffèrent. Ils ne permettent pas non plus de classer les trois territoires : les tranches d'âge
# (13-18 et 13-17 ans), les années et les enquêtes diffèrent. Ils rappellent seulement que la santé mentale des adolescents est un enjeu partagé dans le
# Pacifique français. Pour la même raison, on ne peut pas écrire que les jeunes calédoniens vont plus mal ou mieux
# que les jeunes de l'Hexagone : aucune question commune ne le permet.

# %% [markdown]
# ## 4. La Nouvelle-Calédonie dans les données des Nations unies
#
# Les ODD sont suivis par une base mondiale d'indicateurs, tenue par la Division de statistique de l'ONU [7]. Que
# contient-elle sur la Nouvelle-Calédonie, comparée à la France, aux autres outre-mer et à ses voisins du Pacifique ?
# Le nombre d'observations disponibles par objectif donne une première réponse.

# %% [markdown]
# ### 4.1. Ce que la base ODD de l'ONU contient sur chaque territoire

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le nombre d'observations (une valeur pour un indicateur, une année et un sous-groupe)
#   de la base ODD de l'ONU, pour chacun des 17 objectifs.
# - **Sur qui** : la Nouvelle-Calédonie, les autres outre-mer français, la France et quatre pays du Pacifique.
# - **Comment lire** : plus la case est foncée, plus la base contient de valeurs. L'échelle des couleurs est
#   logarithmique.
# - **À garder en tête** : c'est un compte d'observations, pas d'indicateurs : une série longue pèse plus qu'une
#   série courte.

# %% [hide-input]
dispo = pd.read_csv(EXT("onu_sdg_disponibilite.csv"))
ODD = ["1 Pauvreté", "2 Faim", "3 Santé", "4 Éducation", "5 Égalité des genres", "6 Eau", "7 Énergie", "8 Travail",
       "9 Industrie", "10 Inégalités", "11 Villes", "12 Consommation", "13 Climat", "14 Océans", "15 Terre",
       "16 Paix, justice", "17 Partenariats"]
TZ = {"New Caledonia": "Nouvelle-Calédonie", "French Polynesia": "Polynésie fr.", "Wallis and Futuna": "Wallis-et-Futuna",
      "Réunion": "La Réunion", "Guadeloupe": "Guadeloupe", "Martinique": "Martinique", "French Guiana": "Guyane",
      "Mayotte": "Mayotte", "France": "France", "Fiji": "Fidji", "Vanuatu": "Vanuatu", "Australia": "Australie",
      "New Zealand": "Nouvelle-Zélande"}
m = dispo.pivot(index="zone", columns="objectif", values="observations").loc[list(TZ)]
PALIERS = [0, 30, 150, 1500, 4000]
echelle = [[np.log1p(v) / np.log1p(4000), c] for v, c in zip(PALIERS, ["#f3f2ee"] + SEQ4)]
fig = go.Figure(go.Heatmap(z=np.log1p(m.to_numpy()), x=ODD, y=list(TZ.values()), zmin=0, zmax=np.log1p(4000),
                           colorscale=echelle, showscale=False, xgap=2, ygap=2, customdata=m.to_numpy(),
                           hovertemplate="%{y}, objectif %{x} : %{customdata} observations<extra></extra>"))
for i, zone in enumerate(TZ.values()):
    for j, o in enumerate(ODD):
        v = int(m.iloc[i, j])
        fig.add_annotation(x=o, y=zone, text=f"{v:,}".replace(",", " "), showarrow=False,
                           font=dict(size=9, color="white" if v > 400 else INK2))
fig.update_xaxes(side="top", tickangle=-40, showgrid=False, tickfont=dict(color=INK2))
fig.update_yaxes(autorange="reversed", showgrid=False, ticktext=[f"<b>{z}</b>" if z == "Nouvelle-Calédonie" else z
                 for z in TZ.values()], tickvals=list(TZ.values()))
fig.update_layout(height=560, margin=dict(t=150))
fig.show()

# %% [markdown]
# *Figure 6. – Observations disponibles dans la base ODD de l'ONU, par objectif et par territoire.*
#
# *Source : nombre d'observations de la base mondiale des indicateurs ODD [7], par objectif (requête `Goal/Data`,
# 8 novembre 2026). Un compte d'observations, pas d'indicateurs : une série longue pèse plus qu'une
# série courte. Échelle des couleurs logarithmique.*

# %% [hide-input]
m.loc[["New Caledonia", "France", "French Polynesia", "Wallis and Futuna", "Réunion", "Fiji", "Vanuatu"], [3, 4, 5, 16]]

# %% [markdown]
# Les objectifs les plus proches des thèmes de BDMC sont la santé (3), l'éducation (4), l'égalité des genres (5)
# et la paix et la justice (16). La Nouvelle-Calédonie y compte 95, 56, 2 et 23 observations, contre 1 413, 3 833,
# 288 et 1 747 pour la France. Fidji et Vanuatu, États indépendants du Pacifique, en comptent bien plus (1 207 et
# 1 236 pour la santé). Les autres outre-mer sont dans le même cas que la Nouvelle-Calédonie : La Réunion n'a aucune
# observation pour l'éducation. La Nouvelle-Calédonie et Wallis-et-Futuna ont toutes deux 56 observations pour
# l'éducation, mais ce n'est qu'une coïncidence : elles viennent de séries différentes (vérifié le 16 novembre 2026).

# %% [markdown]
# ### 4.2. Ce qui manque : les indicateurs proches des thèmes de cet article
#
# Le compte ne dit pas quels indicateurs manquent. Le tableau suivant reprend, pour les indicateurs ONU les plus
# proches des thèmes de cet article, les années disponibles par territoire.
#
# *Tableau 1. – Années disponibles dans la base ODD de l'ONU [7] (et, pour 4.a.2, de l'UNESCO [9]), par territoire.*

# %% [hide-input]
couv = pd.read_csv(EXT("couverture_odd.csv"))
couv.drop(columns="serie").set_index(["theme", "indicateur_onu", "libelle"])

# %% [markdown]
# Pour la Nouvelle-Calédonie, la base ODD de l'ONU ne contient, sur ces thèmes, que **l'alcool consommé par les
# adultes** (3.5.2) et les **homicides de 2006 à 2009** (16.1.1). Le tabac (3.a.1), la mortalité par suicide (3.4.2)
# et les violences subies (16.1.3) n'y figurent ni pour la Nouvelle-Calédonie, ni pour la Polynésie française, ni
# pour Wallis-et-Futuna. L'indicateur de l'UNESCO sur le harcèlement des élèves (4.a.2) [9] n'a qu'une valeur pour la
# Polynésie (2015) et aucune pour la Nouvelle-Calédonie. Aucun indicateur ODD ne porte sur les écrans.
#
# La base ODD de la Communauté du Pacifique (Pacific Data Hub) [10] suit la Nouvelle-Calédonie de plus près, mais aucune série sur le tabac ou sur les violences
# subies (16.1.3) n'y a été repérée pour ce territoire.
#
# **Les baromètres de la donnée ouverte couvrent peu le Pacifique.** Le Global Data Barometer [11] (109 pays,
# enquête de 2021) et l'Open Data Barometer [12] (92 pays, 2016) évaluent l'ouverture des données publiques pays par
# pays. Aucun État ni territoire insulaire du Pacifique n'y figure : l'Océanie n'y est représentée que par l'Australie
# et la Nouvelle-Zélande. Aucun des deux n'a examiné BDMC. Selon notre lecture des critères du Global Data Barometer,
# BDMC est une donnée ouverte au sens strict : gratuite, téléchargeable en entier, lisible par une machine et sous
# licence ouverte. Seuls 10,63 % des jeux de données examinés par ce baromètre remplissent ces quatre critères. Ces
# baromètres portent sur les données publiques en général, pas sur la santé
# des jeunes, et leurs chiffres datent de 2016 et de 2021.
#
# **Ce que BDMC apporte, et ce qui manquerait.** BDMC est l'une des rares sources chiffrées sur les adolescents de
# la province Sud. Elle ne remplace pas les indicateurs officiels, qui visent d'autres populations (les 15 ans ou
# plus, la population générale), mais elle documente des sujets que la base de l'ONU ignore pour ce territoire.
# Pour qu'elle serve au suivi des ODD, il faudrait :
#
# - poser les mêmes questions à chaque édition, pour suivre une tendance : seuls les indicateurs de la table
#   `comparabilite` le permettent aujourd'hui ;
# - reprendre des échelles internationales (harcèlement à l'école au sens de l'UNESCO, usage problématique des
#   réseaux sociaux, satisfaction de vie de Cantril), pour comparer avec la France et le Pacifique ;
# - publier le taux de participation, pour savoir quelle part des élèves de 3ᵉ les chiffres représentent.

# %% [markdown]
# ## 5. Limites
#
# - **Aucun comparateur n'est BDMC.** Seules les consommations ont un comparateur en 3ᵉ. Ailleurs, les tranches d'âge
#   (10-18, 13-17, 11-15 ans, 15 ans ou plus), les périodes et les questions diffèrent : on situe un ordre de
#   grandeur, on ne classe pas.
# - **Deux éditions qui ne se comparent pas toujours.** Le temps d'écran, l'estime de soi et le bien-être ne sont
#   mesurés qu'en 2025.
# - **Des réponses déclarées**, et une participation non établie : les absents le jour de l'enquête manquent,
#   peut-être les élèves les plus concernés.
# - **Des intervalles sans doute trop étroits.** Ni pondération ni prise en compte des élèves d'une même classe.
# - **Des valeurs publiées sans intervalle.** Les chiffres du BSJ, de HBSC et des enquêtes GSHS sont repris des
#   rapports. Le CSV ouvert du BSJ ne reproduit pas exactement les chiffres publiés : seuls ceux-ci sont cités.
# - **Une base ONU modélisée et datée.** Beaucoup de valeurs sont des estimations de l'OMS ou de l'UNESCO ; les
#   extractions datent du 8 novembre 2026 et peuvent évoluer.
# - **Des baromètres de la donnée ouverte anciens.** Ils datent de 2016 et de 2021 et portent sur les données
#   publiques en général, pas sur la santé.


# %% [markdown]
# ## 6. Références
#
# Les numéros entre crochets du texte et des sources de figures renvoient à cette liste, dans l'ordre de première
# citation.
#
# **[1]** Agence sanitaire et sociale de la Nouvelle-Calédonie (ASS-NC). *Étude « Bien dans mes Claquettes 2022 »*
# [jeu de données]. data.gouv.nc, mis à jour le 6 décembre 2024. Licence Ouverte v2.0.
# <https://data.gouv.nc/explore/dataset/bdmc22/>
#
# **[2]** Agence sanitaire et sociale de la Nouvelle-Calédonie (ASS-NC). *Étude « Bien dans mes Claquettes 2025 »*
# [jeu de données]. data.gouv.nc, mis à jour le 10 juillet 2026. Licence Ouverte v2.0.
# <https://data.gouv.nc/explore/dataset/bdmc25/>
#
# **[3]** Philippon A., Brissot A., Spilka S. *Usages de drogues chez les adolescents en Martinique, en Guyane et à
# La Réunion*. Paris : OFDT, coll. Notes, juin 2022, 11 p. (enquête EnCLASS 2021 ; tableau 3, p. 9 : élèves de 3ᵉ).
# <https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3360-doc_num--explnum_id-32926-.pdf>
#
# **[4]** Spilka S., Philippon A., Le Nézet O., Janssen E. *Les usages et perceptions des substances psychoactives
# chez les collégiens et les lycéens. Résultats EnCLASS 2024*. Paris : OFDT, coll. Notes de résultats, février 2026,
# 20 p. <https://www.ofdt.fr/sites/ofdt/files/2026-03/note-enclass-2026.pdf>
#
# **[5]** Spilka S., Le Nézet O., Janssen E., Philippon A. *Usages de substances psychoactives à 17 ans en outre-mer.
# Analyse de l'enquête ESCAPAD 2023*. Paris : OFDT, coll. Notes de résultats, juillet 2025, 19 p.
# <https://www.ofdt.fr/sites/ofdt/files/2025-08/note-drom-escapad-2025.pdf>
#
# **[6]** Magnat E., avec la collaboration de Hartmann E. *Baromètre santé jeune 2025. Enquête sur la santé des
# collégiens et lycéens de Nouvelle-Calédonie (10-18 ans). Résultats descriptifs*. Nouméa : ASS-NC, s. d., 180 p.
# Reprend les enquêtes GSHS de l'OMS pour la Polynésie française et Wallis-et-Futuna.
# <https://data.gouv.nc/api/explore/v2.1/catalog/datasets/bsj-2025/attachments/barometresantejeune25_1pdf>
#
# **[7]** Nations unies, Division de statistique. *Global SDG Indicators Database* [base de données en ligne, API].
# New York : ONU. Extraction du 8 novembre 2026. <https://unstats.un.org/SDGAPI/swagger/>
#
# **[8]** Boniel-Nissim M., Marino C., Galeotti T., Blinka L., Ozoliņa K., Craig W. *et al.* *A focus on adolescent
# social media use and gaming in Europe, central Asia and Canada. Health Behaviour in School-aged Children
# international report from the 2021/2022 survey, volume 6*. Copenhague : Bureau régional de l'OMS pour l'Europe,
# 2024 (annexe, p. 26-27). <https://iris.who.int/server/api/core/bitstreams/f787fae6-e564-477c-a0e6-d54f24b38f0b/content>
#
# **[9]** Institut de statistique de l'UNESCO (ISU). *Indicateur ODD 4.a.2, série `PER.BULLIED.2`* [données en
# ligne, API]. Montréal : ISU. Extraction du 8 novembre 2026.
# <https://api.uis.unesco.org/api/public/data/indicators?indicator=PER.BULLIED.2&geoUnit=FRA>
#
# **[10]** Communauté du Pacifique (CPS), Statistics for Development Division. *SDG country package for New
# Caledonia* [jeu de données]. Pacific Data Hub, mis à jour le 5 novembre 2026.
# <https://pacificdata.org/data/dataset/sdg-country-package-for-new-caledonia-dv-sdg-nc>
#
# **[11]** Davies T., Fumega S., avec des contributions de Gray J. *Global Data Barometer. First Edition Report*.
# Iniciativa Latinoamericana por los Datos Abiertos (ILDA), 2022. DOI : 10.5281/zenodo.6488349. <https://doi.org/10.5281/zenodo.6488349>
#
# **[12]** World Wide Web Foundation. *Open Data Barometer. Global Report, Third Edition*. Avril 2016, licence
# CC BY 4.0. <https://opendatabarometer.org>
#
# *Détail des comparaisons et de leurs limites : `reports/Propositions article final - comparaisons et ODD.md` dans le
# dépôt du projet.*
