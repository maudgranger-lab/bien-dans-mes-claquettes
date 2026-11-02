# %% [markdown]
# # Violences, bien-être et attente au collège : ce que disent les élèves de 3ᵉ de la province Sud
#
# Cet article croise les réponses de l'enquête **« Bien dans mes Claquettes »** pour répondre à deux questions :
# le bien-être des élèves de 3ᵉ est-il lié aux violences qu'ils subissent, et le temps passé à attendre au
# collège est-il lié au tabac, à la cigarette électronique et au cannabis ?
#
# **Ce qu'il faut retenir, en 2025 :**
#
# - **Le bien-être est nettement plus bas quand les violences se cumulent.** Parmi les filles, 28 % de celles qui ne
#   déclarent aucune violence disent avoir parfois envie de se faire du mal, contre 71 % de celles qui en
#   déclarent 3 ou 4 types. Chez les garçons, ces parts sont de 14 % et 42 %.
# - **Les violences sexuelles et les violences en ligne sont les plus associées à ce mal-être**, à profil égal.
# - **Les élèves qui attendent longtemps consomment plus**, mais le lien s'affaiblit beaucoup à profil égal.
#   Il reste net pour le cannabis et l'attente après les cours, sans être démontré pour le tabac.
# - **Le fait que les parents sachent où est l'élève le soir est plus fortement lié aux consommations** que l'attente.
# - **Comparée à la métropole, la province Sud se détache sur le tabac, le cannabis et la cigarette
#   électronique**, pas sur l'alcool.
#
# Ces résultats sont des **associations, pas des causes** : l'enquête observe une seule fois chaque élève.
#
# **Lien avec les Objectifs de développement durable (ODD) de l'ONU.** Cet article éclaire trois axes : un cadre
# scolaire sûr et non violent (cible 4.a), la réduction des violences (cible 16.1), et la santé et les
# consommations (ODD 3). Il ne mesure pas les indicateurs officiels, qui visent souvent d'autres populations. La
# section 5 précise ces rattachements.
#
# *Données : ASS-NC pour la province Sud, [2022](https://data.gouv.nc/explore/dataset/bdmc22/) et
# [2025](https://data.gouv.nc/explore/dataset/bdmc25/), Licence Ouverte v2.0. Analyse réalisée avec une équipe
# d'agents IA, dans le cadre d'un exercice de cours de MIAGE.*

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

DB = os.environ.get("BDMC_DB") or glob.glob("/kaggle/input/**/bdmc.duckdb", recursive=True)[0]
db = duckdb.connect(DB, read_only=True)


def q(sql):
    return db.sql(sql).df()


# Charte du notebook d'exploration : une couleur par édition et par genre, toujours les mêmes.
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


def pct(x):
    return f"{100 * x:.1f} %".replace(".", ",")


def wilson(k, n, z=1.96):
    """Intervalle de confiance à 95 % d'une proportion (Wilson)."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    m = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return c - m, c + m


def logit(df, y, x):
    """Régression logistique par moindres carrés repondérés : rapports de cotes et IC à 95 %."""
    d = df[[y] + x].dropna()
    X = pd.get_dummies(d[x], drop_first=True, dtype=float)
    noms = ["constante"] + list(X.columns)
    M = np.column_stack([np.ones(len(X)), X.to_numpy(float)])
    Y = d[y].astype(float).to_numpy()
    b = np.zeros(M.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-M @ b))
        W = p * (1 - p)
        H = (M * W[:, None]).T @ M
        pas = np.linalg.solve(H, M.T @ (Y - p))
        b = b + pas
        if np.abs(pas).max() < 1e-8:
            break
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return pd.DataFrame({"terme": noms, "or": np.exp(b), "bas": np.exp(b - 1.96 * se), "haut": np.exp(b + 1.96 * se),
                         "n": len(d)})


def part(df, par, y):
    """Part d'élèves concernés et son IC pour chaque modalité de `par` ; non-réponses exclues."""
    t = df.dropna(subset=[y]).groupby(par, observed=True)[y].agg(["sum", "count"]).reset_index()
    t["p"] = t["sum"] / t["count"]
    t["bas"], t["haut"] = wilson(t["sum"], t["count"])
    return t


def points(fig, t, x, nom, couleur, row=1, col=1, legende=True):
    fig.add_scatter(x=t[x], y=t.p, name=nom, mode="lines+markers", legendgroup=nom, showlegend=legende,
                    line=dict(color=couleur, width=2), marker=dict(size=9, color=couleur, line=dict(color=SURFACE, width=2)),
                    error_y=dict(type="data", array=t.haut - t.p, arrayminus=t.p - t.bas, color=couleur, thickness=1.25, width=0),
                    customdata=np.stack([t["count"], t.bas, t.haut], axis=-1),
                    hovertemplate=nom + ", %{x} : %{y:.1%} [%{customdata[1]:.1%} ; %{customdata[2]:.1%}], %{customdata[0]} élèves<extra></extra>",
                    row=row, col=col)


