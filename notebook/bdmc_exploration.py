# %% [markdown]
# # Bien dans mes Claquettes 2022 → 2025 : exploration
#
# Les enquêtes **« Bien dans mes Claquettes »** interrogent l'ensemble des élèves de 3ᵉ des collèges
# publics et privés de la province Sud : famille, collège, loisirs, consommations, violences, écrans,
# bien-être. Deux éditions sont publiées en open data par l'Agence Sanitaire et Sociale de la
# Nouvelle-Calédonie :
# [2022](https://data.gouv.nc/explore/dataset/bdmc22/) (2 481 élèves) et
# [2025](https://data.gouv.nc/explore/dataset/bdmc25/) (2 411 élèves).
#
# Ce notebook est une **phase exploratoire** : il met les deux éditions sur une même échelle quand
# c'est possible, repère ce qui bouge et ce qui distingue les élèves entre eux, et signale ce qui
# n'est pas comparable. Il prépare un rapport thématique, il ne le remplace pas.
#
# 1. **Les données** — une base DuckDB construite à partir des deux fichiers Excel
# 2. **Qui a répondu ?** — les deux promotions sont-elles comparables ?
# 3. **Ce qui a changé entre 2022 et 2025** — 40 indicateurs harmonisés
# 4. **Consommations** — tabac, alcool, cannabis, vapotage
# 5. **Violences subies et commises**
# 6. **Territoires** — les cinq zones de collèges
# 7. **Ce que 2025 permet de voir en plus** — estime de soi, écrans, réseaux sociaux
# 8. **Méthode et limites**
# 9. **Pistes pour le rapport**
#
# **Comment lire ce notebook.** Chaque graphique est précédé d'un encadré **Lecture du graphique** (ce qui
# est mesuré, sur quels élèves, comment le lire) et suivi des constats. Les graphiques sont interactifs :
# survoler pour le détail, cliquer la légende pour masquer une série. Le code Python et SQL est masqué ;
# il reste consultable avec les boutons *Show hidden code* et *Show hidden cell* de Kaggle, et dans l'onglet *Input*.
#
# *Données : ASS-NC pour la province Sud, [Licence Ouverte v2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).*

# %% [hide-all]
import glob
import os

import duckdb
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
from IPython.display import Markdown, display
from plotly.subplots import make_subplots

pio.renderers.default = "notebook"  # embarque plotly.js : graphiques visibles dans la visionneuse Kaggle, sans Internet

DB = os.environ.get("BDMC_DB") or glob.glob("/kaggle/input/**/bdmc.duckdb", recursive=True)[0]
db = duckdb.connect(DB, read_only=True)


def q(sql):
    return db.sql(sql).df()


q("FROM build_info")

# %% [hide-all]
# Charte : encre et grilles discrètes, une couleur par édition et par genre, toujours les mêmes.
INK, INK2, MUTED, GRID, AXIS, SURFACE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
EDITION = {2022: "#eb6834", 2025: "#2a78d6"}
GENRE = {"Fille": "#6250d6", "Garçon": "#1baf7a"}
ORDINAL = ["#86b6ef", "#2a78d6", "#104281"]  # classes ordonnées (jamais → souvent)
SEQUENTIAL = [[0, "#cde2fb"], [1, "#104281"]]
DIVERGING = [[0, "#2a78d6"], [0.5, "#f0efec"], [1, "#e34948"]]  # baisse ← 0 → hausse

pio.templates["bdmc"] = go.layout.Template(layout=dict(
    font=dict(family="system-ui, -apple-system, 'Segoe UI', sans-serif", size=13, color=INK2),
    title=dict(font=dict(size=16, color=INK), x=0, xanchor="left"),
    paper_bgcolor=SURFACE, plot_bgcolor=SURFACE,
    xaxis=dict(gridcolor=GRID, linecolor=AXIS, zeroline=False, ticks="", tickfont=dict(color=MUTED), automargin=True),
    yaxis=dict(gridcolor=GRID, linecolor=AXIS, zeroline=False, ticks="", tickfont=dict(color=INK2), automargin=True),
    legend=dict(orientation="h", x=1, xanchor="right", y=1.06, yanchor="bottom", title_text=""),
    hoverlabel=dict(bgcolor="white", bordercolor=GRID, font=dict(color=INK)),
    margin=dict(l=10, r=20, t=110, b=40),
    barcornerradius=4, bargap=0.25, bargroupgap=0.08,
))
pio.templates.default = "bdmc"
BAR = dict(marker_line_width=2, marker_line_color=SURFACE)  # 2 px d'écart entre barres voisines


def pct(x):
    return f"{100 * x:.1f} %".replace(".", ",")


# %% [markdown]
# ## 1. Les données
#
# Les deux fichiers Excel de data.gouv.nc ne sont pas construits de la même façon : 369 colonnes
# nommées par des codes courts en 2022 (une colonne par case cochée), 209 colonnes nommées par
# l'intitulé complet de la question en 2025 (les cases cochées regroupées en codes « 1 3 5 »).
# La base `bdmc.duckdb` jointe à ce notebook les rassemble :
#
# | table | contenu |
# |---|---|
# | `reponse_2022`, `reponse_2025` | les réponses brutes ; en 2025 les colonnes sont renommées par leur code question (`VSC4a`…) |
# | `question_2025` | code → intitulé complet de chaque question 2025 |
# | `choix_multiple_2025` | les réponses à choix multiples 2025 décodées, une ligne par case cochée |
# | `harmonise` | **une ligne par élève et par édition**, 49 indicateurs mis sur une même échelle |
# | `comparabilite` | pour chaque indicateur : thème, niveau de comparabilité et note de recodage |
# | `correspondance_odd` | rattachement des indicateurs aux cibles ODD de l'ONU, avec le niveau de lien et ses limites |
#
# Le script de construction est publié avec le dataset.
#
# **Télécharger la base.** Kaggle ne peut pas afficher un fichier DuckDB (format binaire), mais on peut
# le télécharger :
#
# - depuis l'onglet *Input* de ce notebook (`bdmc.duckdb`, bouton de téléchargement) ;
# - depuis la [page du dataset Kaggle](https://www.kaggle.com/datasets/maudgranger/bien-dans-mes-claquettes) ;
# - dans les pièces jointes de chaque [release GitHub](https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases),
#   avec `harmonise.parquet` et `comparabilite.csv`.
#
# La cellule suivante présente la base ouverte par ce notebook.

# %% [hide-input]
info = dict(db.execute("SELECT cle, valeur FROM build_info").fetchall())
taille = f"{os.path.getsize(DB) / 1e6:.1f}".replace(".", ",")
display(Markdown(
    f"**Base utilisée** : `{DB}` ({taille} Mo).<br>"
    f"Version **{info.get('version', 'inconnue')}**, construite le {info['construit_le'][:10]} "
    f"avec DuckDB {info['duckdb']}."
))
tables = q("SELECT table_name FROM duckdb_tables() WHERE schema_name = 'main' ORDER BY 1").table_name
q(" UNION ALL ".join(f"SELECT '{t}' AS \"table\", count(*) AS lignes FROM {t}" for t in tables))

# %% [hide-input]
q("""
    SELECT niveau, count(*) AS indicateurs, string_agg(libelle, ' · ' ORDER BY libelle) AS exemples
    FROM comparabilite GROUP BY niveau ORDER BY indicateurs DESC
""")

