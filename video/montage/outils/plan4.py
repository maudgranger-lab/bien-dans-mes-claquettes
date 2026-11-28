# Plan de montage V4 : chaque plan et chaque apparition sont calés sur un mot de la voix off.
import sys, json, re, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())
import os; V = os.environ["BDMC_DEPOT"] + "/video/diapos/"  # racine du dépôt
C = json.load(open("voix4_carte.json", encoding="utf-8")); MOTS = C["mots"]
INTRO, X = 4.0, 0.4
DEB, FIN = {}, {}
for s, a, b, t0 in C["carte"]:
    DEB.setdefault(s, t0); FIN[s] = t0 + (b - a)
for m in MOTS: FIN[m["seq"]] = max(FIN.get(m["seq"], 0), m["e"]) if False else FIN[m["seq"]]
DERNIER = {}
for m in MOTS: DERNIER[m["seq"]] = m["e"]

def cherche(seq, anc, apres=0.0):
    ws = [m for m in MOTS if m["seq"] == seq and m["s"] >= apres - 0.05]
    toks = [norm(m["w"]) for m in ws]; cible = norm(anc)
    for i in range(len(ws)):
        if "".join(toks[i:i + 14]).startswith(cible): return ws[i]["s"]
    sys.exit(f"ancre introuvable : {seq} « {anc} » après {apres:.1f}")

def T(seq, anc, apres=0.0, avance=0.25):
    """Instant (dans la vidéo) d'une ancre : None = début de séquence, 'fin' = après le dernier mot."""
    if anc is None: return DEB[seq] - 0.5 + INTRO
    if anc == "fin": return DERNIER[seq] + 0.45 + INTRO
    if isinstance(anc, (int, float)): return anc
    return cherche(seq, anc, apres - INTRO) - avance + INTRO

# --- fabriques de plans --------------------------------------------------------------------
IL = lambda n: V + n + ".png"
DI = lambda n, k=None: f"img2/diapo-{n}.png" if k is None else f"img2/diapo-{n}-e{k}.png"
AN = lambda n, k=99: f"anim/{n}-e{min(k, 6)}.png"
CAM_IN = {"z0": 1.0, "z1": 1.035}
CAM_OUT = {"z0": 1.035, "z1": 1.0}
plans = []

def plan(seq, anc, fond, cam=None, calques=(), sprites=(), trans="fade"):
    t = T(seq, anc, plans[-1]["t"] if plans else 0)
    plans.append({"t": round(t, 3), "seq": seq, "anc": anc, "fond": fond, "cam": cam or CAM_IN,
                  "calques": list(calques), "sprites": list(sprites), "trans": trans})
    return t

def etapes(seq, t0, base, pas, rel=False):
    """pas : liste (ancre, k). Renvoie [(instant relatif au plan, chemin)]. Ancre None = début, '+x' = x s après la précédente."""
    out, prev = [], t0
    for anc, k in pas:
        if anc is None: t = t0
        elif isinstance(anc, str) and anc.startswith("+"): t = prev + float(anc[1:])
        else: t = T(seq, anc, prev)
        out.append((round(t - t0, 3), base(k))); prev = t
    return out

def fond_etapes(seq, base, pas, **kw):
    return lambda t0: {"type": "etapes", "etapes": etapes(seq, t0, base, pas), **kw}

def calque(seq, nom, pas, fin=None, pop=None, monte=24):
    """Surimpression construite par étapes ; chaque état reste jusqu'à ce que le suivant soit apparu."""
    def f(t0):
        st = etapes(seq, t0, lambda k: AN(nom, k), pas)
        out = []
        for i, (t, p) in enumerate(st):
            t1 = st[i + 1][0] + 0.4 if i + 1 < len(st) else (None if fin is None else T(seq, fin, t0 + t) - t0 if not isinstance(fin, float) else fin)
            out.append({"path": p, "t0": t, "t1": t1, "fi": 0.35, "fo": 0.05 if i + 1 < len(st) else 0.3,
                        "monte": monte if i == 0 else 0, **({"pop": pop} if pop and i == 0 else {})})
        return out
    return f

