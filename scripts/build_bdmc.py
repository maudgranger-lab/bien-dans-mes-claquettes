"""Construit bdmc.duckdb à partir des deux fichiers Excel « Bien dans mes Claquettes » (data.gouv.nc).

Usage : python -I build_bdmc.py <dossier_xlsx> <sortie.duckdb>

Tables produites :
  reponse_2022        données brutes 2022, noms de colonnes d'origine, tout en texte
  reponse_2025        données brutes 2025, colonnes renommées par leur code question (CS1, VSC4a…)
  question_2025       code → libellé complet de la question 2025
  choix_multiple_2025 réponses à choix multiples 2025 éclatées (une ligne par élève × option cochée)
  harmonise           une ligne par élève et par édition, indicateurs mis sur une même échelle
  comparabilite       pour chaque indicateur de `harmonise` : thème, niveau de comparabilité, note
  correspondance_odd  rattachement des indicateurs aux cibles ODD de l'ONU, avec le niveau de lien et ses limites
  build_info          sources, date de construction
"""
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import duckdb

src_dir, out_path = Path(sys.argv[1]), Path(sys.argv[2])
out_path.unlink(missing_ok=True)
con = duckdb.connect()  # construit en mémoire, écrit à la fin dans un format lisible par DuckDB ≥ 1.0
con.execute("INSTALL excel; LOAD excel;")


def xlsx(name):
    return (src_dir / name).as_posix()


# --- Brut 2022 : noms d'origine conservés -------------------------------------------------------
con.execute(f"CREATE TABLE reponse_2022 AS FROM read_xlsx('{xlsx('bdmc22.xlsx')}', all_varchar=true)")

# --- Brut 2025 : une colonne par code question ---------------------------------------------------
raw25 = con.execute(f"DESCRIBE SELECT * FROM read_xlsx('{xlsx('bdmc25.xlsx')}', all_varchar=true)").fetchall()
SPECIAL = {
    "L'élève a-t-il terminé le questionnaire ?": "QUESTIONNAIRE_TERMINE",
    "Si non, à quelle question s'est-il arrêté ?": "ARRET_QUESTION",
    "Commune du collège": "COMMUNE_COLLEGE",
    "Type de collège (public/privé)": "TYPE_COLLEGE",
    "Identifiant": "IDENTIFIANT",
}
FIX = {"VS15b": "VSC15b"}  # coquille du fichier : la précision « Autre » de VSC15
codes, seen = [], set()
for col, *_ in raw25:
    if col in SPECIAL:
        code = SPECIAL[col]
    else:
        m = re.match(r"^\s*([A-Za-z]+)(\d+)([a-z]?)", col)
        code = m.group(1).upper() + m.group(2) + m.group(3).lower()
        code = FIX.get(code, code)
        if code == "VF4b" and code in seen:  # deux colonnes VF4b : la seconde est l'argent de poche (VF4c)
            code = "VF4c"
    assert code not in seen, code
    seen.add(code)
    codes.append((code, col))

select25 = ", ".join(f'"{c.replace(chr(34), chr(34) * 2)}" AS {code}' for code, c in codes)
con.execute(f"CREATE TABLE reponse_2025 AS SELECT {select25} FROM read_xlsx('{xlsx('bdmc25.xlsx')}', all_varchar=true)")
con.execute("CREATE TABLE question_2025 (code VARCHAR, libelle VARCHAR, ordre INTEGER)")
con.executemany("INSERT INTO question_2025 VALUES (?, ?, ?)", [(c, l, i) for i, (c, l) in enumerate(codes, 1)])

# --- Choix multiples 2025 : codes du questionnaire officiel --------------------------------------
# VF14a-e : le questionnaire liste 5 options mais les données vont jusqu'au code 7. La répartition des
# codes reproduit celle des 7 options de 2022 (1-4 fréquents, 5-6 rares, 7 ≈ 15 %) : libellés de 2022.
VF14 = ["On en discuterait, ils m'expliqueraient les risques", "Je serais puni(e)", "Je serais grondé(e)",
        "Je serais astiqué(e) / frappé(e)", "Ils ne feraient rien", "Ils trouveraient ça normal",
        "Je ne sais pas ce qu'ils feraient"]
