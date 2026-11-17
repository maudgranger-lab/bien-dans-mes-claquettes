"""Marges d'erreur des chiffres BDMC cités dans le rapport d'exercice (rapport/bdmc_exercice.qmd).

Recalcule chaque part avec son intervalle de confiance à 95 % (Wilson, comme l'article), puis les rapports
province Sud / métropole avec un intervalle sur le log du rapport (méthode de Katz), à partir des effectifs
publiés par l'OFDT (EnCLASS 2021, tableau 3 : 1 972 élèves de 3e en métropole). Requêtes reprises de
notebook/bdmc_article_final.py. Les intervalles supposent un tirage simple : sans pondération ni effet
classe, ils sont sans doute un peu trop étroits.

Usage : python -I marges_exercice.py <bdmc.duckdb>
"""
import math
import sys

import duckdb

sys.stdout.reconfigure(encoding="utf-8")
con = duckdb.connect(sys.argv[1], read_only=True)
Z = 1.96
ACCORD = "('Plutôt en accord', 'Tout à fait en accord')"
VICT = ["victime_verbale", "victime_verbale_en_ligne", "victime_physique", "victime_sexuelle"]


def wilson(k, n):
    p, d = k / n, 1 + Z**2 / n
    c = (p + Z**2 / (2 * n)) / d
    m = Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2)) / d
    return c - m, c + m


def ligne(nom, k, n):
    bas, haut = wilson(k, n)
    print(f"{nom:<52} {100 * k / n:5.1f} %  [{100 * bas:4.1f} ; {100 * haut:4.1f}]  "
          f"marge ±{100 * (haut - bas) / 2:3.1f} pt  (k = {k}, n = {n})")
    return k / n


print("Part d'élèves, IC 95 % de Wilson")
ps = {}
for ind in ("tabac_30j", "alcool_30j", "cannabis_30j", "vapotage_vie"):
    k, n = con.execute(f"SELECT sum({ind}::INT), count({ind}) FROM harmonise WHERE edition = 2022").fetchone()
    ps[ind] = (ligne(f"BDMC 2022, {ind}", k, n), n)

k, n = con.execute("SELECT sum((SD1 = '6h ou plus')::INT), count(SD1) FROM reponse_2025").fetchone()
ligne("BDMC 2025, 6 h d'écran ou plus un jour de cours", k, n)
k, n = con.execute(f"SELECT sum((SM2g IN {ACCORD})::INT), count(SM2g) FROM reponse_2025").fetchone()
ligne("BDMC 2025, « J'ai parfois envie de me faire du mal »", k, n)

nb = " + ".join(f"coalesce(h.{v} <> 'Jamais', true)::INT" for v in VICT)
for g, palier, nom in (("Fille", 0, "aucune violence"), ("Fille", 3, "3 ou 4 types de violences")):
    k, n = con.execute(f"""
        SELECT sum((s.SM2g IN {ACCORD})::INT), count(*)
        FROM (SELECT '2025-' || IDENTIFIANT AS id_eleve, * FROM reponse_2025) s JOIN harmonise h USING (id_eleve)
        WHERE s.SM2g IS NOT NULL AND h.victime_verbale IS NOT NULL AND h.genre = '{g}' AND least({nb}, 3) = {palier}
    """).fetchone()
    ligne(f"BDMC 2025, filles, {nom}", k, n)

print("\nRapport province Sud 2022 / métropole 2021, IC 95 % sur le log du rapport (Katz)")
METRO = {"tabac_30j": 0.102, "alcool_30j": 0.318, "cannabis_30j": 0.039, "vapotage_vie": 0.342}
N_METRO = 1972
for ind, pm in METRO.items():
    p, n = ps[ind]
    rr = p / pm
    se = math.sqrt((1 - p) / (n * p) + (1 - pm) / (N_METRO * pm))
    print(f"{ind:<15} rapport {rr:4.2f}  [{rr * math.exp(-Z * se):4.2f} ; {rr * math.exp(Z * se):4.2f}]")
