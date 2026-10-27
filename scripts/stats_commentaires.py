"""Chiffres d'appui pour rédiger les commentaires du notebook (lecture seule de bdmc.duckdb)."""
import sys

import duckdb

con = duckdb.connect(sys.argv[1], read_only=True)
out = []


def show(title, sql):
    out.append(f"\n== {title}")
    out.append(con.sql(sql).df().to_string(index=False))


show("Profil : âge, lieu de vie, garde alternée (%)", """
    SELECT edition,
      round(100 * avg((age = '15 ans')::INT), 1) AS a15, round(100 * avg((age = '13 ans ou moins')::INT), 1) AS a13,
      round(100 * avg((age IN ('16 ans', '17 ans ou plus'))::INT), 1) AS a16p,
      round(100 * avg((lieu_vie = 'En tribu')::INT), 1) AS tribu,
      round(100 * avg((vit_avec = 'Garde alternée')::INT), 1) AS garde_alt,
      round(100 * avg((aisance_financiere = 'Plutôt vrai')::INT), 1) AS aisance
    FROM harmonise GROUP BY 1 ORDER BY 1""")
show("Consommations par âge (alcool 30 j, %)", """
    SELECT age, edition, round(100 * avg(alcool_30j::INT), 1) AS alcool, round(100 * avg(tabac_30j::INT), 1) AS tabac,
           round(100 * avg(vapotage_vie::INT), 1) AS vape, count(*) n
    FROM harmonise GROUP BY ALL ORDER BY 1, 2""")
show("Consommations par genre (%)", """
    SELECT genre, edition, round(100 * avg(tabac_30j::INT), 1) tabac, round(100 * avg(alcool_30j::INT), 1) alcool,
           round(100 * avg(cannabis_30j::INT), 1) cannabis, round(100 * avg(vapotage_vie::INT), 1) vape
    FROM harmonise WHERE genre <> 'Autre' GROUP BY ALL ORDER BY 1, 2""")
show("Entourage familial → consommation (%)", """
    SELECT edition,
      round(100 * avg(tabac_30j::INT) FILTER (WHERE famille_tabac), 1) tb_oui, round(100 * avg(tabac_30j::INT) FILTER (WHERE NOT famille_tabac), 1) tb_non,
      round(100 * avg(alcool_30j::INT) FILTER (WHERE famille_alcool), 1) ao_oui, round(100 * avg(alcool_30j::INT) FILTER (WHERE NOT famille_alcool), 1) ao_non,
      round(100 * avg(cannabis_30j::INT) FILTER (WHERE famille_cannabis), 1) cn_oui, round(100 * avg(cannabis_30j::INT) FILTER (WHERE NOT famille_cannabis), 1) cn_non,
      round(100 * avg(vapotage_vie::INT) FILTER (WHERE famille_vapotage), 1) ce_oui, round(100 * avg(vapotage_vie::INT) FILTER (WHERE NOT famille_vapotage), 1) ce_non
    FROM harmonise GROUP BY 1 ORDER BY 1""")
show("Violences subies : 3 fois ou plus (%)", """
    SELECT edition, round(100 * avg((victime_verbale = '3 fois ou plus')::INT), 1) verbale3,
      round(100 * avg((victime_physique = '3 fois ou plus')::INT), 1) physique3,
      round(100 * avg((victime_sexuelle <> 'Jamais')::INT), 1) sexuelle,
      round(100 * avg((victime_sexuelle = '3 fois ou plus')::INT), 1) sexuelle3,
      round(100 * avg((temoin_violence = '3 fois ou plus')::INT), 1) temoin3
    FROM harmonise WHERE victime_verbale IS NOT NULL GROUP BY 1 ORDER BY 1""")
show("Violences 2025 par genre (%)", """
    SELECT genre, round(100 * avg((victime_verbale <> 'Jamais')::INT), 1) verbale, round(100 * avg((victime_verbale_en_ligne <> 'Jamais')::INT), 1) en_ligne,
      round(100 * avg((victime_physique <> 'Jamais')::INT), 1) physique, round(100 * avg((victime_sexuelle <> 'Jamais')::INT), 1) sexuelle,
      round(100 * avg(peur_violence_en_ligne::INT), 1) peur, round(100 * avg(auteur_fait_du_mal::INT), 1) auteur,
      round(100 * avg(vol::INT), 1) vol, round(100 * avg(vandalisme::INT), 1) vandal, round(100 * avg(effraction::INT), 1) effr,
      round(100 * avg(groupe_violence_physique::INT), 1) grp_viol
    FROM harmonise WHERE edition = 2025 AND genre <> 'Autre' GROUP BY 1""")