DEDUIT_DE_2022 = {"VF14a", "VF14b", "VF14c", "VF14d", "VF14e"}
OPTIONS = {
    "VSC3": ["Au collège", "À l'internat", "Dans ma famille", "À la maison de quartier", "Autre"],
    "VSC6": ["À pied", "En bus", "En vélo", "En voiture", "Autre"],
    "VSC10": ["Prix du bus trop élevé", "Ligne de bus supprimée", "Autre raison"],
    "VSC15": ["Environnement", "Secourisme", "Égalité", "Ludique (échecs, jeux de société…)",
              "Art et culture", "Sport le midi (hors EPS)", "Autre"],
    "VS3": ["Aucune / je ne sais pas", "Sport", "Loisirs (jeux, pêche…)",
            "Activités artistiques ou culturelles, spectacles", "Activités religieuses", "Autre"],
    "A1": ["Je fais déjà assez d'activités", "Pas d'activités qui me plaisent à proximité",
           "Manque d'infrastructures à proximité", "Pas assez de temps libre", "État de santé",
           "Pas d'amis ou de famille pour pratiquer", "Je ne m'en sens pas capable", "J'aide mes parents",
           "Travail de la maison, du jardin ou du champ", "Ça coûte trop cher", "Je n'aime pas ça",
           "Manque de motivation", "Pas de moyen de transport", "Je ne me sens pas en sécurité",
           "Mes parents pensent que je ne serais pas en sécurité", "Autre"],
    "AP3": ["Sport collectif", "Sport de raquette", "Sport individuel", "Sport de pleine nature",
            "Sport aquatique", "Arts martiaux / sport de combat", "Danse, hip-hop, parcours urbains",
            "Cirque", "Musculation, work-out", "Aucune", "Autre"],
    "AA2": ["Activités artistiques", "Activités culturelles traditionnelles", "Activités de loisirs",
            "Protection de l'environnement", "Jeux de plateau, club d'astronomie…", "Scoutisme",
            "Activités de mon église, ma paroisse", "Aucune", "Autre"],
    "A3c": ["Activités sportives", "Activités artistiques ou culturelles", "Activités de loisirs"],
    "SM3": ["Personne, je me débrouille seul(e)", "Un membre de ma famille", "Un/des ami(e)s", "Autre"],
    "VF12": ["Jardin / champs", "Ménage", "Préparation des repas", "Courses", "Surveillance d'enfants", "Autre"],
    "SD3": ["Réseaux sociaux", "Streaming", "Musique", "Jeux vidéo en ligne", "Autre"],
    "SD3a": ["TikTok", "Instagram", "Snapchat", "Facebook", "YouTube", "Autre"],
    "SD5": ["Temps d'écran limité", "Certains sites interdits", "On m'explique les risques",
            "On regarde l'écran avec moi", "On regarde mon historique", "Autre"],
    **{q: VF14 for q in DEDUIT_DE_2022},
}
con.execute("CREATE TABLE option_2025 (question VARCHAR, code INTEGER, libelle VARCHAR, source VARCHAR)")
con.executemany("INSERT INTO option_2025 VALUES (?, ?, ?, ?)", [
    (q, i, lab, "déduit de 2022" if q in DEDUIT_DE_2022 else "questionnaire 2025")
    for q, labels in OPTIONS.items() for i, lab in enumerate(labels, 1)])
union = " UNION ALL ".join(
    f"SELECT IDENTIFIANT, '{q}' AS question, unnest(string_split(trim({q}), ' ')) AS code_txt FROM reponse_2025 "
    f"WHERE {q} IS NOT NULL AND trim({q}) <> ''" for q in OPTIONS)
con.execute(f"""
    CREATE TABLE choix_multiple_2025 AS
    SELECT DISTINCT c.IDENTIFIANT AS id_eleve, c.question, c.code_txt::INTEGER AS code,
           coalesce(o.libelle, 'Code ' || c.code_txt || ' (non documenté)') AS libelle,
           coalesce(o.source, 'non documenté') AS source
    FROM ({union}) c
    LEFT JOIN option_2025 o ON o.question = c.question AND o.code = c.code_txt::INTEGER
    WHERE c.code_txt <> ''""")

