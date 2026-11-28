import json, sys
P = json.load(open("plan.json", encoding="utf-8"))
noms = {"in": "zoom avant lent", "out": "zoom arrière lent", "down": "défilement vers le bas"}
titres = {"S0": "Accroche", "S1": "Le projet", "S2": "L'équipe et le dépôt", "S3": "Les livrables", "S4": "Comparer : six cercles",
          "S5": "Interopérabilité", "S6": "Ce que j'ai appris", "S7": "Recommandations et conclusion"}
def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"
L = ["# Plan de montage de la vidéo BDMC", "",
     f"Durée : {mmss(P['fin'])}. Format 1920 × 1080, 25 i/s. Ouverture au noir (1 s) sur {P['intro']:.0f} s de musique seule, fondus enchaînés de 0,35 s entre les plans, fermeture au noir (3 s).", "",
     "Voix : enregistrements S0 à S7 nettoyés (filtre passe-haut, réduction de bruit, compression légère, normalisation à -16 LUFS), pauses de plus de 0,8 s raccourcies, 1,2 s entre deux séquences, débit d'origine conservé. Coupes : S6 « le rapport de l'ONU cite… » (faux départ), S7 « Moi, » avant « mais ».", "",
     "Musique : nappe douce générée (accords lents et notes de piano), atténuée d'environ 22 dB sous la voix.", "",
     "Sous-titres : `bdmc_video.srt` (texte du script calé sur la voix), aussi intégrés au MP4 comme piste activable.", "",
     "| début | durée | séquence | image | mouvement | sur les mots |", "|---|---|---|---|---|---|"]
for c in P["cues"]:
    L.append(f"| {mmss(c['t'])} | {c['d']:.1f} s | {c['seq']} · {titres[c['seq']]} | {c['img']} | {noms.get(c['mv'], c['mv'])} | {c['anc'] or '(début de séquence)'} |")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(L) + "\n")
