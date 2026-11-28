# Sous-titres V3 : texte des scripts (orthographe juste), calé mot à mot sur la transcription de la voix.
# Usage : python srt2.py script_voix_off.md sequence_demo.md sortie.srt
import sys, json, re, unicodedata, difflib
sys.stdout.reconfigure(encoding="utf-8")
def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())
script = open(sys.argv[1], encoding="utf-8").read()
demo = open(sys.argv[2], encoding="utf-8").read()
script = script.replace("province Sud", "Province Sud"); demo = demo.replace("province Sud", "Province Sud")
CONJ = {"et", "mais", "qui", "que", "pour", "avec", "dans", "sur", "puis", "car", "ou", "comme", "sans", "à", "en"}
FAIBLES = {"le", "la", "les", "de", "des", "du", "un", "une", "l'", "d'", "et", "à", "au", "aux", "en", "ce", "ces", "son", "sa", "ses", "qui", "que"}
C = json.load(open("voix4_carte.json", encoding="utf-8")); P = json.load(open("plan4.json", encoding="utf-8"))
I = P["intro"]; subs = []

def section(src, titre):
    return re.search(r"## " + titre + r".*?\n(.*?)(?=\n## |\n---|\Z)", src, re.S).group(1)
D = section(demo, re.escape("3. Voix off"))
def texte(s):
    if s in ("S0", "S1", "S2", "S5", "S6", "S7", "S8"): sec = section(script, re.escape(s) + r"\.")
    elif s == "S3c": sec = section(demo, re.escape("4. S3 courte"))
    elif s == "S4c": sec = section(demo, re.escape("5. S4 courte"))
    else: sec = re.search(r"\[" + s + r" ·[^\]]*\]\n(.*?)(?=\n\[D|\Z)", D, re.S).group(1)
    return " ".join(l for l in sec.split("\n") if l.strip() and not l.startswith(("Images", "À enregistrer", "[")))

for s in ["S0", "S1", "S2", "S3c", "D1", "D2", "D3", "D4", "S4c", "S5", "S6", "S7", "S8"]:
    sw = texte(s).split()
    ww = [m for m in C["mots"] if m["seq"] == s]
    a, b = [norm(w) for w in sw], [norm(m["w"]) for m in ww]
    t = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for j in range(blk.size): t[blk.a + j] = (ww[blk.b + j]["s"], ww[blk.b + j]["e"])
    i = 0
    while i < len(sw):   # mots non retrouvés : répartis régulièrement entre les deux mots retrouvés qui les encadrent
        if t[i] is not None: i += 1; continue
        j = i
        while j < len(sw) and t[j] is None: j += 1
        p = t[i - 1][1] if i > 0 else ww[0]["s"]
        n = t[j][0] if j < len(sw) else ww[-1]["e"]
        pas = max(n - p, 0.0) / (j - i)
        for k in range(i, j): t[k] = (p + (k - i) * pas, p + (k - i + 1) * pas)
        i = j
    cur = []   # découpage : phrase, virgule après 55 caractères, ou 84 caractères au plus
    for i, w in enumerate(sw):
        cur.append(i)
        txt = " ".join(sw[j] for j in cur)
        fin_phrase = re.search(r"[.?!…:;]$", w) and len(txt) > 25
        trop = i + 1 < len(sw) and len(txt + " " + sw[i + 1]) > 84
        virg = re.search(r",$", w) and len(txt) > 55
        if trop and not fin_phrase and not virg:
            cs = [k for k, j in enumerate(cur[:-1]) if re.search(r"[,:;]$", sw[j]) and len(" ".join(sw[x] for x in cur[:k + 1])) >= 20]
            if not cs:
                cs = [k for k, j in enumerate(cur[:-1]) if sw[cur[k + 1]].lower() in CONJ and len(" ".join(sw[x] for x in cur[:k + 1])) >= 30]
            if cs:
                k = cs[-1]; tete, cur = cur[:k + 1], cur[k + 1:]
                subs.append([t[tete[0]][0] + I, t[tete[-1]][1] + I, " ".join(sw[j] for j in tete)])
                continue
        if fin_phrase or trop or virg or i + 1 == len(sw):
            subs.append([t[cur[0]][0] + I, t[cur[-1]][1] + I, txt]); cur = []
for i in range(len(subs)):
    nxt = subs[i + 1][0] if i + 1 < len(subs) else 1e9
    subs[i][1] = min(max(subs[i][1] + 0.3, subs[i][0] + 1.2), nxt - 0.05)
def fmt(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
def lignes(txt):
    if len(txt) <= 42: return txt
    mots = txt.split()
    def cout(k):
        c = abs(len(" ".join(mots[:k])) - len(txt) / 2)
        if re.search(r"[,:;.]$", mots[k - 1]): c -= 8
        if mots[k - 1].lower() in FAIBLES or mots[k - 1].endswith("'"): c += 12
        return c
    best = min(range(1, len(mots)), key=cout)
    return " ".join(mots[:best]) + "\n" + " ".join(mots[best:])
with open(sys.argv[3], "w", encoding="utf-8") as f:
    for i, (a, b, txt) in enumerate(subs, 1):
        f.write(f"{i}\n{fmt(a)} --> {fmt(b)}\n{lignes(txt)}\n\n")
print(len(subs), "sous-titres")
