# %% [markdown]
# # Santé, consommations et écrans des élèves de 3ᵉ de la province Sud
#
# *Article final du projet « Bien dans mes Claquettes » : la province Sud située en France, dans le Pacifique et
# dans les Objectifs de développement durable (ODD) de l'ONU. Version en cours de rédaction : seules les sections
# déjà vérifiées sont remplies.*
#
# *Données : ASS-NC pour la province Sud, [2022](https://data.gouv.nc/explore/dataset/bdmc22/) et
# [2025](https://data.gouv.nc/explore/dataset/bdmc25/), Licence Ouverte v2.0 ; comparateurs publiés (BSJ 2025,
# HBSC 2022), sources sous chaque graphique. Les mêmes chiffres alimentent la version PDF de ce rapport (R, ggplot2).*

# %% [hide-all]
import glob
import os

import duckdb
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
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


# %% [markdown]
# ## 1. Consommations
#
# *Section à venir : comparaison avec la métropole, La Réunion et la Guyane, pente de la 3ᵉ à 17 ans, repère ONU 3.5.2.*

# %% [markdown]
# ## 2. Écrans
#
# BDMC mesure le temps d'écran des élèves de 3ᵉ en 2025, mais pas l'usage problématique des réseaux sociaux. Pour
# situer la Nouvelle-Calédonie, on passe par le Baromètre Santé Jeune (BSJ) 2025 de l'ASS-NC, qui utilise la même
# échelle que l'enquête internationale HBSC coordonnée par l'OMS : la *Social Media Disorder Scale*, neuf questions
# en oui ou non, avec un usage dit problématique à partir de six « oui ».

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
fig.update_layout(title="Usage problématique des réseaux sociaux : proche de la moyenne des pays HBSC",
                  height=620)
fig.show()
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
#
# *Sources : [rapport du Baromètre Santé Jeune 2025](https://data.gouv.nc/api/explore/v2.1/catalog/datasets/bsj-2025/attachments/barometresantejeune25_1pdf)
# (ASS-NC) ; [OMS Europe, HBSC 2021/2022, vol. 6](https://iris.who.int/server/api/core/bitstreams/f787fae6-e564-477c-a0e6-d54f24b38f0b/content),
# annexe p. 26-27.*

# %% [markdown]
# ## 3. Bien-être et violences
#
# *Section à venir.*

# %% [markdown]
# ## 4. La Nouvelle-Calédonie dans les données des Nations unies
#
# *Section à venir.*