# --- Table harmonisée ---------------------------------------------------------------------------
con.execute(r"""
CREATE TEMP MACRO b22(x) AS CASE WHEN x IS NULL THEN NULL ELSE x::DOUBLE = 1 END;
CREATE TEMP MACRO oui(x) AS CASE x WHEN 'Oui' THEN true WHEN 'Non' THEN false END;
CREATE TEMP MACRO zone(commune) AS CASE
    WHEN commune IN ('Mont-Dore', 'Yaté', 'Ile des Pins') THEN 'Mont-Dore / Yaté / Île des Pins'
    WHEN commune IN ('La Foa', 'Bourail', 'Thio') THEN 'Bourail / La Foa / Thio'
    ELSE commune END;
CREATE TEMP MACRO vit_avec(x) AS CASE
    WHEN x LIKE 'Avec mes 2 parents%' THEN 'Avec ses 2 parents'
    WHEN x LIKE 'Avec un seul%' THEN 'Avec un seul parent'
    WHEN x LIKE 'En garde altern%' THEN 'Garde alternée'
    WHEN x LIKE 'Avec un ou plusieurs autres%' THEN 'Autre membre de la famille'
    WHEN x LIKE 'En foyer%' THEN 'Foyer / famille d''accueil' END;
CREATE TEMP MACRO lieu_vie(x) AS CASE
    WHEN x LIKE 'En ville%' THEN 'En ville / au village' WHEN x = 'En Tribu' THEN 'En tribu'
    WHEN x = 'En Squat' THEN 'En squat' WHEN x LIKE 'Sur une propri%' THEN 'Propriété agricole / station' END;
-- 2022 : nombre exact (Jamais, 1 fois … Plus de 5 fois) → classes 2025
CREATE TEMP MACRO victime(x) AS CASE
    WHEN x = 'Jamais' THEN 'Jamais' WHEN x IN ('1 fois', '2 fois', '1 à 2 fois') THEN '1 à 2 fois'
    WHEN x IS NOT NULL THEN '3 fois ou plus' END;
CREATE TEMP MACRO au_moins_une_fois(x) AS CASE WHEN x IS NULL THEN NULL ELSE x <> 'Jamais' END;
-- 2022 : Jamais, 1 fois … 6 fois, Tous les soirs → classes 2025
CREATE TEMP MACRO soirees(x) AS CASE
    WHEN x IN ('1 fois', '2 fois', '3 fois') THEN '1 à 3 fois'
    WHEN x IN ('4 fois', '5 fois', '6 fois') THEN '4 à 6 fois' ELSE x END;
CREATE TEMP MACRO a_code(liste, code) AS CASE WHEN liste IS NULL OR trim(liste) = '' THEN NULL
    ELSE list_contains(string_split(trim(liste), ' '), code) END;
-- 2025 : heure saisie (« 06:00:00.000+11:00 ») → minutes depuis minuit, heure locale saisie par l'élève
CREATE TEMP MACRO minutes(t) AS CASE WHEN t ~ '^\d{2}:\d{2}'
    THEN substr(t, 1, 2)::INTEGER * 60 + substr(t, 4, 2)::INTEGER END;
-- Une heure pile (5h00, 6h00, 19h00, 22h00, minuit) est rattachée à la classe qui se termine à cette heure.
-- Coucher entre 5h et midi : saisie incohérente (probablement 12h/24h confondus), écartée.
CREATE TEMP MACRO reveil(m) AS CASE
    WHEN m IS NULL THEN NULL WHEN m <= 240 THEN 'Avant 4h' WHEN m <= 300 THEN 'Entre 4h et 5h'
    WHEN m <= 360 THEN 'Entre 5h et 6h' WHEN m < 720 THEN 'Après 6h' END;
CREATE TEMP MACRO coucher(m) AS CASE
    WHEN m IS NULL THEN NULL WHEN m = 0 THEN 'Entre 22h et minuit' WHEN m < 300 THEN 'Après minuit'
    WHEN m < 720 THEN NULL WHEN m <= 1140 THEN 'Avant 19h' WHEN m <= 1320 THEN 'Entre 19h et 22h'
    ELSE 'Entre 22h et minuit' END;
""")