# %% [hide-all]
ACCORD = "('Plutôt en accord', 'Tout à fait en accord')"
b = q(f"""
WITH s AS (SELECT '2025-' || IDENTIFIANT AS id_eleve, * FROM reponse_2025),
l AS (SELECT id_eleve, item, CASE v WHEN 'Tout à fait en désaccord' THEN 1 WHEN 'Plutôt en désaccord' THEN 2
                                    WHEN 'Plutôt en accord' THEN 3 WHEN 'Tout à fait en accord' THEN 4 END AS v
      FROM s UNPIVOT (v FOR item IN (SM1a, SM1b, SM1c, SM1d, SM1e, SM1f, SM1g, SM1h, SM1i, SM1j))),
e AS (SELECT id_eleve, sum(CASE WHEN item IN ('SM1c', 'SM1e', 'SM1h', 'SM1i', 'SM1j') THEN 5 - v ELSE v END) AS score
      FROM l GROUP BY 1 HAVING count(v) = 10)
SELECT h.*, e.score, s.VSC11 AS avant, s.VSC12 AS apres, s.VSC7 AS rate_transport, s.VSC6 AS mode,
       s.SM2g IN {ACCORD} AS mal_soi, s.SM2c IN {ACCORD} AS satisfait, s.VF9e IN {ACCORD} AS parents_savent_soir
FROM s JOIN harmonise h USING (id_eleve) LEFT JOIN e USING (id_eleve)
WHERE s.SM2g IS NOT NULL AND h.victime_verbale IS NOT NULL
""")
CLASSES = {"Moins de 30 minutes": "Moins de 30 min", "Entre 30 minutes et 1h": "30 min à 1 h"}
for c in ("avant", "apres"):
    b[c + "_c"] = pd.Categorical(b[c].map(CLASSES).fillna("Plus d'1 h"), ["Moins de 30 min", "30 min à 1 h", "Plus d'1 h"], ordered=True)
    b[c + "_30"] = b[c] != "Moins de 30 minutes"
VICT = ["victime_verbale", "victime_verbale_en_ligne", "victime_physique", "victime_sexuelle"]
for v in VICT + ["temoin_violence"]:
    b[v + "_o"] = b[v] != "Jamais"
b["nb_violences"] = b[[v + "_o" for v in VICT]].sum(axis=1)
b["nb_c"] = b.nb_violences.clip(upper=3).map({0: "Aucune", 1: "1 type", 2: "2 types", 3: "3 ou 4 types"})
b["nb_c"] = pd.Categorical(b.nb_c, ["Aucune", "1 type", "2 types", "3 ou 4 types"], ordered=True)
b["bus"] = b["mode"].fillna("").str.contains("2")
b["rate"] = b.rate_transport == "Oui"
b["reveil_tot"] = b.heure_reveil.isin(["Avant 4h", "Entre 4h et 5h"])
for c in ("tabac_30j", "vapotage_vie", "cannabis_30j", "alcool_30j", "mal_soi", "auteur_fait_du_mal"):
    b[c] = b[c].astype("float")
fg = b[b.genre.isin(GENRE)]
CONTROLES = ["genre", "age", "zone_college", "type_college", "regime", "lieu_vie", "aisance_financiere"]
m = fg[fg.age.isin(["13 ans ou moins", "14 ans", "15 ans", "16 ans"])].copy()
m["genre"] = pd.Categorical(m.genre, ["Fille", "Garçon"])
print(len(b), len(fg), len(m))

# %% [markdown]
# ## 1. Données et méthode
#
# L'analyse porte sur les **2 407 élèves de 2025** qui ont répondu aux questions sur le bien-être et les
# violences. Les graphiques par genre laissent de côté les 13 élèves ayant répondu « Autre », trop peu nombreux
# pour être présentés seuls.
#
# - **Bien-être** : le score d'estime de soi de Rosenberg (de 10 à 40) et la phrase « J'ai parfois envie de me
#   faire du mal » (plutôt ou tout à fait d'accord).
# - **Violences subies** : verbale, verbale en ligne, physique et sexuelle, au moins une fois en 12 mois.
# - **Attente** : le temps passé au collège avant et après les cours. **La base ne contient pas de distance**
#   entre le domicile et le collège. Le temps de trajet n'existe qu'en 2022, et il est analysé à part.
# - **Consommations** : le tabac ou la cigarette en 30 jours (une seule question), la cigarette électronique déjà
#   essayée, le cannabis en 30 jours. Les autres drogues ne sont interrogées qu'en 2022.
# - **À profil égal** : une régression logistique tient compte du genre, de l'âge, de la zone, du type de collège,
#   du régime scolaire, du lieu de vie et de l'aisance financière déclarée. Le rapport de cotes vaut 1 quand il
#   n'y a pas de lien.

# %% [hide-input]
print("répondants 2025 retenus", len(b), "; score d'estime disponible", b.score.notna().sum())
display(fg.groupby("genre").agg(eleves=("score", "size"), estime=("score", "mean"), mal_soi=("mal_soi", "mean"),
                                 une_violence=("nb_violences", lambda s: (s > 0).mean())).round(3))
display(b.nb_violences.value_counts().sort_index().to_frame("élèves"))