def sprite(nom, x, y, h, dx=0, dy=0, t0=0.15, mt=0.8, bob=6):
    return {"path": IL(nom), "x": x, "y": y, "h": h, "dx": dx, "dy": dy, "t0": t0, "mt": mt, "bob": bob, "fi": 0.3}

def P(seq, anc, fond, cam=None, calques=(), sprites=(), trans="fade"):
    """fond / calques peuvent être des fonctions de l'instant de début du plan."""
    t = T(seq, anc, plans[-1]["t"] if plans else 0)
    f = fond(t) if callable(fond) else fond
    cs = []
    for c in calques: cs += c(t) if callable(c) else [c]
    plans.append({"t": round(t, 3), "seq": seq, "anc": anc, "fond": f, "cam": cam or CAM_IN,
                  "calques": cs, "sprites": list(sprites), "trans": trans})

img = lambda p, **kw: {"type": "image", "path": p, **kw}
scene = lambda nom="doux": {"type": "degrade", "nom": nom}

# --- démo : extraits de l'enregistrement d'écran ---------------------------------------------
TERM, CODE = V + "D_terminal.mp4", V + "D_code.mp4"
PLEIN = [0, 0, 1914, 1020]          # toute la largeur du terminal, bandes sombres en haut et en bas
ZC8 = [0, 480, 960, 540]            # zoom x2 sur « Codes non documentés » (ligne du code 8)
ZCODE = [60, 52, 1640, 922]         # VS Code, au format 16:9
def video(seq, segs):
    """segs : (ancre de début, source, a, b, recadrage, jeu) ; jeu = durée de lecture (accélérée) de [a, b],
    puis la dernière image reste à l'écran jusqu'au créneau suivant (None : lecture sur tout le créneau)."""
    def f(t0):
        out, prev = [], t0
        for anc, src, a, b, crop, jeu in segs:
            t = t0 if anc is None else T(seq, anc, prev); prev = t
            d = {"t0": round(t - t0, 3), "src": src, "a": a, "b": b, "crop": crop, "contenir": crop == PLEIN}
            if jeu is not None: d["jeu"] = jeu
            out.append(d)
        return {"type": "video", "segs": out}
    return f

# =============================== Storyboard ===============================
# S0 · Accroche
P("S0", 0.0, img(IL("01-ouverture")), {"z0": 1.0, "z1": 1.06, "cx": 0.4},
  [calque("S0", "titre", [(0.5, 1), (1.6, 2)])])
P("S0", "on a invite", img(IL("02-questionnaire")), CAM_IN,
  [calque("S0", "enquete", [(None, 1), ("environ", 2), ("tabas", 3), ("ecrans", 4), ("maletes", 5), ("violences", 6), ("en ligne", 7)])])
P("S0", "nos adolescents", img(IL("01-ouverture")), {"z0": 1.06, "z1": 1.0, "cx": 0.4},
  [calque("S0", "titre", [(None, 2), ("vont ils", 3)])])
P("S0", "trois semaines", fond_etapes("S0", lambda k: AN("onnesaitpas", k), [(None, 1), ("la reponse honnete", 2), ("presque toujours", 3)]), CAM_IN)
P("S0", "sur les consommations", fond_etapes("S0", lambda k: AN("consobien", k), [(None, 1), ("sur le bien", 2), ("pas parce que", 3)]), CAM_IN)
P("S0", "cette video raconte", scene(), {"z0": 1.0, "z1": 1.03},
  [calque("S0", "equipe", [("intelligence", 1), ("ses agents", 2), ("+0.5", 3)])],
  [sprite("04-equipe", 210, 130, 750, dy=300)])