con.execute(r"""
CREATE TABLE harmonise AS
SELECT
    2022 AS edition,
    '2022-' || CAST(N_participant::DOUBLE AS INTEGER) AS id_eleve,
    CASE cs1_genre WHEN '0.0' THEN 'Fille' WHEN '1.0' THEN 'Garçon' ELSE 'Autre' END AS genre,
    CASE CAST(cs2_age::DOUBLE AS INTEGER) WHEN 13 THEN '13 ans ou moins' WHEN 14 THEN '14 ans'
        WHEN 15 THEN '15 ans' WHEN 16 THEN '16 ans' ELSE '17 ans ou plus' END AS age,
    zone(CS4_Commune) AS zone_college,
    CS4_Commune AS commune_college,
    NULL::VARCHAR AS type_college,
    vit_avec(VF1_Adulte_maison) AS vit_avec,
    CASE VF2_pension WHEN '1.0' THEN 'Demi-pensionnaire' WHEN '2.0' THEN 'Externe' WHEN '3.0' THEN 'Interne' END AS regime,
    lieu_vie(VF3_lieu_de_vie) AS lieu_vie,
    "VF4_ aisancefinanciere" AS aisance_financiere,
    VF4_payent_act AS parents_payent_activites,
    b22(VF7__Langue) AS autre_langue_maison,
    VSC1__Perception_perf_scolaire AS perception_eleve,
    CASE VSC4__Abs_col WHEN '0' THEN '0 demi-journée' ELSE VSC4__Abs_col END AS absences_30j,
    b22(VS2__Participation_act_quartier) AS participe_activites_quartier,
    b22(VS5__Pratique_aa_ap) AS pratique_loisirs,
    A3__Prix_transport AS transport_paye_aiderait,
    b22(TB1_conso_recente) AS tabac_30j,
    b22(AO1__Conso_recente) AS alcool_30j,
    b22(CN1_Conso_recente) AS cannabis_30j,
    b22(CE1_Conso) AS vapotage_vie,
    oui(TB4__Entourage) AS famille_tabac,
    oui(CE6__Entourage) AS famille_vapotage,
    oui(AO4__Entourage) AS famille_alcool,
    oui(CN4_Entourage) AS famille_cannabis,
    b22(VL2__Violence_rs) AS peur_violence_en_ligne,
    victime(Victime_violence_verbale) AS victime_verbale,
    victime(Victime_violence_verbale_rs) AS victime_verbale_en_ligne,
    victime(Victime_violence_physique) AS victime_physique,
    victime(Victime_violence_sexuelle) AS victime_sexuelle,
    victime(Temoin_violences) AS temoin_violence,
    au_moins_une_fois(Responsable_aggression) AS auteur_fait_du_mal,
    au_moins_une_fois(Responsable_viol) AS auteur_rapport_force,
    au_moins_une_fois(Groupe_aggression) AS groupe_harcelement,
    au_moins_une_fois(Groupe_violence) AS groupe_violence_physique,
    au_moins_une_fois(Rs_violence) AS partage_contenu_degradant,
    au_moins_une_fois(Vol) AS vol,
    au_moins_une_fois(Agresse_vol) AS agression_pour_voler,
    au_moins_une_fois(Effraction_vol) AS effraction,
    au_moins_une_fois(Vandalisme) AS vandalisme,
    soirees(Surveil_sem) AS seul_toute_la_soiree_7j,
    soirees(Sortie_sem) AS sorti_apres_19h_7j,
    soirees(Retour_sortie_sem) AS rentre_apres_22h_7j,
    b22(VF12__Augm_temps_parental) AS veut_plus_de_temps_parents,
    b22(SD4__Control_parental) AS controle_parental,
    b22(sd3_rs) AS internet_reseaux_sociaux,
    b22(sd3_stream) AS internet_streaming,
    b22(sd3_musique) AS internet_musique,
    b22(sd3_gaming) AS internet_jeux_video,
    replace(RS1__Heure_reveil, ' du matin', '') AS heure_reveil,
    RS2__Heure_couche AS heure_coucher
FROM reponse_2022
UNION ALL BY NAME
SELECT
    2025 AS edition,
    '2025-' || IDENTIFIANT AS id_eleve,
    CASE CS1 WHEN 'Une fille' THEN 'Fille' WHEN 'Un garçon' THEN 'Garçon' ELSE 'Autre' END AS genre,
    CASE WHEN CS2 IN ('12 ans ou moins', '13 ans') THEN '13 ans ou moins' WHEN CS2 = '17 ans ou plus' THEN '17 ans ou plus'
        ELSE CS2 END AS age,
    replace(COMMUNE_COLLEGE, 'Iles des pins', 'Île des Pins') AS zone_college,
    NULL::VARCHAR AS commune_college,
    TYPE_COLLEGE AS type_college,
    vit_avec(VF1) AS vit_avec,
    split_part(VF2, ' (', 1) AS regime,
    lieu_vie(VF3) AS lieu_vie,
    VF4a AS aisance_financiere,
    VF4b AS parents_payent_activites,
    oui(VF6) AS autre_langue_maison,
    VSC2 AS perception_eleve,
    VSC5 AS absences_30j,
    oui(VS2) AS participe_activites_quartier,
    oui(VS5) AS pratique_loisirs,
    A2 AS transport_paye_aiderait,
    oui(TB1) AS tabac_30j,
    oui(AO1) AS alcool_30j,
    oui(CN1) AS cannabis_30j,
    oui(CE1) AS vapotage_vie,
    oui(TB3) AS famille_tabac,
    oui(CE3) AS famille_vapotage,
    oui(AO3) AS famille_alcool,
    oui(CN3) AS famille_cannabis,
    oui(VL2) AS peur_violence_en_ligne,
    VL3a AS victime_verbale,
    VL3b AS victime_verbale_en_ligne,
    VL3c AS victime_physique,
    VL3d AS victime_sexuelle,
    VL3e AS temoin_violence,
    au_moins_une_fois(VL4a) AS auteur_fait_du_mal,
    au_moins_une_fois(VL4b) AS auteur_rapport_force,
    au_moins_une_fois(VL4c) AS groupe_harcelement,
    au_moins_une_fois(VL4d) AS groupe_violence_physique,
    au_moins_une_fois(VL4e) AS partage_contenu_degradant,
    au_moins_une_fois(DL1a) AS vol,
    au_moins_une_fois(DL1b) AS agression_pour_voler,
    au_moins_une_fois(DL1c) AS effraction,
    au_moins_une_fois(DL1d) AS vandalisme,
    VF13a AS seul_toute_la_soiree_7j,
    VF13b AS sorti_apres_19h_7j,
    VF13c AS rentre_apres_22h_7j,
    oui(VF11) AS veut_plus_de_temps_parents,
    oui(SD4) AS controle_parental,
    a_code(SD3, '1') AS internet_reseaux_sociaux,
    a_code(SD3, '2') AS internet_streaming,
    a_code(SD3, '3') AS internet_musique,
    a_code(SD3, '4') AS internet_jeux_video,
    reveil(minutes(RS1)) AS heure_reveil,
    coucher(minutes(RS3)) AS heure_coucher
FROM reponse_2025
""")