# %% [markdown]
# ## 2. Bien-être et violences
#
# *Repères ODD : cibles 4.a et 16.1 pour les violences, cible 3.4 pour le bien-être.*
#
# Le mal-être déclaré et les violences subies vont de pair, et ce lien résiste quand on compare des élèves de profil semblable.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le score moyen d'estime de soi, et la part d'élèves d'accord avec la phrase « J'ai
#   parfois envie de me faire du mal », selon le nombre de types de violences subies en 12 mois.
# - **Sur qui** : les filles et les garçons de 2025.
# - **Comment lire** : chaque point est une moyenne ou une part, avec son intervalle de confiance à 95 %. Un bien-être
#   plus bas se lit par une courbe qui descend à gauche et qui monte à droite. Les deux axes verticaux mesurent des
#   choses différentes.
# - **À garder en tête** : quatre types de violences sont comptés, sans tenir compte de leur fréquence.

# %% [hide-input]
g = fg.groupby(["genre", "nb_c"], observed=True).agg(n=("score", "count"), moy=("score", "mean"), et=("score", "std")).reset_index()
g["se"] = 1.96 * g.et / np.sqrt(g.n)
fig = make_subplots(rows=1, cols=2, subplot_titles=["Score d'estime de soi moyen (10 à 40)", "« J'ai parfois envie de me faire du mal »"], horizontal_spacing=0.12)
for genre, c in GENRE.items():
    s = g[g.genre == genre]
    fig.add_scatter(x=s.nb_c, y=s.moy, name=genre + "s", mode="lines+markers", legendgroup=genre,
                    line=dict(color=c, width=2), marker=dict(size=9, color=c, line=dict(color=SURFACE, width=2)),
                    error_y=dict(type="data", array=s.se, color=c, thickness=1.25, width=0), customdata=s.n,
                    hovertemplate=genre + "s, %{x} : score moyen %{y:.1f}, %{customdata} élèves<extra></extra>", row=1, col=1)
    points(fig, part(fg[fg.genre == genre], "nb_c", "mal_soi"), "nb_c", genre + "s", c, col=2, legende=False)
fig.update_xaxes(title="types de violences subies en 12 mois")
fig.update_yaxes(range=[10, 40], col=1)
fig.update_yaxes(tickformat=".0%", rangemode="tozero", col=2)
fig.update_layout(title="Le bien-être est plus bas quand les violences se cumulent", height=470)
fig.show()
display(g.round(2))
display(pd.concat({k: part(fg[fg.genre == k], "nb_c", "mal_soi") for k in GENRE}).round(3))

# %% [markdown]
# Le lien est net dans les deux genres, mais il n'est pas régulier chez les garçons : leurs réponses ne changent presque
# pas entre 1 et 2 types de violences, et seul le palier « 3 ou 4 types » se détache. Les filles déclarent plus souvent une violence (55 % contre 44 %) et ont
# une estime de soi plus basse à tout niveau d'exposition. L'enquête ne dit pas ce qui vient en premier : une
# violence peut abîmer le bien-être, et un mal-être peut aussi exposer davantage ou faire déclarer davantage.
#
# *Si ces questions te concernent, en parler à un adulte de confiance ou à l'infirmerie du collège peut aider.*

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : l'écart de score d'estime de soi entre les élèves concernés par une situation et les
#   autres.
# - **Sur qui** : les filles et les garçons de 2025. Chaque situation est regardée séparément.
# - **Comment lire** : plus un point est à gauche de 0, plus le score des élèves concernés est bas. Un trait qui
#   touche 0 signale un écart qui ne se distingue pas du hasard.
# - **À garder en tête** : un même élève peut être concerné par plusieurs situations.

# %% [hide-input]
EXPO = {"victime_sexuelle_o": "Violence sexuelle", "victime_verbale_en_ligne_o": "Violence verbale en ligne", "victime_physique_o": "Violence physique",
        "victime_verbale_o": "Violence verbale", "temoin_violence_o": "Témoin de violences", "auteur_fait_du_mal": "A fait du mal à quelqu'un"}
lignes = []
for var, lib in EXPO.items():
    for genre in GENRE:
        s = fg[(fg.genre == genre) & fg.score.notna() & fg[var].notna()]
        a, n = s[s[var] == 1].score, s[s[var] == 0].score
        e = a.mean() - n.mean()
        se = np.sqrt(a.var() / len(a) + n.var() / len(n))
        lignes.append(dict(lib=lib, genre=genre, ecart=e, bas=e - 1.96 * se, haut=e + 1.96 * se, n=len(a)))
t = pd.DataFrame(lignes)
fig = go.Figure()
LIBS = list(EXPO.values())
for genre, c, dy in (("Fille", GENRE["Fille"], -0.14), ("Garçon", GENRE["Garçon"], 0.14)):
    s = t[t.genre == genre]
    fig.add_scatter(x=s.ecart, y=[LIBS.index(l) + dy for l in s.lib], mode="markers", name=genre + "s", marker=dict(size=11, color=c, line=dict(color=SURFACE, width=2)),
                    error_x=dict(type="data", array=s.haut - s.ecart, arrayminus=s.ecart - s.bas, color=c, thickness=1.25, width=0),
                    customdata=np.stack([s.n, s.lib], axis=-1), hovertemplate=genre + "s, %{customdata[1]} : %{x:.1f} points, %{customdata[0]} élèves concernés<extra></extra>")
