"""Exporte en CSV les tables du rapport PDF (R + ggplot2), calculées sur bdmc.duckdb.

Les requêtes reprennent celles de notebook/bdmc_article.py : le rapport et l'article Kaggle partagent les mêmes chiffres.
R ne fait que dessiner ; aucun calcul de pourcentage n'est refait côté R.

Usage : python -I scripts/export_rapport.py data/build/bdmc.duckdb data/build/rapport
"""
import os
import sys

import duckdb

db_path, sortie = sys.argv[1], sys.argv[2]
os.makedirs(sortie, exist_ok=True)
db = duckdb.connect(db_path, read_only=True)


def ecrire(nom, sql):
    chemin = os.path.join(sortie, nom)
    db.sql(sql).write_csv(chemin)
    n = db.sql(f"SELECT count(*) FROM read_csv('{chemin}')").fetchall()[0][0]
    print(f"{nom} : {n} lignes")


ACCORD = "('Plutôt en accord', 'Tout à fait en accord')"
VICT = ["victime_verbale", "victime_verbale_en_ligne", "victime_physique", "victime_sexuelle"]

# Version de la base, citée dans le rapport.
ecrire("build_info.csv", "SELECT cle, valeur FROM build_info")

# A1 : quatre consommations, province Sud (comptes bruts, non-réponses exclues).
ecrire("substances_bdmc.csv", """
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

# B1 : temps d'écran 2025 par genre (2025 seulement, non comparable à 2022).
ecrire("ecrans_2025.csv", """
SELECT h.genre, q.question, q.modalite, count(*) AS n
FROM (SELECT '2025-' || IDENTIFIANT AS id_eleve, 'SD1' AS question, SD1 AS modalite FROM reponse_2025
      UNION ALL SELECT '2025-' || IDENTIFIANT, 'SD2', SD2 FROM reponse_2025) q
JOIN harmonise h USING (id_eleve)
WHERE q.modalite IS NOT NULL AND h.genre IN ('Fille', 'Garçon')
GROUP BY 1, 2, 3 ORDER BY 1, 2, 3
""")

# C1 : estime de soi (Rosenberg) et « envie de me faire du mal » selon le nombre de types de violences subies.
# Comme en pandas (`b[v] != "Jamais"` vaut True pour une valeur manquante), une violence non renseignée compte comme
# subie : coalesce(..., true) reproduit ce comportement au lieu de laisser NULL se propager (least(NULL, 3) vaut 3).
# En v0.4.0, aucune ligne n'est concernée : les quatre colonnes sont manquantes ensemble, et écartées par le WHERE.
nb = " + ".join(f"coalesce(h.{v} <> 'Jamais', true)::INT" for v in VICT)
ecrire("bienetre_violences_2025.csv", f"""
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