# %% [markdown]
# **Identique** : même question, mêmes modalités. **Recodé** : même question, mais les modalités de
# 2022 (souvent plus fines) ont été regroupées sur celles de 2025. **Libellé modifié** : la question ou sa
# définition a changé ; l'écart entre éditions se discute (voir la colonne `note` et la section 8). Tout le reste (estime de soi,
# temps d'écran, communauté d'appartenance…) a changé de formulation ou d'échelle : il reste
# consultable dans les tables brutes mais n'est pas comparé ici.

# %% [markdown]
# ## 2. Qui a répondu ?
#
# Avant de comparer deux promotions, il faut vérifier qu'elles se ressemblent. Une différence de
# composition (une autre structure d'âge, plus d'élèves vivant en tribu…) peut à elle seule faire
# bouger un indicateur.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la répartition des élèves selon six caractéristiques (genre, âge, zone du
#   collège, lieu de vie, personnes avec qui ils vivent, aisance financière perçue des parents).
# - **Sur qui** : tous les répondants de chaque édition ; les pourcentages sont calculés sur l'ensemble
#   de l'édition, non-réponses comprises (elles ne sont pas affichées).
# - **Comment lire** : une barre orange (2022) et une barre bleue (2025) par modalité. Deux barres de même
#   longueur signifient une composition identique. Le survol donne le pourcentage et le nombre d'élèves.

# %% [hide-input]
PROFIL = [
    ("genre", "Genre", ["Fille", "Garçon", "Autre"]),
    ("age", "Âge", ["13 ans ou moins", "14 ans", "15 ans", "16 ans", "17 ans ou plus"]),
    ("zone_college", "Zone du collège", None),
    ("lieu_vie", "Lieu de vie", None),
    ("vit_avec", "Vit avec", None),
    ("aisance_financiere", "Parents à l'aise financièrement", ["Plutôt vrai", "Plutôt faux", "Je ne sais pas"]),
]
fig = make_subplots(rows=3, cols=2, subplot_titles=[t for _, t, _ in PROFIL],
                    horizontal_spacing=0.28, vertical_spacing=0.09)