fig.add_vline(x=0, line_color=AXIS)
fig.update_xaxes(title="écart de score d'estime de soi avec les élèves non concernés (points)")
fig.update_yaxes(autorange="reversed", tickmode="array", tickvals=list(range(len(LIBS))), ticktext=LIBS, showgrid=False)
fig.update_layout(title="Violences sexuelles et en ligne : les écarts d'estime de soi les plus forts", height=430)
fig.show()
display(t.round(2))

# %% [markdown]
# Les écarts les plus forts concernent les violences sexuelles (−3,2 points chez les filles, −3,6 chez les
# garçons) et les violences en ligne (−3,1 et −2,8). L'écart est faible pour les témoins : −0,7 et −0,3.
#
# Le premier tableau ci-dessous mesure ces violences ensemble, à profil égal. Les rapports de cotes de l'envie de
# se faire du mal sont de **2,45** pour la violence sexuelle (IC 1,66 à 3,62), **2,10** pour la violence en ligne
# (1,63 à 2,70) et **1,52** pour la violence physique (1,18 à 1,94). Pour la violence verbale (1,25), l'intervalle
# touche 1 ; pour le fait d'être témoin (1,20), il contient 1. Le deuxième tableau reprend le même modèle pour une
# estime de soi basse (quart inférieur). Le dernier croise victimes et auteurs : les élèves à la fois victimes et
# auteurs vont le moins bien, avec 55 % d'envie de se faire du mal chez les filles et 31 % chez les garçons, contre
# 24 % et 12 % chez les élèves ni victimes ni auteurs.

# %% [hide-input]
mod = logit(m, "mal_soi", ["victime_verbale_o", "victime_verbale_en_ligne_o", "victime_physique_o", "victime_sexuelle_o", "temoin_violence_o"] + CONTROLES)
display(mod[~mod.terme.str.contains("zone|age_|type_|regime|lieu|aisance|constante")].round(2))
m["faible"] = (m.score <= m.score.quantile(0.25)).where(m.score.notna()).astype("float")
mod2 = logit(m, "faible", ["victime_verbale_o", "victime_verbale_en_ligne_o", "victime_physique_o", "victime_sexuelle_o", "temoin_violence_o"] + CONTROLES)
display(mod2[~mod2.terme.str.contains("zone|age_|type_|regime|lieu|aisance|constante")].round(2))
v = fg.assign(profil=np.select([(fg.nb_violences > 0) & (fg.auteur_fait_du_mal == 1), fg.nb_violences > 0, fg.auteur_fait_du_mal == 1], ["Victime et auteur", "Victime seulement", "Auteur seulement"], "Ni l'un ni l'autre"))
display(v.groupby(["genre", "profil"]).agg(n=("score", "size"), estime=("score", "mean"), mal_soi=("mal_soi", "mean")).round(3))

# %% [markdown]
# ## 3. Attente, trajet et consommations
#
# *Repères ODD : cibles 3.a pour le tabac et 3.5 pour le cannabis. L'attente et le trajet ne sont rattachés à aucune
# cible, car ils ne mesurent pas l'accès à un transport.*
#
# Le temps d'attente est une piste à tester : un élève qui reste au collège ou autour sans activité encadrée pourrait
# avoir plus d'occasions de consommer. L'enquête permet de le vérifier en partie seulement, car elle ne dit ni où ces
# élèves attendent, ni avec qui, ni pourquoi.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part d'élèves qui ont consommé, selon le temps passé au collège avant ou après les
#   cours.
# - **Sur qui** : tous les répondants de 2025 ; 100 élèves attendent plus d'1 h avant les cours et 148 après.
# - **Comment lire** : chaque panneau correspond à un produit, chaque courbe à un moment de la journée, avec
#   l'intervalle de confiance à 95 % de chaque point.
# - **À garder en tête** : ce sont des chiffres bruts. Ils ne tiennent compte ni de l'âge ni de la zone.

# %% [hide-input]
PROD = {"tabac_30j": "Tabac ou cigarette, 30 j", "vapotage_vie": "Cigarette électronique, déjà essayé", "cannabis_30j": "Cannabis, 30 j"}
ATT = {"avant_c": ("Avant les cours", "#86b6ef"), "apres_c": ("Après les cours", "#104281")}
fig = make_subplots(rows=1, cols=3, subplot_titles=list(PROD.values()), shared_yaxes=True, horizontal_spacing=0.04)
for i, (y, lib) in enumerate(PROD.items(), 1):
    for a, (nom, c) in ATT.items():
        points(fig, part(b, a, y), a, nom, c, col=i, legende=i == 1)
fig.update_yaxes(tickformat=".0%", rangemode="tozero")
fig.update_xaxes(tickangle=-30)
fig.update_xaxes(title="temps passé au collège", col=2)
fig.update_annotations(font_size=12)
fig.update_layout(title="En chiffres bruts, les consommations augmentent avec l'attente au collège", height=480)
fig.show()
for a in ATT:
    display(b.groupby(a, observed=True).agg(n=("tabac_30j", "size"), tabac=("tabac_30j", "mean"), vapotage=("vapotage_vie", "mean"), cannabis=("cannabis_30j", "mean")).round(3))