# --- Comparabilité ----------------------------------------------------------------------------
COMPARABILITE = [
    # (indicateur, thème, libellé court, niveau, note)
    ("genre", "Profil", "Genre", "identique", "Code « Autre » : 2 dans les données 2022 (3 dans le questionnaire)."),
    ("age", "Profil", "Âge", "recodé", "« 12 ans ou moins » (2025) fusionné avec 13 ans ; 2022 : code 178 = plus de 17 ans."),
    ("zone_college", "Profil", "Zone du collège", "recodé", "2022 : 9 communes regroupées dans les 5 zones publiées en 2025."),
    ("type_college", "Profil", "Collège public / privé", "2025 seulement", "Absent du fichier 2022."),
    ("vit_avec", "Famille", "Adultes avec qui l'élève vit", "identique", ""),
    ("regime", "Collège", "Régime scolaire", "identique", ""),
    ("lieu_vie", "Profil", "Lieu de vie", "libellé modifié", "2022 : « En semaine, quand il y a cours, où vis-tu la plupart du temps ? » ; 2025 : « Où vis-tu la plupart du temps ? ». Un élève interne peut répondre différemment."),
    ("aisance_financiere", "Famille", "Parents à l'aise financièrement", "identique", ""),
    ("parents_payent_activites", "Famille", "Parents paient les activités", "identique", ""),
    ("autre_langue_maison", "Profil", "Autre langue que le français à la maison", "identique", ""),
    ("perception_eleve", "Collège", "Se considère comme un élève…", "identique", ""),
    ("absences_30j", "Collège", "Absences sans permission (30 j)", "libellé modifié", "Rupture de série probable. 2022 : « combien de demi-journées… sans permission » ; 2025 : « combien de jours… sans permission (sans que tes parents ou tuteur ne soient au courant) ». Modalités en demi-journées dans les deux éditions."),
    ("participe_activites_quartier", "Loisirs", "Participe aux activités du quartier", "libellé modifié", "2022 : « activités organisées dans ton quartier/tribu/village » ; 2025 : « activités de ton quartier/tribu/village »."),
    ("pratique_loisirs", "Loisirs", "Activités sportives ou culturelles sur le temps libre", "identique", "Même question ; en 2025, un « non » supprime les questions d'activités qui suivent."),
    ("transport_paye_aiderait", "Loisirs", "Un transport payé faciliterait les activités", "identique", ""),
    ("tabac_30j", "Consommations", "Tabac au cours des 30 derniers jours", "identique", ""),
    ("alcool_30j", "Consommations", "Alcool au cours des 30 derniers jours", "identique", ""),
    ("cannabis_30j", "Consommations", "Cannabis au cours des 30 derniers jours", "libellé modifié", "Même question, synonymes différents. 2022 : pétard, joint, shit, herbe, marijuana ; 2025 : canon, pétard, joint, mille, herbe."),
    ("vapotage_vie", "Consommations", "A déjà vapoté", "libellé modifié", "2022 : « As-tu déjà fumé une cigarette électronique ? » ; 2025 : « As-tu déjà vapoté (fumé) une cigarette électronique ? ». Définition « VAPOTER = FUMER » dans les deux éditions."),
    ("famille_tabac", "Consommations", "Fumeurs dans la famille proche", "identique", ""),
    ("famille_vapotage", "Consommations", "Vapoteurs dans la famille proche", "identique", ""),
    ("famille_alcool", "Consommations", "Buveurs d'alcool dans la famille proche", "identique", ""),
    ("famille_cannabis", "Consommations", "Consommateurs de cannabis dans la famille proche", "identique", ""),
    ("peur_violence_en_ligne", "Violences", "Peur d'être victime de violence en ligne", "identique", ""),
    ("victime_verbale", "Violences", "Victime de violence verbale (12 mois)", "recodé", "2022 : nombre exact de fois, regroupé en 1-2 / 3 ou plus."),
    ("victime_verbale_en_ligne", "Violences", "Victime de violence verbale en ligne (12 mois)", "recodé", "Idem."),
    ("victime_physique", "Violences", "Victime de violence physique (12 mois)", "recodé", "Idem."),
    ("victime_sexuelle", "Violences", "Victime de violence sexuelle (12 mois)", "recodé", "Idem."),
    ("temoin_violence", "Violences", "Témoin de violences (12 mois)", "recodé", "Idem."),
    ("auteur_fait_du_mal", "Violences", "A fait du mal à quelqu'un (12 mois)", "recodé", "Au moins une fois ; classes 2022 non emboîtables au-delà."),
    ("auteur_rapport_force", "Violences", "A forcé quelqu'un à un rapport sexuel (12 mois)", "recodé", "Au moins une fois."),
    ("groupe_harcelement", "Violences", "A fait partie d'un groupe qui a harcelé (12 mois)", "recodé", "Au moins une fois."),
    ("groupe_violence_physique", "Violences", "A fait partie d'un groupe violent (12 mois)", "recodé", "Au moins une fois."),
    ("partage_contenu_degradant", "Violences", "A partagé un contenu obscène ou dégradant (12 mois)", "recodé", "Au moins une fois."),
    ("vol", "Délinquance", "A volé quelque chose (12 mois)", "recodé", "2022 : échelle de fréquence (Rarement…) ; seul « au moins une fois » est comparable."),
    ("agression_pour_voler", "Délinquance", "A agressé pour voler (12 mois)", "recodé", "Idem."),
    ("effraction", "Délinquance", "Effraction pour voler (12 mois)", "recodé", "Idem."),
    ("vandalisme", "Délinquance", "Vandalisme (12 mois)", "recodé", "Idem."),
    ("seul_toute_la_soiree_7j", "Famille", "Seul toute la soirée (7 derniers jours d'école)", "recodé", "2022 : nombre exact regroupé ; le questionnaire 2025 indique « 2 à 6 fois », les données « 4 à 6 fois »."),
    ("sorti_apres_19h_7j", "Famille", "Sorti sans ses parents après 19h (7 j)", "recodé", "Idem."),
    ("rentre_apres_22h_7j", "Famille", "Rentré sans ses parents après 22h (7 j)", "recodé", "Idem."),
    ("veut_plus_de_temps_parents", "Famille", "Aimerait passer plus de temps avec ses parents", "identique", ""),
    ("controle_parental", "Écrans", "Activité en ligne contrôlée par les adultes", "identique", ""),
    ("internet_reseaux_sociaux", "Écrans", "Sur internet : réseaux sociaux", "identique", "2025 : détail des réseaux demandé à la suite."),
    ("internet_streaming", "Écrans", "Sur internet : streaming", "identique", ""),
    ("internet_musique", "Écrans", "Sur internet : musique", "identique", ""),
    ("internet_jeux_video", "Écrans", "Sur internet : jeux vidéo en ligne", "identique", ""),
    ("heure_reveil", "Rythmes", "Heure de réveil les jours de cours", "recodé", "2025 : heure exacte ramenée aux classes 2022 ; 6h00 pile est classé « entre 5h et 6h »."),
    ("heure_coucher", "Rythmes", "Heure d'endormissement les jours de cours", "recodé", "2025 : heure exacte ramenée aux classes 2022 ; 22h00 pile classé « entre 19h et 22h » ; heures entre 5h et 12h écartées (incohérentes)."),
]
con.execute("CREATE TABLE comparabilite (indicateur VARCHAR, theme VARCHAR, libelle VARCHAR, niveau VARCHAR, note VARCHAR)")
con.executemany("INSERT INTO comparabilite VALUES (?, ?, ?, ?, ?)", COMPARABILITE)