P("S0", "une equipe qui ne prend", scene(), {"z0": 1.0, "z1": 1.03},
  [calque("S0", "bulle-cafe", [("pause cafe", 1)], monte=0, pop=(640, 300))],
  [sprite("03-robot-cafe", 650, 200, 820, dx=700)])
# S1 · Le projet
P("S1", None, fond_etapes("S1", lambda k: AN("cours", k), [(None, 0), ("systemes", 1)]), CAM_IN, trans="smoothleft")
P("S1", "la consigne", fond_etapes("S1", lambda k: DI(2, k), [(None, 1), ("la source", 2), ("les consommations", 3), ("les ecrans", 4), ("le bien", 5)]), CAM_IN)
# S2 · L'équipe et le dépôt
P("S2", None, img(IL("05-cheffe-de-projet")), {"z0": 1.0, "z1": 1.05, "cx": 0.45},
  [calque("S2", "nom", [("moi je suis", 1)], fin="claude code"), calque("S2", "tampon", [("je decide", 1)], monte=0, pop=(1080, 640))],
  trans="smoothleft")
P("S2", "claude code", img(V + "terminal_claude_code.png", contenir=True, couleur=(12, 12, 12)), {"z0": 1.0, "z1": 1.06, "cx": 0.3, "cy": 0.3},
  [calque("S2", "c-anthropic", [("+0.5", 1)])])
P("S2", "et il delegue", scene(), {"z0": 1.0, "z1": 1.03},
  [calque("S2", "equipe", [(None, 1), ("un relecteur", 2), ("un auditeur", 3)])],
  [sprite("04-equipe", 210, 130, 750, dy=300)])
P("S2", "dautres sont lances", img(V + "capture-3.png"), {"z0": 1.06, "z1": 1.06, "cy0": 0.3, "cy1": 0.7})
P("S2", "tout ce cadre", img(V + "capture-1.png"), {"z0": 1.0, "z1": 1.06, "cx": 0.25, "cy": 0.4},
  [calque("S2", "github", [("+0.6", 1)])])
P("S2", "des regles de", fond_etapes("S2", lambda k: DI(4, k), [(None, 1), ("chaque chiffre", 2)]), CAM_IN)
P("S2", "concretement", img(V + "capture-2.png"), {"z0": 1.08, "z1": 1.08, "cy0": 0.25, "cy1": 0.75})
P("S2", "en trois semaines", img(DI(5)), CAM_IN)
# S3 courte · Ce que disent les données
P("S3c", None, img(IL("02-questionnaire")), {"z0": 1.06, "z1": 1.0, "cx": 0.6},
  [calque("S3c", "une-edition", [("chaque chiffre", 1), ("ce ne sont pas", 2)])], trans="smoothleft")
P("S3c", "en 2022", fond_etapes("S3c", lambda k: DI(7, k), [(None, 0), ("26", 1), ("14", 2), ("cote ecran", 3), ("en 2025 pres", 4), ("les filles", 5), ("mais pour savoir", 6)]), CAM_IN,
  [calque("S3c", "s-causal", [("lassociation", 1)], fin="mais pour savoir")])
# D · Démonstration
P("S3c", "fin", img(AN("chap-demo")), {"z0": 1.0, "z1": 1.04}, trans="smoothleft")
P("D1", None, fond_etapes("D1", lambda k: AN("archi", k), [(None, 1), ("a premier", 2), ("a second", 3), ("une table harmonisee", 4), ("la base est publiee", 5), ("exportee en csv", 6)]),
  {"z0": 1.0, "z1": 1.02})