# %% [markdown]
# L'écart brut est fort : après les cours, le tabac passe de 19 % à 37 % entre les élèves qui attendent moins de
# 30 minutes et ceux qui attendent plus d'1 h, et le cannabis de 9 % à 23 %. La suite montre qu'une grande partie
# de cet écart tient à d'autres caractéristiques.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part d'élèves consommant du tabac ou du cannabis, selon le temps passé au collège
#   après les cours.
# - **Sur qui** : les élèves de 14 ans et de 15 ans de 2025, qui représentent plus de 90 % des répondants.
# - **Comment lire** : comparer la pente des deux courbes. Une courbe plate signale que l'attente ne change rien.
# - **À garder en tête** : seuls 44 élèves de 15 ans attendent plus d'1 h, d'où de larges intervalles.

# %% [hide-input]
AGE = {"14 ans": "#86b6ef", "15 ans": "#104281"}
fig = make_subplots(rows=1, cols=2, subplot_titles=["Tabac ou cigarette, 30 j", "Cannabis, 30 j"], shared_yaxes=True, horizontal_spacing=0.06)
for i, y in enumerate(("tabac_30j", "cannabis_30j"), 1):
    for a, c in AGE.items():
        points(fig, part(b[b.age == a], "apres_c", y), "apres_c", a, c, col=i, legende=i == 1)
fig.update_yaxes(tickformat=".0%", rangemode="tozero")
fig.update_xaxes(title="attente après les cours")
fig.update_layout(title="La pente est régulière à 14 ans ; à 15 ans, les effectifs sont trop faibles pour conclure", height=450)
fig.show()
display(pd.concat({a: part(b[b.age == a], "apres_c", y) for a in AGE for y in ("tabac_30j",)}).round(3))
display(pd.concat({a: part(b[b.age == a], "apres_c", "cannabis_30j") for a in AGE}).round(3))
display(b.assign(a=b.apres_30).groupby(["zone_college", "a"]).agg(n=("tabac_30j", "size"), tabac=("tabac_30j", "mean"), cannabis=("cannabis_30j", "mean")).round(3))

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le lien entre chaque situation et chaque consommation, à profil égal. Les cinq
#   situations sont dans le même modèle.
# - **Sur qui** : 2 391 ou 2 392 élèves de 2025, selon le produit.
# - **Comment lire** : à droite de 1, la situation va avec plus de consommation. Un trait qui croise 1 signale un
#   lien qui ne se distingue pas du hasard. L'échelle est logarithmique : 2 et 0,5 sont aussi éloignés de 1.
# - **À garder en tête** : d'autres facteurs non mesurés peuvent jouer, et un rapport de cotes n'est pas un
#   rapport de pourcentages.

# %% [hide-input]
EXPL = {"apres_30": "Attend 30 min ou plus après les cours", "avant_30": "Attend 30 min ou plus avant les cours", "rate": "A raté les cours pour un problème de transport",
        "bus": "Va au collège en bus", "reveil_tot": "Se réveille avant 5 h"}
for x in EXPL:
    m[x] = m[x].astype(bool)
res, avec = [], []
for y, lib in PROD.items():
    r = logit(m, y, list(EXPL) + CONTROLES)
    r["produit"] = lib
    res.append(r[r.terme.isin([k + "_True" for k in EXPL] + list(EXPL))])
    r2 = logit(m, y, list(EXPL) + CONTROLES + ["parents_savent_soir"])
    avec.append(r2[r2.terme.str.startswith(("apres_30", "parents"))].assign(produit=lib))
res = pd.concat(res)
res["lib"] = res.terme.str.replace("_True", "").map(EXPL)
COURT = {"Tabac ou cigarette, 30 j": "Tabac, 30 j", "Cigarette électronique, déjà essayé": "Cigarette électronique", "Cannabis, 30 j": "Cannabis, 30 j"}
fig = make_subplots(rows=1, cols=3, subplot_titles=list(COURT.values()), shared_yaxes=True, horizontal_spacing=0.03)
for i, lib in enumerate(COURT, 1):
    s = res[res.produit == lib]
    fig.add_scatter(x=s["or"], y=s.lib, mode="markers", showlegend=False, marker=dict(size=11, color=EDITION[2025], line=dict(color=SURFACE, width=2)),
                    error_x=dict(type="data", array=s.haut - s["or"], arrayminus=s["or"] - s.bas, color=EDITION[2025], thickness=1.25, width=0),
                    customdata=np.stack([s.bas, s.haut], axis=-1), hovertemplate=lib + ", %{y} : %{x:.2f} [%{customdata[0]:.2f} ; %{customdata[1]:.2f}]<extra></extra>", row=1, col=i)
    fig.add_vline(x=1, line_color=AXIS, row=1, col=i)
fig.update_xaxes(type="log", tickvals=[0.5, 1, 2], range=[np.log10(0.5), np.log10(2.5)])
fig.update_xaxes(title="rapport de cotes ajusté", col=2)
fig.update_yaxes(autorange="reversed")
fig.update_layout(title="À profil égal, seul le cannabis reste net avec l'attente après les cours", height=430)
fig.show()
display(res[["produit", "lib", "or", "bas", "haut", "n"]].round(2))
display(pd.concat(avec)[["produit", "terme", "or", "bas", "haut"]].round(2))