for i, (col, _, order) in enumerate(PROFIL):
    d = q(f"""SELECT edition, {col} AS modalite, count(*) * 1.0 / sum(count(*)) OVER (PARTITION BY edition) AS p,
                     count(*) AS n
              FROM harmonise GROUP BY 1, 2""")
    order = order or d.groupby("modalite").p.mean().sort_values().index.tolist()[::-1]
    for ed in (2022, 2025):
        s = d[d.edition == ed].set_index("modalite").reindex(order)
        fig.add_bar(y=order, x=s.p, orientation="h", name=str(ed), marker_color=EDITION[ed], **BAR,
                    legendgroup=str(ed), showlegend=i == 0, customdata=s.n,
                    hovertemplate=f"<b>%{{y}}</b><br>{ed} : %{{x:.1%}} (%{{customdata}} élèves)<extra></extra>",
                    row=i // 2 + 1, col=i % 2 + 1)
fig.update_yaxes(autorange="reversed", showgrid=False)
fig.update_xaxes(tickformat=".0%")
fig.update_layout(title="Profil des répondants, 2022 et 2025", height=980, barmode="group")
fig.show()

# %% [markdown]
# Les deux promotions se ressemblent sur l'essentiel : autant de filles que de garçons, même répartition
# entre les zones de collège, même structure familiale, même perception de l'aisance financière des
# parents (78 % « plutôt vrai » dans les deux cas). Deux différences sont à garder en tête :
#
# - **la promotion 2025 est plus jeune** : 20 % d'élèves de 15 ans contre 29 % en 2022, et 8 % de 13 ans ou
#   moins contre 2,5 %. Comme les consommations augmentent avec l'âge, une partie de leur baisse pourrait
#   venir de là ; la section 3 vérifie ce point ;
# - **plus d'élèves déclarent vivre en tribu** : 11 % contre 7 %. La question a toutefois changé : 2022 précisait
#   « en semaine, quand il y a cours », ce qui peut modifier la réponse d'un élève interne.

# %% [markdown]
# ## 3. Ce qui a changé entre 2022 et 2025
#
# Les 40 indicateurs comparables entre les deux éditions sont ramenés à une proportion d'élèves
# concernés : par exemple « victime au moins une fois » pour une question à plusieurs fréquences.
# L'enquête vise toute la promotion, mais deux promotions différentes varient naturellement d'une année sur
# l'autre. Chaque écart est donc accompagné d'un intervalle de confiance à 95 % : un écart dont
# l'intervalle contient 0 ne se distingue pas de cette variation.

# %% [hide-all]
# (clé, thème, libellé, expression SQL vraie / fausse sur la table harmonise)
INDICATEURS = [
    ("tabac_30j", "Consommations", "Tabac, 30 derniers jours", "tabac_30j"),
    ("alcool_30j", "Consommations", "Alcool, 30 derniers jours", "alcool_30j"),
    ("cannabis_30j", "Consommations", "Cannabis, 30 derniers jours", "cannabis_30j"),
    ("vapotage_vie", "Consommations", "A déjà vapoté", "vapotage_vie"),
    ("famille_tabac", "Consommations", "Des fumeurs dans la famille proche", "famille_tabac"),
    ("famille_vapotage", "Consommations", "Des vapoteurs dans la famille proche", "famille_vapotage"),
    ("famille_alcool", "Consommations", "De l'alcool dans la famille proche", "famille_alcool"),
    ("famille_cannabis", "Consommations", "Du cannabis dans la famille proche", "famille_cannabis"),
    ("victime_verbale", "Violences", "Victime de violence verbale", "victime_verbale <> 'Jamais'"),
    ("victime_verbale_en_ligne", "Violences", "Victime de violence verbale en ligne", "victime_verbale_en_ligne <> 'Jamais'"),
    ("victime_physique", "Violences", "Victime de violence physique", "victime_physique <> 'Jamais'"),
    ("victime_sexuelle", "Violences", "Victime de violence sexuelle", "victime_sexuelle <> 'Jamais'"),
    ("temoin_violence", "Violences", "Témoin de violences", "temoin_violence <> 'Jamais'"),
    ("peur_violence_en_ligne", "Violences", "Peur de la violence en ligne", "peur_violence_en_ligne"),
    ("auteur_fait_du_mal", "Violences", "A fait du mal à quelqu'un", "auteur_fait_du_mal"),
    ("groupe_harcelement", "Violences", "A participé à un harcèlement en groupe", "groupe_harcelement"),
    ("groupe_violence_physique", "Violences", "A participé à une violence physique en groupe", "groupe_violence_physique"),
    ("partage_contenu_degradant", "Violences", "A partagé un contenu dégradant", "partage_contenu_degradant"),
    ("auteur_rapport_force", "Violences", "A forcé quelqu'un à un rapport sexuel", "auteur_rapport_force"),
    ("vol", "Délinquance", "A volé quelque chose", "vol"),
    ("vandalisme", "Délinquance", "A vandalisé ou tagué", "vandalisme"),
    ("agression_pour_voler", "Délinquance", "A agressé pour voler", "agression_pour_voler"),
    ("effraction", "Délinquance", "Effraction pour voler", "effraction"),
    ("absences", "Collège", "Absent sans permission (30 j)", "absences_30j <> '0 demi-journée'"),
    ("bon_eleve", "Collège", "Se dit bon ou très bon élève", "perception_eleve IN ('Bon', 'Très bon')"),
    ("aisance", "Famille", "Parents à l'aise financièrement", "aisance_financiere = 'Plutôt vrai'"),
    ("payent_activites", "Famille", "Parents paient les activités souhaitées", "parents_payent_activites = 'Plutôt vrai'"),
    ("seul_soiree", "Famille", "Seul toute une soirée (7 j)", "seul_toute_la_soiree_7j <> 'Jamais'"),
    ("sorti_19h", "Famille", "Sorti sans ses parents après 19h (7 j)", "sorti_apres_19h_7j <> 'Jamais'"),
    ("rentre_22h", "Famille", "Rentré sans ses parents après 22h (7 j)", "rentre_apres_22h_7j <> 'Jamais'"),
    ("plus_de_temps", "Famille", "Voudrait plus de temps avec ses parents", "veut_plus_de_temps_parents"),
    ("pratique_loisirs", "Loisirs", "Activité sportive ou culturelle sur le temps libre", "pratique_loisirs"),
    ("quartier", "Loisirs", "Participe aux activités du quartier", "participe_activites_quartier"),
    ("transport", "Loisirs", "Un transport payé l'aiderait", "transport_paye_aiderait LIKE 'Oui%'"),
    ("controle_parental", "Écrans", "Activité en ligne contrôlée par les adultes", "controle_parental"),
    ("internet_reseaux_sociaux", "Écrans", "En ligne : réseaux sociaux", "internet_reseaux_sociaux"),
    ("internet_streaming", "Écrans", "En ligne : streaming", "internet_streaming"),
    ("internet_jeux_video", "Écrans", "En ligne : jeux vidéo", "internet_jeux_video"),
    ("reveil_avant_5h", "Rythmes", "Réveil à 5h ou avant les jours de cours", "heure_reveil IN ('Avant 4h', 'Entre 4h et 5h')"),
    ("coucher_apres_22h", "Rythmes", "Endormi après 22h les jours de cours", "heure_coucher IN ('Entre 22h et minuit', 'Après minuit')"),
]
THEMES = list(dict.fromkeys(t for _, t, _, _ in INDICATEURS))
LIBELLE = {k: lib for k, _, lib, _ in INDICATEURS}
THEME = {k: t for k, t, _, _ in INDICATEURS}

db.execute("CREATE OR REPLACE TEMP TABLE indicateur AS " + " UNION ALL ".join(
    f"SELECT edition, id_eleve, genre, zone_college, '{k}' AS cle, ({expr})::BOOLEAN AS valeur FROM harmonise"
    for k, _, _, expr in INDICATEURS))


def evolution(by=None):
    """Part par édition, écart 2025 − 2022 et son IC à 95 %, éventuellement par groupe."""
    g = f"{by}, " if by else ""
    d = q(f"SELECT {g}cle, edition, avg(valeur::INT) AS p, count(valeur) AS n FROM indicateur "
          f"WHERE valeur IS NOT NULL GROUP BY ALL")
    w = d.pivot_table(index=([by] if by else []) + ["cle"], columns="edition", values=["p", "n"]).reset_index()
    w.columns = [f"{a}{b}" for a, b in w.columns]
    w["ecart"] = w.p2025 - w.p2022
    se = np.sqrt(w.p2022 * (1 - w.p2022) / w.n2022 + w.p2025 * (1 - w.p2025) / w.n2025)
    w["ic_bas"], w["ic_haut"] = w.ecart - 1.96 * se, w.ecart + 1.96 * se
    w["significatif"] = (w.ic_bas > 0) | (w.ic_haut < 0)
    w["theme"], w["libelle"] = w.cle.map(THEME), w.cle.map(LIBELLE)
    return w


evo = evolution()

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : pour chacun des 40 indicateurs, la part des élèves concernés en 2022 et en
#   2025. Les indicateurs sont regroupés en 8 thèmes et triés, dans chaque thème, par niveau 2025.
# - **Sur qui** : tous les répondants de chaque édition ; les non-réponses à une question sont exclues du
#   calcul de cet indicateur.
# - **Comment lire** : sur chaque ligne, le point orange donne 2022 et le point bleu 2025, reliés par un
#   trait gris. Plus le trait est long, plus l'indicateur a bougé ; le sens se lit à la position du point
#   bleu. Le survol donne l'écart et son intervalle de confiance.
# - **À garder en tête** : le graphique ne distingue pas les écarts significatifs ; ils sont listés dans
#   le tableau qui suit.

# %% [hide-input]
counts = evo.theme.value_counts().reindex(THEMES)
fig = make_subplots(rows=len(THEMES), cols=1, shared_xaxes=True, vertical_spacing=0.025,
                    row_heights=counts.tolist(), subplot_titles=THEMES)
for r, theme in enumerate(THEMES, 1):
    d = evo[evo.theme == theme].sort_values("p2025")
    for _, row in d.iterrows():
        fig.add_scatter(x=[row.p2022, row.p2025], y=[row.libelle] * 2, mode="lines",
                        line=dict(color=AXIS, width=2), hoverinfo="skip", showlegend=False, row=r, col=1)
    hover = ("<b>%{y}</b><br>2022 : %{customdata[0]:.1%} · 2025 : %{customdata[1]:.1%}<br>"
             "écart %{customdata[2]:+.1%} (IC 95 % %{customdata[3]:+.1%} à %{customdata[4]:+.1%})<extra></extra>")
    cd = d[["p2022", "p2025", "ecart", "ic_bas", "ic_haut"]].to_numpy()
    for ed in (2022, 2025):
        fig.add_scatter(x=d[f"p{ed}"], y=d.libelle, mode="markers", name=str(ed), legendgroup=str(ed),
                        showlegend=r == 1, customdata=cd, hovertemplate=hover,
                        marker=dict(size=10, color=EDITION[ed], line=dict(width=2, color=SURFACE)), row=r, col=1)
for a in fig.layout.annotations:
    a.update(x=0, xanchor="left", font=dict(size=13, color=INK))
fig.update_xaxes(tickformat=".0%", range=[0, 1])
fig.update_yaxes(showgrid=False)
fig.update_layout(title="Part des élèves concernés, 2022 → 2025", height=24 * len(evo) + 60 * len(THEMES) + 120)
fig.show()

# %% [hide-input]
t = evo[evo.significatif].assign(abs=lambda d: d.ecart.abs()).sort_values("abs", ascending=False)
display(Markdown(f"**{len(t)} indicateurs sur {len(evo)}** évoluent au-delà de la variation attendue entre deux promotions :"))
t.assign(**{
    "2022": t.p2022.map(pct), "2025": t.p2025.map(pct),
    "écart (points)": [f"{100 * e:+.1f}".replace(".", ",") for e in t.ecart],
    "IC 95 %": [f"{100 * a:+.1f} à {100 * b:+.1f}".replace(".", ",") for a, b in zip(t.ic_bas, t.ic_haut)],
})[["theme", "libelle", "2022", "2025", "écart (points)", "IC 95 %"]].rename(
    columns={"theme": "thème", "libelle": "indicateur"}).reset_index(drop=True)

# %% [markdown]
# Le mouvement d'ensemble est une **baisse** : 18 des 24 écarts nets vont dans ce sens, dont
# quatre à lire avec réserve : absences, cannabis, vapotage et heure de coucher, dont la question a changé.
#
# - **Les absences sans permission** : 22 % des élèves en 2025 contre 37 % en 2022. La question a changé
#   (« jours » au lieu de « demi-journées », et « sans que tes parents ou tuteur ne soient au courant » ajouté
#   en 2025) : c'est une rupture de série probable, à ne pas lire comme une baisse équivalente de l'absentéisme.
# - **Les quatre consommations baissent** : vapotage (60 % → 50 %), alcool (32 % → 24 %), tabac (26 % → 21 %),
#   cannabis (14 % → 10 %). Le rajeunissement de la promotion n'explique pas tout, mais il pèse. Chez les
#   élèves de 14 ans (70 % des répondants), l'alcool passe de 31 % à 23 % et le vapotage de 60 % à 50 %.
#   À structure d'âge de 2022, l'écart se réduit toutefois de −5,2 à −3,0 points pour le tabac et de −4,3 à
#   −2,9 points pour le cannabis (écarts non testés). Chez les 15 ans, ces deux produits ne montrent pas de
#   baisse (tabac 28 % → 32 %, cannabis 16 % → 17 %) : ces écarts, non testés, sont compatibles avec une stabilité.
#   Dans le même temps, **le vapotage progresse dans les familles** (70 % → 80 % des élèves ont un vapoteur
#   dans leur entourage proche).
# - **Moins de violences** subies, vues et commises, sauf deux indicateurs rares qui augmentent : avoir
#   agressé quelqu'un pour le voler (6,8 % → 8,8 %) et avoir forcé quelqu'un à un rapport sexuel (1,1 % →
#   1,9 %, soit 46 élèves). Sur de tels effectifs, c'est un point de vigilance plus qu'une tendance.
# - **On se couche plus tôt** (31 % → 23 % après 22h), mais la question est passée d'une case à cocher à une
#   heure saisie : une partie de l'écart peut venir de ce changement.
# - **En ligne**, moins de streaming et de réseaux sociaux déclarés, plus de jeux vidéo et de contrôle parental.
#
# Ces baisses demandent une explication avant d'être lues comme un progrès. La promotion 2025 a vécu les
# événements de 2024, et les conditions de passation ont pu changer. Le protocole des deux éditions est à
# comparer.

# %% [markdown]
# ## 4. Consommations
#
# Les questions sur le tabac et l'alcool sont **posées dans les mêmes termes** en 2022 et en 2025. Pour le
# cannabis, les synonymes proposés changent ; pour le vapotage, « fumé » devient « vapoté (fumé) ». Cela reste
# le terrain le plus solide pour une comparaison, sous cette réserve et celle de l'âge (section 3).

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part des élèves ayant consommé du tabac, de l'alcool ou du cannabis au
#   cours des 30 derniers jours, et la part de ceux qui ont déjà vapoté au moins une fois dans leur vie.
# - **Sur qui** : les filles et les garçons de chaque édition (la modalité « Autre », de très faible
#   effectif, n'est pas représentée) ; non-réponses exclues.
# - **Comment lire** : un panneau par produit ; dans chaque panneau, filles à gauche, garçons à droite,
#   2022 en orange et 2025 en bleu. Le survol donne le nombre d'élèves répondants.

# %% [hide-input]
CONSO = ["tabac_30j", "alcool_30j", "cannabis_30j", "vapotage_vie"]
d = evolution("genre")
d = d[d.cle.isin(CONSO) & d.genre.isin(["Fille", "Garçon"])]
fig = make_subplots(rows=1, cols=4, subplot_titles=["Tabac (30 j)", "Alcool (30 j)", "Cannabis (30 j)", "Vapotage (déjà)"],
                    shared_yaxes=True, horizontal_spacing=0.03)  # titres courts : pas de chevauchement en fenêtre étroite
for j, c in enumerate(CONSO, 1):
    s = d[d.cle == c].set_index("genre").reindex(["Fille", "Garçon"])
    for ed in (2022, 2025):
        fig.add_bar(x=s.index, y=s[f"p{ed}"], name=str(ed), marker_color=EDITION[ed], **BAR,
                    legendgroup=str(ed), showlegend=j == 1, text=s[f"p{ed}"].map(lambda v: f"{v:.0%}"),
                    textposition="outside", textfont=dict(color=INK2, size=11),
                    customdata=s[f"n{ed}"], hovertemplate=f"%{{x}}, {ed} : %{{y:.1%}} (n = %{{customdata}})<extra></extra>",
                    row=1, col=j)
fig.update_yaxes(tickformat=".0%", range=[0, 0.75])
fig.update_layout(title="Consommations selon le genre", barmode="group", height=430)
fig.show()

# %% [markdown]
# **Les filles consomment plus que les garçons**, dans les deux éditions et pour les quatre produits. L'écart
# est le plus net pour le vapotage : 58 % des filles l'ont déjà essayé en 2025, contre 42 % des garçons.
#
# **L'entourage familial est fortement associé aux consommations.** En 2025, 18 % des élèves dont un proche
# consomme du cannabis en ont consommé dans le mois, contre 2 % des autres. Pour le tabac, c'est 25 %
# contre 6 %. Il s'agit d'une **association**, pas d'un lien de cause à effet : elle mêle l'exemple familial,
# l'accès au produit et le contexte social.

# %% [hide-input]
d = q("""
    WITH x AS (
        SELECT edition, 'Tabac (30 j)' AS produit, famille_tabac AS famille, tabac_30j AS conso FROM harmonise
        UNION ALL SELECT edition, 'Alcool (30 j)', famille_alcool, alcool_30j FROM harmonise
        UNION ALL SELECT edition, 'Cannabis (30 j)', famille_cannabis, cannabis_30j FROM harmonise
        UNION ALL SELECT edition, 'Vapotage (déjà)', famille_vapotage, vapotage_vie FROM harmonise)
    SELECT edition, produit, CASE WHEN famille THEN 'Consommateurs dans la famille' ELSE 'Pas de consommateurs dans la famille' END AS famille,
           avg(conso::INT) AS p, count(*) AS n
    FROM x WHERE famille IS NOT NULL AND conso IS NOT NULL GROUP BY ALL ORDER BY ALL""")
piv = d.pivot_table(index=["produit", "edition"], columns="famille", values="p")
piv["rapport"] = piv.iloc[:, 0] / piv.iloc[:, 1]
piv.style.format({c: "{:.1%}" for c in piv.columns[:2]} | {"rapport": "× {:.1f}"})

# %% [markdown]
# ## 5. Violences subies et commises
#
# Pour les violences subies, 2022 demandait le nombre exact de fois (« 1 fois », « 2 fois »… « plus de 5
# fois ») : il est regroupé ici sur les classes de 2025. Pour les violences commises et la délinquance,
# les classes de 2022 ne s'emboîtent pas dans celles de 2025 ; seul « au moins une fois » est comparé
# (section 3).

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : à quelle fréquence les élèves disent avoir subi quatre types de violence, ou
#   en avoir été témoins, au cours des 12 derniers mois.
# - **Sur qui** : les répondants de chaque édition à chaque question ; non-réponses exclues.
# - **Comment lire** : une barre par type de violence et par édition, la ligne 2022 au-dessus de la ligne
#   2025. Chaque barre totalise 100 % et se décompose de gauche à droite en « jamais » (bleu clair),
#   « 1 à 2 fois » et « 3 fois ou plus » (bleu foncé). Une partie foncée plus courte en 2025 signifie
#   moins de violences répétées.
# - **À garder en tête** : en 2022, les fréquences exactes ont été regroupées sur les classes de 2025.

# %% [hide-input]
VICTIME = [("victime_verbale", "Violence verbale"), ("victime_verbale_en_ligne", "Violence verbale en ligne"),
           ("victime_physique", "Violence physique"), ("victime_sexuelle", "Violence sexuelle"),
           ("temoin_violence", "Témoin de violences")]
CLASSES = ["Jamais", "1 à 2 fois", "3 fois ou plus"]
d = q(" UNION ALL ".join(
    f"SELECT edition, '{lib}' AS type, {c} AS classe, count(*) * 1.0 / sum(count(*)) OVER (PARTITION BY edition) AS p, count(*) AS n "
    f"FROM harmonise WHERE {c} IS NOT NULL GROUP BY 1, 2, 3" for c, lib in VICTIME))
d["ligne"] = d.type + " · " + d.edition.astype(str)
rows = [f"{lib} · {ed}" for _, lib in VICTIME for ed in (2022, 2025)]
fig = go.Figure()
for cl, color in zip(CLASSES, ORDINAL):
    s = d[d.classe == cl].set_index("ligne").reindex(rows)
    fig.add_bar(y=rows, x=s.p, orientation="h", name=cl, marker_color=color, **BAR, customdata=s.n,
                text=s.p.map(lambda v: f"{v:.0%}" if v >= 0.06 else ""), textposition="inside", insidetextanchor="middle",
                textfont=dict(color="#ffffff" if cl != "Jamais" else INK),
                hovertemplate="<b>%{y}</b><br>" + cl + " : %{x:.1%} (%{customdata} élèves)<extra></extra>")
fig.update_xaxes(tickformat=".0%", range=[0, 1])
fig.update_yaxes(autorange="reversed", showgrid=False)
fig.update_layout(title="Violences subies au cours des 12 derniers mois", barmode="stack", height=520)
fig.show()

# %% [markdown]
# La baisse porte surtout sur les **violences répétées**. Les victimes de violence verbale 3 fois ou plus
# passent de 30 % à 18 %, celles de violence physique répétée de 13 % à 7 %, les témoins répétés de 27 % à 16 %.
# La violence sexuelle fait exception : la part de victimes est stable (5,5 % → 5,7 %) et la part de victimes
# répétées augmente (1,2 % → 2,1 %).
#
# Une réserve : en 2022, l'élève choisissait un nombre exact (« 3 fois », « 4 fois »…), en 2025 une classe
# (« 3 fois ou plus »). Les deux présentations peuvent ne pas produire exactement les mêmes réponses.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : en 2025, la part des filles et des garçons concernés par 15 indicateurs de
#   violence et de délinquance : violences subies ou vues au moins une fois, peur de la violence en ligne,
#   violences commises, vol, vandalisme, agression pour voler, effraction.
# - **Sur qui** : les filles et les garçons de 2025 ; non-réponses exclues.
# - **Comment lire** : sur chaque ligne, le point violet donne les filles et le point vert les garçons. Plus
#   le trait qui les relie est long, plus l'écart entre les genres est grand. Les lignes sont triées par
#   niveau chez les filles.

# %% [hide-input]
d = evolution("genre")
d = d[d.theme.isin(["Violences", "Délinquance"]) & d.genre.isin(["Fille", "Garçon"])]
w = d.pivot_table(index="libelle", columns="genre", values="p2025").sort_values("Fille")
fig = go.Figure()
for _, (lib, row) in enumerate(w.iterrows()):
    fig.add_scatter(x=[row.Fille, row["Garçon"]], y=[lib] * 2, mode="lines", line=dict(color=AXIS, width=2),
                    hoverinfo="skip", showlegend=False)
for g in ("Fille", "Garçon"):
    fig.add_scatter(x=w[g], y=w.index, mode="markers", name=g + "s",
                    marker=dict(size=10, color=GENRE[g], line=dict(width=2, color=SURFACE)),
                    hovertemplate="<b>%{y}</b><br>" + g + "s : %{x:.1%}<extra></extra>")
fig.update_xaxes(tickformat=".0%")
fig.update_yaxes(showgrid=False)
fig.update_layout(title="Violences et délinquance en 2025, filles et garçons", height=560)
fig.show()

# %% [markdown]
# **Les filles sont plus souvent victimes, les garçons plus souvent auteurs.** En 2025 :
#
# - violence verbale subie : 46 % des filles, 38 % des garçons ; violence sexuelle subie : 7,5 % contre 3,7 % ;
# - peur de la violence en ligne : 46 % des filles, deux fois plus que les garçons (21 %) ;
# - avoir fait du mal à quelqu'un : 39 % des garçons, 30 % des filles ; vol : 40 % contre 31 % ;
#   vandalisme : 26 % contre 15 % ; effraction : 14 % contre 3 %.
#
# La violence sexuelle déclarée par les garçons a plus que doublé (1,6 % → 3,7 %), pendant que celle des
# filles a légèrement baissé (8,9 % → 7,5 %). C'est un point à approfondir.

# %% [markdown]
# ## 6. Territoires
#
# Le fichier 2025 ne donne pas la commune du collège mais cinq zones ; les neuf communes de 2022 y
# sont regroupées. Ces zones décrivent **où est le collège**, pas où vit l'élève. Les effectifs
# varient de 213 (Bourail / La Foa / Thio) à 1 076 élèves (Nouméa) : un écart de quelques points
# dans une petite zone peut relever du hasard.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : 14 indicateurs clés (consommations, violences, absences, sorties, loisirs,
#   sommeil) dans chacune des cinq zones de collège.
# - **Sur qui** : les élèves de chaque zone ; non-réponses exclues.
# - **Comment lire** : deux tableaux colorés côte à côte, une colonne par zone.
#   - À gauche, **le niveau en 2025** : plus la case est foncée, plus la part d'élèves concernés est élevée.
#   - À droite, **l'écart avec 2022** en points de pourcentage : bleu pour une baisse, rouge pour une
#     hausse, gris pour une stabilité. Un astérisque `*` signale un écart dont l'intervalle de confiance à
#     95 % exclut 0.
# - **À garder en tête** : la zone est celle du collège, pas celle du domicile de l'élève. Pour les absences,
#   la question a changé entre les éditions : le bleu ne mesure pas une baisse réelle de cette ampleur.

# %% [hide-input]
ZONES = ["Nouméa", "Dumbéa", "Paita", "Mont-Dore / Yaté / Île des Pins", "Bourail / La Foa / Thio"]
SELECTION = ["tabac_30j", "alcool_30j", "cannabis_30j", "vapotage_vie", "victime_verbale", "victime_physique",
             "auteur_fait_du_mal", "vol", "absences", "sorti_19h", "rentre_22h", "pratique_loisirs",
             "reveil_avant_5h", "coucher_apres_22h"]
z = evolution("zone_college")
z = z[z.cle.isin(SELECTION)]
v25 = z.pivot_table(index="cle", columns="zone_college", values="p2025").reindex(index=SELECTION, columns=ZONES)
dif = z.pivot_table(index="cle", columns="zone_college", values="ecart").reindex(index=SELECTION, columns=ZONES)
sig = z.pivot_table(index="cle", columns="zone_college", values="significatif").reindex(index=SELECTION, columns=ZONES)
ylab = [{"pratique_loisirs": "Activité sportive ou culturelle"}.get(c, LIBELLE[c]) for c in SELECTION]
xlab = ZONES  # noms complets, inclinés : lisibles même quand le notebook est affiché dans une fenêtre étroite
fig = make_subplots(rows=1, cols=2, shared_yaxes=True, horizontal_spacing=0.02,
                    subplot_titles=["Niveau en 2025", "Écart avec 2022 (points)"])
fig.add_heatmap(z=v25.values, x=xlab, y=ylab, colorscale=SEQUENTIAL, zmin=0, zmax=0.8, showscale=False,
                text=[[f"{v:.0%}" for v in r] for r in v25.values], texttemplate="%{text}",
                textfont=dict(size=11), xgap=2, ygap=2,
                hovertemplate="<b>%{y}</b><br>%{x}, 2025 : %{z:.1%}<extra></extra>", row=1, col=1)
lim = np.nanmax(np.abs(dif.values))
fig.add_heatmap(z=dif.values, x=xlab, y=ylab, colorscale=DIVERGING, zmin=-lim, zmax=lim, showscale=False,
                text=[[f"{100 * v:+.0f}" + ("*" if s else "") for v, s in zip(r, rs)] for r, rs in zip(dif.values, sig.values)],
                texttemplate="%{text}", textfont=dict(size=11, color=INK), xgap=2, ygap=2,
                hovertemplate="<b>%{y}</b><br>%{x} : %{z:+.1%} depuis 2022<extra></extra>", row=1, col=2)
fig.update_yaxes(autorange="reversed", showgrid=False)
fig.update_xaxes(tickangle=-45, showgrid=False)
fig.update_layout(title="Indicateurs clés par zone de collège", height=760)
fig.show()
display(Markdown("\\* écart dont l'intervalle de confiance à 95 % exclut 0. Bleu : baisse depuis 2022 ; rouge : hausse."))

# %% [markdown]
# - **Bourail / La Foa / Thio** a les consommations les plus élevées en 2025 : alcool 30 %, cannabis 19 %,
#   vapotage 64 %, contre 22 %, 7 % et 43 % à Nouméa.
# - **Nouméa** a les niveaux les plus bas sur la plupart des consommations, et la plus forte pratique
#   d'activités sur le temps libre (73 % contre 62 % à 67 % ailleurs).
# - **Paita** : un élève sur trois (34 %) se lève à 5h ou avant les jours de cours. C'est une piste à croiser
#   avec les nouvelles questions 2025 sur le transport (VSC6 à VSC12).
# - **La baisse des absences se retrouve dans toutes les zones** : de −14 à −19 points. La question ayant changé
#   entre les éditions, ce n'est pas la mesure d'une baisse réelle de cette ampleur.

# %% [markdown]
# ## 7. Ce que 2025 permet de voir en plus
#
# Plusieurs questions de 2025 sont nouvelles ou ont changé d'échelle. Elles ne se comparent pas à 2022,
# mais elles éclairent la situation actuelle.
#
# ### 7.1 L'estime de soi
#
# La question SM1 reprend les dix affirmations de l'**échelle d'estime de soi de Rosenberg**. Chaque
# réponse vaut de 1 (tout à fait en désaccord) à 4 (tout à fait en accord), en inversant les cinq
# affirmations négatives (« je me sens vraiment inutile »…) : le score va de 10 à 40.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la répartition du score d'estime de soi de Rosenberg en 2025.
# - **Sur qui** : les filles et les garçons qui ont répondu aux dix affirmations ; un élève avec une
#   réponse manquante n'a pas de score.
# - **Comment lire** : en abscisse, le score de 10 (très faible) à 40 (très forte) ; en ordonnée, la part
#   des filles (violet) ou des garçons (vert) qui obtiennent ce score. Une courbe décalée vers la gauche
#   signale une estime de soi plus basse. La moyenne de chaque genre figure dans la légende, et le
#   tableau sous le graphique donne moyenne, médiane et effectif, modalité « Autre » comprise.
# - **À garder en tête** : l'échelle n'existe pas sous cette forme en 2022 ; pas de comparaison possible.

# %% [hide-input]
db.execute("""
CREATE OR REPLACE TEMP TABLE estime AS
WITH r AS (
    SELECT '2025-' || IDENTIFIANT AS id_eleve, *
    FROM reponse_2025),
n AS (
    SELECT id_eleve, unnest(['SM1a', 'SM1b', 'SM1c', 'SM1d', 'SM1e', 'SM1f', 'SM1g', 'SM1h', 'SM1i', 'SM1j']) AS item,
           unnest([SM1a, SM1b, SM1c, SM1d, SM1e, SM1f, SM1g, SM1h, SM1i, SM1j]) AS reponse
    FROM r),
s AS (
    SELECT id_eleve, item,
           CASE reponse WHEN 'Tout à fait en désaccord' THEN 1 WHEN 'Plutôt en désaccord' THEN 2
                        WHEN 'Plutôt en accord' THEN 3 WHEN 'Tout à fait en accord' THEN 4 END AS v
    FROM n)
SELECT id_eleve,
       sum(CASE WHEN item IN ('SM1c', 'SM1e', 'SM1h', 'SM1i', 'SM1j') THEN 5 - v ELSE v END) AS score
FROM s GROUP BY id_eleve HAVING count(v) = 10
""")
d = q("""SELECT h.genre, e.score, count(*) AS n FROM estime e JOIN harmonise h USING (id_eleve)
         WHERE h.genre IN ('Fille', 'Garçon') GROUP BY ALL ORDER BY ALL""")
d["p"] = d.n / d.groupby("genre").n.transform("sum")
moy = q("""SELECT h.genre, avg(score) AS moyenne, median(score) AS mediane, count(*) AS n
           FROM estime e JOIN harmonise h USING (id_eleve) GROUP BY ALL ORDER BY 1""")
fig = go.Figure()
for g in ("Fille", "Garçon"):
    s = d[d.genre == g]
    m = moy.set_index("genre").moyenne[g]
    fig.add_scatter(x=s.score, y=s.p, mode="lines+markers", name=f"{g}s (moyenne {m:.1f})".replace(".", ","),
                    line=dict(color=GENRE[g], width=2), marker=dict(size=8, color=GENRE[g]),
                    customdata=s.n, hovertemplate=g + "s, score %{x} : %{y:.1%} (%{customdata} élèves)<extra></extra>")
fig.update_xaxes(title="score d'estime de soi (10 = très faible, 40 = très forte)", dtick=5)
fig.update_yaxes(tickformat=".0%", title="part des élèves")
fig.update_layout(title="Distribution du score d'estime de soi en 2025", height=420)
fig.show()
moy

# %% [markdown]
# **Les filles ont une estime de soi nettement plus basse** : 26,4 en moyenne contre 29,1 pour les garçons.
# 16,5 % des filles ont un score de 20 ou moins, ce qui revient en moyenne à être « plutôt en désaccord »
# avec les affirmations positives. C'est le cas de 6 % des garçons.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : la part des élèves « plutôt » ou « tout à fait » d'accord avec huit
#   affirmations sur leur bien-être (question SM2 de 2025).
# - **Sur qui** : les filles et les garçons de 2025 qui ont répondu à chaque affirmation.
# - **Comment lire** : sur chaque ligne, le point violet donne les filles et le point vert les garçons,
#   avec leur pourcentage. Les trois premières affirmations sont **positives** : plus le point est à
#   droite, mieux c'est. Les cinq suivantes (angoisse, colère, disputes, envie de se faire du mal ou d'en
#   faire aux autres) sont **négatives** : plus le point est à droite, plus la difficulté est répandue.
# - **À garder en tête** : question nouvelle en 2025, sans équivalent comparable en 2022.

# %% [hide-input]
SM2 = {"SM2a": "Je me sens en bonne santé", "SM2b": "Satisfait(e) de mon physique",
       "SM2c": "Je me sens utile, satisfait(e) de ma vie", "SM2d": "Penser à mon avenir m'angoisse",
       "SM2e": "J'ai du mal à contrôler ma colère", "SM2f": "Je me dispute souvent avec mon entourage",
       "SM2g": "J'ai parfois envie de me faire du mal", "SM2h": "J'ai parfois envie de faire du mal aux autres"}
d = q(" UNION ALL ".join(
    f"""SELECT '{lib.replace("'", "''")}' AS item, CASE CS1 WHEN 'Une fille' THEN 'Fille' WHEN 'Un garçon' THEN 'Garçon' END AS genre,
               avg(({c} LIKE '%en accord')::INT) AS p, count({c}) AS n
        FROM reponse_2025 WHERE CS1 IN ('Une fille', 'Un garçon') AND {c} IS NOT NULL GROUP BY ALL"""
    for c, lib in SM2.items()))
w = d.pivot_table(index="item", columns="genre", values="p").reindex(list(SM2.values()))
fig = go.Figure()
for lib, row in w.iterrows():
    fig.add_scatter(x=[row.Fille, row["Garçon"]], y=[lib] * 2, mode="lines", line=dict(color=AXIS, width=2),
                    hoverinfo="skip", showlegend=False)
for g in ("Fille", "Garçon"):
    fig.add_scatter(x=w[g], y=w.index, mode="markers+text", name=g + "s", text=w[g].map(lambda v: f"{v:.0%}"),
                    textposition="top center" if g == "Fille" else "bottom center", textfont=dict(size=11, color=INK2),
                    marker=dict(size=10, color=GENRE[g], line=dict(width=2, color=SURFACE)),
                    hovertemplate="<b>%{y}</b><br>" + g + "s d'accord : %{x:.1%}<extra></extra>")
fig.update_xaxes(tickformat=".0%", range=[0, 1])
fig.update_yaxes(autorange="reversed", showgrid=False)
fig.update_layout(title="Bien-être en 2025 : part des élèves plutôt ou tout à fait d'accord", height=480)
fig.show()

# %% [markdown]
# L'écart entre filles et garçons se retrouve sur presque toutes les affirmations. **40 % des filles disent
# avoir parfois envie de se faire du mal, contre 19 % des garçons** : c'est le signal le plus fort de
# l'exploration. 70 % des filles sont angoissées par leur avenir (56 % des garçons), et la moitié seulement
# est satisfaite de son physique (49 % contre 67 %). Seule l'envie de faire du mal aux autres est
# comparable (25 % et 27 %).
#
# Quand ils vont mal, 69 % des élèves cochent « je n'en parle à personne, je me débrouille seul(e) »,
# parfois en même temps qu'une autre réponse.
#
# ### 7.2 Écrans et réseaux sociaux

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le temps passé chaque jour devant un écran, les jours d'école et le week-end,
#   et les réseaux sociaux utilisés.
# - **Sur qui** : les élèves de 2025 qui ont répondu à chaque question.
# - **Comment lire** : trois panneaux.
#   - Les deux premiers répartissent les élèves par durée quotidienne : chaque panneau totalise 100 %.
#   - Le troisième donne la part des élèves qui utilisent chaque réseau social. Plusieurs réponses étaient
#     possibles, le total dépasse donc 100 %. La réponse « Autre » n'est pas affichée.
# - **À garder en tête** : les classes de durée ne sont pas les mêmes en semaine et le week-end, et le temps
#   d'écran n'est pas comparable à 2022.

# %% [hide-input]
ECRAN_SEM = ["Moins d'1h", "1h", "2h", "3h", "4h", "5h", "6h ou plus"]
ECRAN_WE = ["Moins de 2h", "2h à 4h", "4h à 6h", "6h à 8h", "8h à 10h", "Plus de 10h"]
sem = q("SELECT SD1 AS m, count(*) * 1.0 / sum(count(*)) OVER () AS p, count(*) AS n FROM reponse_2025 WHERE SD1 IS NOT NULL GROUP BY 1").set_index("m").reindex(ECRAN_SEM)
we = q("SELECT SD2 AS m, count(*) * 1.0 / sum(count(*)) OVER () AS p, count(*) AS n FROM reponse_2025 WHERE SD2 IS NOT NULL GROUP BY 1").set_index("m").reindex(ECRAN_WE)
rs = q("""SELECT libelle, count(DISTINCT id_eleve) * 1.0 / (SELECT count(*) FROM reponse_2025 WHERE SD3 IS NOT NULL) AS p,
                 count(DISTINCT id_eleve) AS n
          FROM choix_multiple_2025 WHERE question = 'SD3a' AND libelle <> 'Autre' GROUP BY 1 ORDER BY p""")
fig = make_subplots(rows=1, cols=3, horizontal_spacing=0.1,
                    subplot_titles=["Écran, jour d'école", "Écran, jour de week-end", "Réseaux sociaux utilisés"])
for j, s in ((1, sem), (2, we)):
    fig.add_bar(x=s.index, y=s.p, marker_color=EDITION[2025], **BAR, showlegend=False, customdata=s.n,
                text=s.p.map(lambda v: f"{v:.0%}"), textposition="outside", textfont=dict(size=11, color=INK2),
                hovertemplate="%{x} : %{y:.1%} (%{customdata} élèves)<extra></extra>", row=1, col=j)
fig.add_bar(y=rs.libelle, x=rs.p, orientation="h", marker_color=EDITION[2025], **BAR, showlegend=False,
            customdata=rs.n, text=rs.p.map(lambda v: f"{v:.0%}"), textposition="outside", textfont=dict(size=11, color=INK2),
            hovertemplate="%{y} : %{x:.1%} (%{customdata} élèves)<extra></extra>", row=1, col=3)
fig.update_yaxes(tickformat=".0%", row=1, col=1)
fig.update_yaxes(tickformat=".0%", row=1, col=2)
fig.update_xaxes(tickformat=".0%", range=[0, 1.05], row=1, col=3)
fig.update_xaxes(tickangle=-35, row=1, col=1)
fig.update_xaxes(tickangle=-35, row=1, col=2)
fig.update_layout(title="Écrans en 2025", height=460)
fig.show()

# %% [markdown]
# Les jours d'école, **44 % des élèves passent 4 heures ou plus devant un écran**, et un quart (24 %)
# 6 heures ou plus. Le week-end, plus de la moitié (52 %) dépasse 6 heures, et 27 % 10 heures. TikTok et
# Instagram (72 %) devancent YouTube (58 %) et Snapchat (47 %). L'écart entre filles et garçons est faible.
#
# ### 7.3 Premiers croisements
#
# Deux questions pour orienter la suite : l'estime de soi varie-t-elle avec le temps d'écran, et avec
# le fait d'avoir subi des violences ? Ce sont des **associations** observées dans une enquête
# transversale : elles ne disent pas ce qui cause quoi.

# %% [markdown]
# **Lecture du graphique**
#
# - **Ce qui est mesuré** : le score moyen d'estime de soi (de 10 à 40) des élèves de 2025.
# - **Sur qui** : les élèves qui ont un score d'estime de soi et qui ont répondu à la question croisée.
# - **Comment lire** : deux panneaux.
#   - À gauche, le score moyen selon le temps d'écran les jours d'école.
#   - À droite, le score moyen selon les violences subies au cours des 12 derniers mois : « Aucune » si
#     l'élève n'a subi aucun des quatre types de violence, sinon sa fréquence la plus élevée parmi eux.
#   - Chaque point est une moyenne ; la barre verticale donne son intervalle de confiance à 95 %. Deux
#     barres qui ne se chevauchent pas indiquent une différence nette. Le survol donne l'effectif.
# - **À garder en tête** : ce sont des associations, sans contrôle des autres facteurs (genre, âge…).

# %% [hide-input]
d = q("""
    SELECT r.SD1 AS ecran, avg(e.score) AS moyenne, stddev(e.score) / sqrt(count(*)) AS se, count(*) AS n
    FROM estime e JOIN reponse_2025 r ON e.id_eleve = '2025-' || r.IDENTIFIANT
    WHERE r.SD1 IS NOT NULL GROUP BY 1""").set_index("ecran").reindex(ECRAN_SEM)
v = q("""
    SELECT CASE WHEN victime_verbale = 'Jamais' AND victime_physique = 'Jamais' AND victime_sexuelle = 'Jamais'
                     AND victime_verbale_en_ligne = 'Jamais' THEN 'Aucune'
                WHEN victime_verbale = '3 fois ou plus' OR victime_physique = '3 fois ou plus'
                     OR victime_sexuelle = '3 fois ou plus' OR victime_verbale_en_ligne = '3 fois ou plus' THEN '3 fois ou plus'
                ELSE '1 à 2 fois' END AS violences,
           avg(score) AS moyenne, stddev(score) / sqrt(count(*)) AS se, count(*) AS n
    FROM estime JOIN harmonise USING (id_eleve)
    WHERE victime_verbale IS NOT NULL GROUP BY 1""").set_index("violences").reindex(["Aucune", "1 à 2 fois", "3 fois ou plus"])
fig = make_subplots(rows=1, cols=2, shared_yaxes=True, horizontal_spacing=0.06,
                    subplot_titles=["selon le temps d'écran (jours d'école)", "selon les violences subies (12 mois, au pire)"])
for j, s in ((1, d), (2, v)):
    fig.add_scatter(x=s.index, y=s.moyenne, mode="lines+markers", showlegend=False,
                    error_y=dict(array=1.96 * s.se, color=AXIS, thickness=2, width=0),
                    line=dict(color=EDITION[2025], width=2), marker=dict(size=9, color=EDITION[2025]),
                    customdata=s.n, hovertemplate="%{x} : %{y:.1f} (n = %{customdata})<extra></extra>", row=1, col=j)
fig.update_yaxes(title="score moyen d'estime de soi", row=1, col=1)
fig.update_xaxes(tickangle=-35, row=1, col=1)
fig.update_layout(title="Estime de soi moyenne en 2025 (barres : IC 95 %)", height=420)
fig.show()

# %% [markdown]
# L'estime de soi baisse avec le temps d'écran : 29,5 en moyenne pour une heure par jour, 26,3 pour 6 heures
# ou plus. Elle baisse aussi avec les violences subies, **à genre égal** : chez les filles, de 27,7 (aucune
# violence) à 24,5 (3 fois ou plus) ; chez les garçons, de 29,8 à 27,6. Un modèle qui prend en compte
# simultanément le genre, l'âge, les écrans et les violences dira ce qui reste de chaque lien.
#
# ## 8. Méthode et limites
#
# - **Une enquête auprès de toute une promotion, pas un sondage, mais pas un recensement complet.** Toutes les
#   classes de 3ᵉ de la province Sud (hors établissements hors contrat) sont visées. Les intervalles de
#   confiance mesurent la variation qu'on attendrait d'une promotion à l'autre, pas une erreur
#   d'échantillonnage, et ne couvrent pas la non-réponse.
# - **Une participation non établie.** Pour 2025, le protocole prévoit 2 898 inscrits, la presse annonce
#   2 745 élèves sollicités et 2 323 répondants, et la base compte 2 411 lignes. Rapportées aux deux premiers
#   chiffres, ces lignes donnent 83 % et 88 %. Aucun dénominateur n'a été trouvé pour 2022, et les absents le jour de la passation
#   manquent dans les deux éditions.
# - **Une promotion plus jeune en 2025.** 20 % d'élèves de 15 ans contre 29 % en 2022, alors que le protocole
#   2025 dit cibler les 15-16 ans. La date de collecte 2022 n'a pas été trouvée : on ne peut pas dire si
#   l'écart vient de la population ou du moment de l'enquête.
# - **Des réponses déclaratives.** Les consommations, les violences et la délinquance sont celles que les
#   élèves acceptent de déclarer ; un changement du climat de passation peut déplacer les réponses.
# - **Un questionnaire qui a changé.** Seuls les indicateurs listés dans la table `comparabilite` sont
#   comparés. Les violences subies et les sorties le soir de 2022 sont regroupées sur les classes de 2025
#   (plus grossières) ; pour les violences commises et la délinquance, seul « au moins une fois » est comparable.
#   Le niveau « libellé modifié » signale cinq indicateurs dont le texte a changé : absences, lieu de vie,
#   cannabis, vapotage et activités du quartier. Le changement le plus sensible porte sur les absences. Ces
#   libellés viennent des questionnaires déposés ; le texte affiché sur les tablettes en 2025 n'a pas été relu.
# - **Heures de lever et de coucher.** En 2025 l'élève saisit une heure exacte, ramenée aux classes de 2022.
#   Une heure pile (6h00, 22h00) est rattachée à la classe qui se termine à cette heure ; 5 % des heures
#   de coucher, saisies entre 5h et midi (« 9h30 » pour 21h30 ?), sont écartées.
# - **Codes non documentés.** Pour les réactions des parents (VF14), les codes 1 à 7 des données 2025 ne
#   correspondent pas aux 5 options du questionnaire ; leur répartition reproduit celle des 7 options de
#   2022, dont les libellés sont repris (marqués « déduit de 2022 »). Le code 8 de VSC15 (activités au
#   collège) n'est pas documenté.
# - **Un contexte particulier.** L'édition prévue en 2024 a été reportée à 2025 en raison des événements
#   survenus en Nouvelle-Calédonie ; la promotion 2025 a vécu cette période.
# - **Zones de collège.** Le fichier 2025 ne donne que cinq zones ; elles décrivent le lieu du collège.
#
# ## 9. Pistes pour le rapport
#
# 1. **Le mal-être des filles.** C'est le signal le plus fort de 2025 : estime de soi plus basse, 40 % disent
#    avoir parfois envie de se faire du mal, plus de violences subies. On peut le croiser avec les écrans,
#    l'entourage et la zone. L'échelle a changé depuis 2022 : la comparaison avec 2022 ne peut être que qualitative.
# 2. **La baisse des consommations** (libellés du cannabis et du vapotage modifiés). Il faut la confirmer à âge, genre et zone égaux, par une
#    régression logistique, puis la confronter au protocole des deux éditions. Le vapotage reste à 50 % et
#    progresse chez les adultes de l'entourage.
# 3. **Violences et genre.** Les filles sont plus souvent victimes, les garçons plus souvent auteurs. La violence
#    sexuelle déclarée par les garçons augmente, et deux indicateurs rares sont en hausse.
# 4. **Territoires.** Bourail / La Foa / Thio et les consommations ; Paita et les réveils précoces, à relier aux
#    nouvelles questions 2025 sur le transport.
# 5. **Écrans, sommeil et estime de soi** : un temps d'écran élevé, associé à une estime de soi plus basse.