P("D1", "pourquoi", fond_etapes("D1", lambda k: AN("formats", k), [(None, 1), ("eparquait", 2)]), CAM_IN)
P("D2", None, video("D2", [(None, TERM, 0, 42.5, PLEIN, 4.0), ("la construction", TERM, 84, 97.5, PLEIN, 2.6),
                           ("le controle", TERM, 116, 139, PLEIN, 2.4), ("comme ce code", TERM, 139, 150, ZC8, None),
                           ("interroge", TERM, 238, 259.5, PLEIN, 2.5), ("chaque recodage", TERM, 262, 298, PLEIN, 2.2),
                           ("et une requete", TERM, 300, 351.5, PLEIN, 3.2)]),
  calques=[{"path": AN("tag-demo"), "t0": 0.2, "t1": None, "monte": 0}, {"path": AN("tag-acc"), "t0": 0.2, "t1": None, "monte": 0},
           calque("D2", "b-dl", [("recupere", 1)], fin="la construction"), calque("D2", "b-build", [("9 tables", 1)], fin="le controle"),
           calque("D2", "s-b2481", [("2481", 1)], fin="le controle", monte=0), calque("D2", "s-b2411", [("2411", 1)], fin="le controle", monte=0),
           calque("D2", "s-c22", [("22", 1)], fin="chaque recodage", monte=0), calque("D2", "s-c21", [("21", 1)], fin="chaque recodage", monte=0),
           calque("D2", "s-c5", [("5 ont", 1)], fin="chaque recodage", monte=0), calque("D2", "s-c1", [("un seul", 1)], fin="chaque recodage", monte=0),
           calque("D2", "b-check", [("comme ce code", 1)], fin="interroge"), calque("D2", "s-code8", [("code 8", 1)], fin="interroge", monte=0),
           calque("D2", "b-contrat", [("sur 49", 1)], fin="chaque recodage"),
           calque("D2", "b-recod", [("chaque recodage", 1)], fin="et une requete"),
           calque("D2", "b-tabac", [("26", 1)]), calque("D2", "s-tabac", [("26", 1)], monte=0)])
P("D3", None, video("D3", [(None, CODE, 10, 24, ZCODE, None), ("en 2022", CODE, 44, 52, ZCODE, None), ("en 2025", CODE, 56, 64, ZCODE, None),
                           ("cette macro", CODE, 26, 40, ZCODE, None), ("et table", CODE, 66, 85, ZCODE, None)]),
  calques=[{"path": AN("tag-code"), "t0": 0.2, "t1": None, "monte": 0},
           calque("D3", "b-code0", [("+0.4", 1)], fin="en 2022"), calque("D3", "b-code1", [("en 2022", 1)], fin="en 2025"),
           calque("D3", "b-code2", [("en 2025", 1)], fin="cette macro"), calque("D3", "b-code3", [("cette macro", 1)], fin="et table"),
           calque("D3", "b-code4", [("et table", 1)])])
P("D4", None, video("D4", [(None, TERM, 380, 393.5, PLEIN, 4.0)]),
  calques=[{"path": AN("tag-demo"), "t0": 0.0, "t1": None, "monte": 0}, {"path": AN("tag-acc"), "t0": 0.0, "t1": None, "monte": 0},
           calque("D4", "b-kaggle", [("le jeton", 1)])])
P("D4", "les fichiers source", fond_etapes("D4", lambda k: AN("robustesse", k), [(None, 1), ("+0.2", 2), ("chaque correction", 3), ("et depuis", 4)]), CAM_IN)
# S4 courte · Comparer
P("D4", "fin", img(AN("chap-comparer")), {"z0": 1.0, "z1": 1.04}, trans="smoothleft")
P("S4c", None, img(IL("10-vue-aerienne")), {"z0": 1.0, "z1": 1.05, "cx": 0.717, "cy": 0.798},
  [calque("S4c", "cercles", [("six cercles", 1), ("+0.45", 2), ("+0.45", 3), ("+0.45", 4), ("+0.45", 5), ("+0.45", 6)], monte=0)])
P("S4c", "je mattendais", img(DI(9)), CAM_IN)
P("S4c", "dans le reste", img(DI(10)), CAM_IN)
P("S4c", "dans le pacifique", img(IL("11-pacifique")), {"z0": 1.0, "z1": 1.05, "cx": 0.55},
  [calque("S4c", "pacifique", [(None, 1), ("ni les memes ages", 2), ("ni les memes annees", 3), ("ni les memes questions", 4)])])