# %% [markdown]
# À profil égal, l'écart de l'attente après les cours devient modeste. Son rapport de cotes vaut 1,48 pour le cannabis
# (IC 1,09 à 2,02), mais 1,23 pour le tabac (0,97 à 1,56) et 1,22 pour la cigarette électronique (1,00 à 1,49). Se
# réveiller avant 5 h va aussi avec plus de tabac (1,36) et de cannabis (1,42). L'attente avant les cours, le bus et
# les cours ratés pour un problème de transport ne ressortent pas.
#
# Le second tableau ajoute au modèle le fait que les parents savent où l'élève est le soir, ce qui retire 5 élèves sans réponse. Ce fait va avec nettement
# moins de consommation (rapports de cotes de 0,48 pour le tabac, 0,66 pour la cigarette électronique, 0,52 pour le
# cannabis). Le lien entre l'attente et le cannabis se réduit à 1,39 (1,02 à 1,90), et reste proche de la limite.
# L'attente pourrait donc signaler, au moins en partie, une moindre supervision, sans que l'enquête permette de le trancher.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part d'élèves qui ont consommé selon le temps de trajet du matin. C'est ce qui
#   se rapproche le plus d'une distance dans la base, et cette question n'existe qu'en 2022.
# - **Sur qui** : les 2 481 élèves de 2022 ; seuls 61 ont plus de 60 minutes de trajet.
# - **Comment lire** : une courbe qui monte signalerait une consommation qui augmente avec le trajet. Les
#   intervalles de confiance sont larges à droite.
# - **À garder en tête** : le temps de trajet dépend aussi du mode de transport, et pas seulement de la distance.

# %% [hide-input]
d22 = q("""SELECT h.*, r.RS3__Temps_transport_col_matin AS trajet, r.AD1__Conso AS ad1
           FROM harmonise h JOIN reponse_2022 r ON h.id_eleve = '2022-' || CAST(r.N_participant::DOUBLE AS INTEGER)""")
print(d22.ad1.value_counts(dropna=False).to_dict())
ORD = ["Moins de 15 min", "16 à 30 min", "31 à 45 min", "46 à 60 min", "Plus de 60 min"]
d22["trajet"] = pd.Categorical(d22.trajet, ORD, ordered=True)
d22["autres"] = d22.ad1.astype(str).isin(["1", "1.0", "Oui"]).astype(float)
PROD22 = {"tabac_30j": "Tabac ou cigarette, 30 j", "vapotage_vie": "Cigarette électronique, déjà essayé", "cannabis_30j": "Cannabis, 30 j", "autres": "Autres drogues, déjà essayé"}
for c in PROD22:
    d22[c] = d22[c].astype(float)
fig = make_subplots(rows=1, cols=4, subplot_titles=list(PROD22.values()), shared_yaxes=True, horizontal_spacing=0.03)
for i, y in enumerate(PROD22, 1):
    points(fig, part(d22, "trajet", y), "trajet", "2022", EDITION[2022], col=i, legende=False)
fig.update_yaxes(tickformat=".0%", rangemode="tozero")
fig.update_xaxes(tickangle=-45)
fig.update_annotations(font_size=11)
fig.update_layout(title="En 2022, le temps de trajet ne montre pas de lien net avec les consommations", height=500, margin=dict(b=90))
fig.show()
display(d22.groupby("trajet", observed=True).agg(n=("tabac_30j", "size"), tabac=("tabac_30j", "mean"), vapotage=("vapotage_vie", "mean"), cannabis=("cannabis_30j", "mean"), autres=("autres", "mean")).round(3))
d22["long"] = d22.trajet.isin(ORD[2:])
c22 = ["genre", "age", "zone_college", "regime", "lieu_vie", "aisance_financiere"]
u = d22[d22.genre.isin(GENRE) & d22.age.isin(["13 ans ou moins", "14 ans", "15 ans", "16 ans"])].copy()
for y, lib in PROD.items():
    r = logit(u, y, ["long"] + c22)
    print(lib, r[r.terme.str.startswith("long")][["or", "bas", "haut", "n"]].round(2).to_dict("records"))

# %% [markdown]
# Le trajet ne confirme pas la piste de la distance. À profil égal, un trajet de plus de 30 minutes ne se distingue
# pas d'un trajet plus court : rapports de cotes de 1,06 pour le tabac (IC 0,81 à 1,39), 0,91 pour la cigarette
# électronique (0,72 à 1,17) et 0,90 pour le cannabis (0,64 à 1,26). Les autres drogues concernent 62 élèves
# seulement : ces effectifs sont trop faibles pour conclure, et aucune régression n'a été faite sur cet indicateur.