# --- Correspondance avec les ODD ---------------------------------------------------------------
# Liste mondiale « after 2026 refinement » de l'ONU. BDMC éclaire ces cibles, il ne mesure pas leurs indicateurs.
CORRESPONDANCE_ODD = [
    # (indicateur BDMC, source, cible, indicateur ONU, lien, note)
    ("victime_verbale", "harmonise", "4.a", None, "thématique", "Cadre d'apprentissage sûr et non violent. Pas d'indicateur mondial sur la violence subie ; le lieu n'est pas limité au collège."),
    ("victime_verbale_en_ligne", "harmonise", "4.a", None, "thématique", "Idem ; violence en ligne, dans ou hors du cadre scolaire."),
    ("victime_physique", "harmonise", "4.a", None, "thématique", "Idem."),
    ("groupe_harcelement", "harmonise", "4.a", None, "contexte", "Harcèlement commis, pas subi, sans indicateur mondial correspondant."),
    ("VL1b", "reponse_2025", "4.a", None, "contexte", "Sentiment de sécurité dans le collège, 2025 seulement."),
    ("victime_physique", "harmonise", "16.1", "16.1.3", "contenu proche", "Violence physique sur 12 mois ; élèves de 3e et non population générale."),
    ("victime_verbale", "harmonise", "16.1", "16.1.3", "thématique", "Moquerie et insulte, une partie seulement de la violence psychologique de l'indicateur."),
    ("victime_verbale_en_ligne", "harmonise", "16.1", "16.1.3", "thématique", "Idem, en ligne."),
    ("victime_sexuelle", "harmonise", "16.1", "16.1.3", "contenu proche", "Violence sexuelle sur 12 mois ; élèves de 3e et non population générale."),
    ("VL1d", "reponse_2025", "16.1", "16.1.4", "contexte", "Sécurité ressentie dans le quartier, sans la marche seul la nuit de l'indicateur ; 2025 seulement."),
    ("victime_sexuelle", "harmonise", "5.2", "5.2.2", "contexte", "Lecture par genre ; l'indicateur vise les femmes et filles de 15 ans ou plus et exclut le partenaire intime."),
    ("tabac_30j", "harmonise", "3.a", "3.a.1", "thématique", "Usage sur 30 jours en 3e ; l'indicateur vise les 15 ans ou plus, avec taux comparatifs par âge."),
    ("vapotage_vie", "harmonise", "3.a", None, "contexte", "Cigarette électronique déjà essayée ; hors de l'indicateur 3.a.1."),
    ("alcool_30j", "harmonise", "3.5", "3.5.2", "contexte", "Usage déclaré sur 30 jours ; l'indicateur mesure des litres d'alcool pur par habitant de 15 ans ou plus."),
    ("cannabis_30j", "harmonise", "3.5", None, "contexte", "La cible porte sur la prévention et le traitement ; pas d'indicateur mondial de prévalence."),
    ("SM1", "reponse_2025", "3.4", None, "contexte", "Estime de soi (score de Rosenberg), volet santé mentale et bien-être de la cible ; 2025 seulement."),
    ("SM2g", "reponse_2025", "3.4", None, "contexte", "« J'ai parfois envie de me faire du mal », 2025 seulement ; ne mesure pas le suicide (indicateur 3.4.2)."),
]
con.execute("CREATE TABLE correspondance_odd (indicateur VARCHAR, source VARCHAR, cible VARCHAR, indicateur_onu VARCHAR, lien VARCHAR, note VARCHAR)")
con.executemany("INSERT INTO correspondance_odd VALUES (?, ?, ?, ?, ?, ?)", CORRESPONDANCE_ODD)