P("S4c", "il faut aller", fond_etapes("S4c", lambda k: AN("carte-france", k), [(None, 1), ("metropole", 2), ("la reunion", 3), ("guyane", 4), ("+0.6", 5)]),
  {"z0": 1.0, "z1": 1.02})
P("S4c", "face a la metropole", fond_etapes("S4c", lambda k: DI(12, k), [(None, 0), ("deux fois et demi", 1), ("pres de quatre", 2), ("presque deux", 3), ("au meme niveau", 4), ("ce sont des", 5)]),
  CAM_IN, [calque("S4c", "logo-ofdt", [(None, 1)], fin="deux fois et demi")])
P("S4c", "et dans le monde", fond_etapes("S4c", lambda k: AN("carte-monde", k), [(None, 0), ("95", 1), ("1413", 2)]), {"z0": 1.0, "z1": 1.02})
P("S4c", "ni le tabac", fond_etapes("S4c", lambda k: DI(13, k), [(None, 1), ("au global", 2), ("obtient 80", 3), ("seulement 13", 4)]), CAM_IN)
P("S4c", "bilan", fond_etapes("S4c", lambda k: AN("2sur17", k), [(None, 1), ("deux seulement", 2), ("la metropole", 3)]), CAM_IN)
P("S4c", "le plus proche", img(DI(14)), CAM_IN)
P("S4c", "ce manque", fond_etapes("S4c", lambda k: AN("senat", k), [(None, 0), ("le senat", 1)]), CAM_IN)
# S5 · Interopérabilité
P("S4c", "fin", img(AN("chap-interop")), {"z0": 1.0, "z1": 1.04}, [calque("S4c", "logo-eif", [("+0.6", 1)])], trans="smoothleft")
P("S5", None, fond_etapes("S5", lambda k: DI(15, k), [(None, 0), ("le niveau juridique", 1), ("le niveau technique", 2)]), CAM_IN)
P("S5", "un dictionnaire", fond_etapes("S5", lambda k: AN("standards", k), [(None, 1), ("une fiche", 2)]), CAM_IN)
P("S5", "le niveau organisationnel", fond_etapes("S5", lambda k: DI(15, k), [(None, 2), ("+0.2", 3), ("le vrai verrou", 4)]), CAM_IN)
P("S5", "sur les memes periodes", scene(), {"z0": 1.0, "z1": 1.03},
  [calque("S5", "claquettes", [(None, 1), ("+0.8", 2), ("+0.6", 3)])], [sprite("06-claquettes", 360, 170, 800, dy=500)])
# S6 · Ce que j'ai appris
P("S6", None, fond_etapes("S6", lambda k: AN("cadrer", k), [(None, 0), ("cadre", 1), ("decide", 2), ("verifie", 3)]), CAM_IN, trans="smoothleft")
P("S6", "sur un point", scene(), {"z0": 1.0, "z1": 1.03}, sprites=[sprite("07-robot-loupe", 345, 200, 820, dx=-700)])
P("S6", "le 2", scene("nuit"), {"z0": 1.0, "z1": 1.03},
  [calque("S6", "incident", [("le 2 novembre", 1), ("kaggle publique", 2), ("il la vu", 3), ("kaggle a refuse", 4), ("depuis la procedure", 5)])],
  [sprite("08-robot-oups", 770, 230, 820, dx=700)])
P("S6", "autres erreurs", fond_etapes("S6", lambda k: DI(17, k), [(None, 1), ("+0.4", 2), ("de multiplier", 3), ("ai aussi appris", 4), ("+0.6", 5)]),
  CAM_IN, [calque("S6", "logo-mistral", [("mistral", 1)], fin="mais aucune")])