# %% [markdown]
# ## 4. Un petit comparatif avec d'autres territoires
#
# Seules les valeurs de la métropole, de La Réunion et de la Guyane sont publiées pour la 3ᵉ dans la
# [note OFDT sur les 3ᵉ en 2021](https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3360-doc_num--explnum_id-32926-.pdf).
# C'est le rapprochement le plus solide trouvé pour plusieurs territoires : même classe, questionnaire en établissement,
# indicateurs proches. Le tabac de BDMC inclut le tabac roulé et le cigare, alors que l'OFDT parle de cigarettes.
# Pour les Antilles, la Polynésie, Wallis-et-Futuna et les régions françaises, aucun chiffre publié ne porte sur
# la seule classe de 3ᵉ.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : quatre consommations chez les élèves de 3ᵉ, pour la province Sud en 2022 et pour les
#   trois territoires publiés par l'OFDT en 2021.
# - **Sur qui** : 2 481 élèves en province Sud, 1 972 en métropole, 214 à La Réunion, 190 en Guyane.
# - **Comment lire** : les points d'une même ligne se comparent. Les traits donnent un intervalle simple à 95 %, sans
#   doute trop étroit pour les échantillons de l'OFDT, tirés par établissement.
# - **À garder en tête** : un an sépare les deux enquêtes, 2021 suit les restrictions sanitaires, et la formulation
#   diffère un peu. Seuls les grands écarts se lisent.

# %% [hide-input]
pr = q("""SELECT edition, avg(tabac_30j::INT) AS t, avg(alcool_30j::INT) AS a, avg(cannabis_30j::INT) AS c, avg(vapotage_vie::INT) AS v FROM harmonise GROUP BY 1 ORDER BY 1""")
ps = pr[pr.edition == 2022].iloc[0]
# Valeurs imprimées dans le tableau 3 de la note OFDT sur les élèves de 3ᵉ en 2021.
EXT = pd.DataFrame({"Tabac, 30 j": [ps.t * 100, 10.2, 7.8, 5.7], "Alcool, 30 j": [ps.a * 100, 31.8, 21.7, 41.2],
                    "Cannabis, 30 j": [ps.c * 100, 3.9, 5.8, 3.1], "Cigarette électronique, déjà essayé": [ps.v * 100, 34.2, 46.5, 36.9]},
                   index=["Province Sud 2022", "Métropole 2021", "La Réunion 2021", "Guyane 2021"])
fig = go.Figure()
TERR = {"Province Sud 2022": (EDITION[2022], "circle", 2481), "Métropole 2021": (INK2, "diamond", 1972), "La Réunion 2021": (MUTED, "square", 214), "Guyane 2021": ("#a8a69d", "triangle-up", 190)}
for (terr, (c, sym, n)), dy in zip(TERR.items(), (-0.24, -0.08, 0.08, 0.24)):
    v = EXT.loc[terr].to_numpy(float)
    bas, haut = wilson(v / 100 * n, n)
    fig.add_scatter(x=v, y=[i + dy for i in range(len(EXT.columns))], mode="markers", name=terr, customdata=EXT.columns,
                    marker=dict(size=13, color=c, symbol=sym, line=dict(color=SURFACE, width=2)),
                    error_x=dict(type="data", array=haut * 100 - v, arrayminus=v - bas * 100, color=c, thickness=1.25, width=0),
                    hovertemplate=terr + ", %{customdata} : %{x:.1f} %<extra></extra>")
fig.update_xaxes(title="% d'élèves de 3ᵉ", rangemode="tozero")
fig.update_yaxes(autorange="reversed", tickmode="array", tickvals=list(range(len(EXT.columns))), ticktext=list(EXT.columns), showgrid=False)
fig.update_layout(title="La province Sud se détache, sauf sur l'alcool", height=470, margin=dict(t=130),
                  legend=dict(y=1.03))
fig.show()
display(EXT.T.round(1))
display((pr.set_index("edition") * 100).round(1))

# %% [markdown]
# La province Sud dépasse nettement la métropole sur le tabac (26,2 % contre 10,2 %), le cannabis (14,4 % contre
# 3,9 %) et la cigarette électronique (60,3 % contre 34,2 %). Sur l'alcool, les deux niveaux sont proches (32,0 %
# et 31,8 %). L'écart du cannabis se retrouve en 2025 : 10,1 % en province Sud contre 3,3 % en 3ᵉ dans
# l'[Hexagone en 2024](https://www.ofdt.fr/sites/ofdt/files/2026-03/note-enclass-2026.pdf).
#
# Pour le Pacifique, le seul tableau publié porte sur des tranches d'âge plus larges, sans la 3ᵉ. Le
# [rapport du Baromètre Santé Jeune 2025](https://data.gouv.nc/api/explore/v2.1/catalog/datasets/bsj-2025/attachments/barometresantejeune25_1pdf)
# donne, pour la Nouvelle-Calédonie (13-18 ans), la Polynésie française et Wallis-et-Futuna (13-17 ans) :
#
# | % | Nouvelle-Calédonie | Polynésie française | Wallis-et-Futuna |
# |---|---|---|---|
# | Tabac, 30 jours | 24 | 14 | 44 |
# | Alcool, 30 jours | 29 | 34 | 47 |
# | Cannabis, vie entière | 28 | 24 | 7 |
#
# Ces chiffres situent le contexte et ne se comparent pas directement à la 3ᵉ de la province Sud.

# %% [markdown]
# ## 5. Ce que ces résultats disent des ODD
#
# La [liste mondiale de l'ONU, révisée en 2026](https://unstats.un.org/sdgs/indicators/indicators-list/), sert de
# référence. La table `correspondance_odd` de la base relie chaque indicateur à une cible et qualifie ce lien :
# **contenu proche** (même objet, autre population), **thématique** (même sujet, autre mesure) ou **contexte**.