# Version du projet (fichier VERSION à la racine du dépôt ; absent si le script est utilisé seul, ex. depuis Kaggle)
version_file = Path(__file__).resolve().parent.parent / "VERSION"
version = version_file.read_text(encoding="utf-8").strip() if version_file.exists() else "inconnue"

con.execute("CREATE TABLE build_info (cle VARCHAR, valeur VARCHAR)")
con.executemany("INSERT INTO build_info VALUES (?, ?)", [
    ("version", version),
    ("source_2022", "https://data.gouv.nc/explore/dataset/bdmc22/ (BDMC22_Base de données.xlsx)"),
    ("source_2025", "https://data.gouv.nc/explore/dataset/bdmc25/ (BDMC_2025_Datagouv_V2.xlsx)"),
    ("producteur", "Agence Sanitaire et Sociale de la Nouvelle-Calédonie, pour la province Sud"),
    ("licence", "Licence Ouverte v2.0"),
    ("construit_le", datetime.now(timezone.utc).isoformat(timespec="seconds")),
    ("duckdb", duckdb.__version__),
])

for (t,) in con.execute("SELECT table_name FROM duckdb_tables() ORDER BY 1").fetchall():
    print(t, con.execute(f"SELECT count(*) FROM {t}").fetchone()[0])

# Format de stockage v1.0.0 : la base s'ouvre aussi avec les DuckDB plus anciens (Kaggle, Colab…)
con.execute(f"ATTACH '{out_path.as_posix()}' AS sortie (STORAGE_VERSION 'v1.0.0')")
con.execute("COPY FROM DATABASE memory TO sortie")
con.close()