P("S6", "source numerotee", fond_etapes("S6", lambda k: AN("pages-rapport", k), [(None, 1), ("legende", 2), ("marche", 3), ("lusage de r", 4)]), CAM_IN)
P("S6", "et la richesse", scene(), {"z0": 1.0, "z1": 1.03},
  [calque("S6", "sources", [(None, 0), ("data gov", 1), ("lofdt", 2), ("loms", 3), ("lonu", 4), ("les rapports", 5)])],
  [sprite("09-robot-documents", 40, 200, 820, dx=-700)])
# S7 · Recommandations et conclusion
P("S7", None, img("img/carrousel-4.png"), CAM_IN, trans="smoothleft")
P("S7", "le rapport propose", img(AN("couvertures", 1)), {"z0": 1.0, "z1": 1.1, "cx": 0.24, "cy": 0.6})
P("S7", "dabord poser", fond_etapes("S7", lambda k: DI(18, k), [(None, 1), ("ensuite documenter", 2), ("couvrir les trois", 3), ("partager en", 4), ("une charte", 5)]), CAM_IN)
P("S7", "lopendata ne sert", fond_etapes("S7", lambda k: DI(19, k), [(None, 1), ("linteroperabilite ce", 2), ("plus les sources", 3), ("des donnees comparables", 4)]), CAM_IN)
P("S7", "comme celle", img(IL("01-ouverture")), {"z0": 1.03, "z1": 1.0, "cx": 0.4}, [calque("S7", "titre", [(None, 2)])])
# S8 · Épilogue
P("S7", "fin", img(IL("14-horizon")), {"z0": 1.0, "z1": 1.05}, [calque("S7", "epilogue", [("+0.3", 1)])], trans="smoothleft")
P("S8", "explorer comment", img(IL("05-cheffe-de-projet")), {"z0": 1.04, "z1": 1.0, "cx": 0.7}, [calque("S8", "e-ia", [("+0.5", 1)])])
P("S8", "mais au dela", img(IL("01-ouverture")), {"z0": 1.0, "z1": 1.05, "cx": 0.35}, [calque("S8", "e-question", [("comment mieux", 1)])])
P("S8", T("S8", "agir", plans[-1]["t"]) + 0.9, img(IL("12-prevention")), CAM_IN, [calque("S8", "p-prevenir", [(None, 1), ("les etablissements", 2)])])
P("S8", "faciliter lacces", img(IL("13-ecoute")), CAM_IN, [calque("S8", "p-accompagner", [(None, 1), ("donner davantage", 2)])])
P("S8", "associer les", img(IL("15-actions")), {"z0": 1.0, "z1": 1.06, "cx": 0.5, "cy": 0.45},
  [calque("S8", "p-actions", [(None, 1)]), calque("S8", "p-pistes", [("ce ne sont que", 1)])])
P("S8", "si ce projet", img(IL("14-horizon")), {"z0": 1.05, "z1": 1.0}, [calque("S8", "final", [("une vraie victoire", 1)])])
# Générique
tg = DERNIER["S8"] + INTRO + 2.2
for nom, d in (("g-merci", 6.0), ("g-sources", 6.5), ("g-outils", 6.5), ("g-fin", 6.5)):
    plans.append({"t": round(tg, 3), "seq": "G", "anc": nom, "fond": img(AN(nom)), "cam": {"z0": 1.0, "z1": 1.03}, "calques": [], "sprites": [], "trans": "smoothleft"})
    tg += d
fin = tg
for i, p in enumerate(plans):
    p["d"] = round((plans[i + 1]["t"] if i + 1 < len(plans) else fin) - p["t"], 3)
    if p["d"] < 1.0: print(f"!! plan {i} trop court : {p['d']} s ({p['seq']} {p['anc']})")
    print(f"{i:3d} {p['t']:7.1f} {p['d']:5.1f}s {p['seq']:4s} {str(p['anc'])[:24]:24s} {p['fond'].get('path', p['fond']['type'])[-40:]}")
json.dump({"x": X, "intro": INTRO, "fin": round(fin, 2), "clips": "clips4", "plans": plans}, open("plan4.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("durée totale", round(fin, 1), "s")