# %% [hide-input]
q("SELECT cible, indicateur, indicateur_onu, lien, note FROM correspondance_odd ORDER BY cible, lien, indicateur")

# %% [markdown]
# Le tableau suivant donne, pour 2025, la part d'élèves concernés par les indicateurs rattachés, selon le genre, l'âge
# et la zone du collège. Il s'inscrit dans l'esprit de la cible 17.18 sur les données ventilées, sans couvrir le revenu
# ni le handicap, et ne se compare pas directement aux indicateurs de l'ONU.

# %% [hide-input]
IND = {"victime_verbale": "Violence verbale", "victime_verbale_en_ligne": "Violence verbale en ligne", "victime_physique": "Violence physique",
       "victime_sexuelle": "Violence sexuelle", "tabac_30j": "Tabac, 30 j", "alcool_30j": "Alcool, 30 j", "cannabis_30j": "Cannabis, 30 j"}
h = q("SELECT * FROM harmonise WHERE edition = 2025")
for c in list(IND)[:4]:
    h[c] = (h[c] != "Jamais").where(h[c].notna())
GROUPES = [("Ensemble", h.index == h.index), ("Filles", h.genre == "Fille"), ("Garçons", h.genre == "Garçon"), ("14 ans", h.age == "14 ans"), ("15 ans", h.age == "15 ans")]
GROUPES += [(z, h.zone_college == z) for z in ["Nouméa", "Dumbéa", "Paita", "Mont-Dore / Yaté / Île des Pins", "Bourail / La Foa / Thio"]]
print("effectif le plus petit :", min(int(m.sum()) for _, m in GROUPES))
pd.DataFrame({nom: {lib: pct(h.loc[m, c].dropna().astype(float).mean()) for c, lib in IND.items()} for nom, m in GROUPES})

# %% [markdown]
# **Cible 4.a, un cadre scolaire sûr et non violent.** Cette cible n'a pas d'indicateur mondial sur le harcèlement dans la
# liste de 2026 ; seul 4.a.1 y figure, sur les services de base des écoles. L'UNESCO suit un indicateur thématique
# [4.a.2 sur le harcèlement](https://uis.unesco.org/en/glossary-term/percentage-students-experiencing-bullying-last-12-months-primary-and-b-lower-secondary),
# que BDMC ne reproduit pas : l'enquête ne limite pas les violences au cadre scolaire.
#
# **Cible 16.1, réduire les violences.** C'est le lien le plus proche : l'indicateur 16.1.3 mesure les violences
# physiques, psychologiques et sexuelles sur 12 mois. Mais il vise la population générale, et BDMC les élèves de 3ᵉ.
# Les violences verbales n'approchent qu'une partie de la violence psychologique, d'où un lien seulement thématique.
#
# **ODD 3, santé et consommations.** L'indicateur 3.a.1 vise le tabac chez les 15 ans ou plus, et 3.5.2 des litres d'alcool
# pur. La [base ODD du Pacifique](https://pacificdata.org/data/dataset/sdg-country-package-for-new-caledonia-dv-sdg-nc)
# donne 8,19 litres par habitant de 15 ans ou plus en Nouvelle-Calédonie en 2023 et en 2024, ce qui peut indiquer une
# estimation reportée. Ce repère porte sur la population de 15 ans ou plus et ne se compare pas à une part d'élèves. Aucune
# série sur le tabac ou sur les violences subies (16.1.3) n'y a été repérée pour ce territoire ; seuls y figurent les
# homicides (16.1.1), de 2006 à 2009. Les réponses sur le bien-être relèvent de la cible 3.4, mais ne mesurent pas le suicide (3.4.2).
#
# **Ce qu'il faudrait pour aller plus loin.** Répéter les mêmes questions à chaque édition permettrait de suivre une
# tendance. Seuls les indicateurs de `comparabilite` s'y prêtent aujourd'hui, et l'âge des répondants pèse sur leur lecture.

# %% [markdown]
# ## 6. Limites
#
# - **Une photographie.** Chaque élève est interrogé une fois : on observe des liens, pas des causes.
# - **Des réponses déclarées.** Les violences et les consommations sont celles que les élèves acceptent de dire.
#   Le mal-être peut aussi influencer ce qu'on déclare.
# - **Une participation non établie.** Pour 2025, les sources donnent 83 % à 88 % selon le dénominateur retenu, et
#   les absents le jour de l'enquête manquent, peut-être les élèves les plus concernés.
# - **Une seule année pour l'attente.** Les questions sur l'attente datent de 2025, celle sur le trajet de 2022 :
#   les deux ne se croisent pas, et aucune évolution n'est mesurable.
# - **Pas de distance.** Ni la distance au collège ni le lieu d'attente ne sont connus.
# - **Des intervalles sans doute trop étroits.** Ni pondération ni prise en compte des élèves d'une même classe : les
#   réponses d'une classe peuvent se ressembler.
# - **Plusieurs tests.** Beaucoup de liens ont été examinés : un résultat isolé, proche de la limite, peut venir du hasard.
# - **Un comparatif étroit.** Quatre indicateurs seulement, un an d'écart, et un calendrier scolaire différent.
#
# Ces limites et les sources sont détaillées dans le rapport de comparaison du dépôt du projet.
