# Calcule le plan de montage : à quel instant de la voix chaque image apparaît.
import sys, json, unicodedata, re
sys.stdout.reconfigure(encoding="utf-8")
def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())
C = json.load(open("voix_carte.json", encoding="utf-8")); mots = C["mots"]
PLAN = [  # (séquence, ancre dans la transcription ou None = début de séquence, image, mouvement)
 ("S0", None, "diapo-1", "in"), ("S0", "trois semaines plus tard", "carrousel-1", "out"), ("S0", "cette video raconte", "capture-3", "down"),
 ("S1", None, "diapo-2", "in"),
 ("S2", None, "diapo-3", "in"), ("S2", "et il delegue", "capture-3", "down"), ("S2", "tout ce cadre", "capture-1", "in"),
 ("S2", "et une regle de", "diapo-4", "out"), ("S2", "concretement", "capture-2", "down"), ("S2", "en trois semaines", "diapo-5", "in"),
 ("S3", None, "diapo-6", "in"), ("S3", "ensuite un notebook", "capture-4", "out"), ("S3", "sur suggestion", "diapo-6", "out2"),
 ("S3", "et un caroussel", "carrousel-1", "in"), ("S3", "que disent ces", "diapo-7", "in"), ("S3", "pour savoir si", "carrousel-2", "in"),
 ("S4", None, "diapo-8", "in"), ("S4", "ensuite jai cherche", "diapo-9", "out"), ("S4", "deuxieme cercle", "diapo-10", "in"),
 ("S4", "troisieme cercle", "diapo-11", "out"), ("S4", "quatrieme et cinquieme", "diapo-12", "in"), ("S4", "pres de quatre fois", "carrousel-3", "in"),
 ("S4", "le monde", "fig-onu", "in"), ("S4", "la nouvellecaledonie avait pourtant", "diapo-13", "in"),
 ("S4", "bilan", "fig-synthese", "in"), ("S4", "le plus proche", "diapo-14", "in"),
 ("S5", None, "diapo-15", "in"), ("S5", "pour montrer", "diapo-16", "in"), ("S5", "le niveau organisationnel", "diapo-15", "out"),
 ("S6", None, "diapo-17", "in"), ("S6", "le 2 novembre", "fig-chronologie", "in"), ("S6", "dautres erreurs", "capture-3", "down"),
 ("S6", "jai aussi appris", "diapo-17", "out"),
 ("S7", None, "carrousel-4", "in"), ("S7", "que faire de plus", "diapo-18", "in"), ("S7", "car lopen data", "diapo-19", "in"),
 ("S7", "des donnees comparables", "carrousel-1", "in"),
]
INTRO, FIN = 2.0, 5.0   # musique seule avant la voix, image finale tenue après
debuts = {}
for s, a, b, t0 in C["carte"]: debuts.setdefault(s, t0)
cues, pos = [], {}
for s, anc, img, mv in PLAN:
    ws = [m for m in mots if m["seq"] == s]
    if anc is None: t = debuts[s] - (0.6 if s != "S0" else 0)
    else:
        cible = anc.split(); toks = [norm(m["w"]) for m in ws]; t = None
        for i in range(pos.get(s, 0), len(ws)):
            j, k = i, 0
            joint = "".join(toks[i:i + 12])
            if joint.startswith("".join(cible)):
                t = ws[i]["s"] - 0.25; pos[s] = i + 1; break
        if t is None: sys.exit(f"ancre introuvable : {s} {anc}")
    cues.append({"t": round(t + INTRO, 2), "img": img, "mv": mv, "seq": s, "anc": anc})
fin = mots[-1]["e"] + INTRO + FIN
cues[0]["t"] = 0.0
for i, c in enumerate(cues):
    c["d"] = round((cues[i + 1]["t"] if i + 1 < len(cues) else fin) - c["t"], 2)
    print(f"{c['t']:7.1f}  {c['d']:5.1f}s  {c['seq']}  {c['img']:<16} {c['anc'] or ''}")
json.dump({"cues": cues, "fin": fin, "intro": INTRO}, open("plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("durée totale", round(fin, 1))