show("Victime sexuelle par genre et édition (%)", """
    SELECT genre, edition, round(100 * avg((victime_sexuelle <> 'Jamais')::INT), 1) p, count(*) n
    FROM harmonise WHERE genre <> 'Autre' AND victime_sexuelle IS NOT NULL GROUP BY ALL ORDER BY ALL""")
show("Zones 2025 (%)", """
    SELECT zone_college, count(*) n, round(100 * avg(alcool_30j::INT), 1) alcool, round(100 * avg(cannabis_30j::INT), 1) cannabis,
      round(100 * avg(vapotage_vie::INT), 1) vape, round(100 * avg((victime_physique <> 'Jamais')::INT), 1) vict_phys,
      round(100 * avg((heure_reveil IN ('Avant 4h', 'Entre 4h et 5h'))::INT), 1) reveil5, round(100 * avg(pratique_loisirs::INT), 1) loisirs,
      round(100 * avg((absences_30j <> '0 demi-journée')::INT), 1) absences
    FROM harmonise WHERE edition = 2025 GROUP BY 1 ORDER BY 2 DESC""")
show("Zones : écart alcool / absences / réveil 2022 → 2025 (points)", """
    SELECT zone_college,
      round(100 * (avg(alcool_30j::INT) FILTER (WHERE edition = 2025) - avg(alcool_30j::INT) FILTER (WHERE edition = 2022)), 1) d_alcool,
      round(100 * (avg((absences_30j <> '0 demi-journée')::INT) FILTER (WHERE edition = 2025) - avg((absences_30j <> '0 demi-journée')::INT) FILTER (WHERE edition = 2022)), 1) d_abs,
      round(100 * (avg((heure_reveil IN ('Avant 4h', 'Entre 4h et 5h'))::INT) FILTER (WHERE edition = 2025) - avg((heure_reveil IN ('Avant 4h', 'Entre 4h et 5h'))::INT) FILTER (WHERE edition = 2022)), 1) d_reveil
    FROM harmonise GROUP BY 1""")
show("SM2 2025 : d'accord par genre (%)", " UNION ALL ".join(
    f"SELECT '{c}' item, round(100 * avg(({c} LIKE '%en accord')::INT) FILTER (WHERE CS1 = 'Une fille'), 1) filles, "
    f"round(100 * avg(({c} LIKE '%en accord')::INT) FILTER (WHERE CS1 = 'Un garçon'), 1) garcons FROM reponse_2025"
    for c in ["SM2a", "SM2b", "SM2c", "SM2d", "SM2e", "SM2f", "SM2g", "SM2h"]))
show("SM3 2025 : à qui en parles-tu (%)", """
    SELECT libelle, round(100 * count(DISTINCT id_eleve) / (SELECT count(*) FROM reponse_2025 WHERE SM3 IS NOT NULL), 1) p
    FROM choix_multiple_2025 WHERE question = 'SM3' GROUP BY 1 ORDER BY 2 DESC""")
show("Écrans 2025 (%)", """
    SELECT round(100 * avg((SD1 = '6h ou plus')::INT), 1) sem_6h, round(100 * avg((SD1 IN ('4h', '5h', '6h ou plus'))::INT), 1) sem_4h_plus,
      round(100 * avg((SD2 = 'Plus de 10h')::INT), 1) we_10h, round(100 * avg((SD2 IN ('6h à 8h', '8h à 10h', 'Plus de 10h'))::INT), 1) we_6h_plus
    FROM reponse_2025 WHERE SD1 IS NOT NULL""")
show("Réseaux sociaux 2025 (% des répondants SD3)", """
    SELECT libelle, round(100 * count(DISTINCT id_eleve) / (SELECT count(*) FROM reponse_2025 WHERE SD3 IS NOT NULL), 1) p
    FROM choix_multiple_2025 WHERE question = 'SD3a' GROUP BY 1 ORDER BY 2 DESC""")
show("Écran par genre 2025 (%)", """
    SELECT CS1, round(100 * avg((SD1 = '6h ou plus')::INT), 1) sem_6h, round(100 * avg((SD2 = 'Plus de 10h')::INT), 1) we_10h
    FROM reponse_2025 WHERE CS1 <> 'Autre' GROUP BY 1""")
show("Petit déjeuner 2025 (%)", "SELECT RS2, count(*) n FROM reponse_2025 GROUP BY 1")
print("\n".join(out))
