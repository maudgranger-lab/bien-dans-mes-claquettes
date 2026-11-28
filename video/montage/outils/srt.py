# Sous-titres : texte du script (orthographe juste), calé mot à mot sur la transcription de la voix.
import sys, json, re, unicodedata, difflib
sys.stdout.reconfigure(encoding="utf-8")
def norm(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode())
script = open(sys.argv[1], encoding="utf-8").read()
# Écarts entre le script et ce qui a été dit
for a, b in [("ça me semble beaucoup", "ça semble beaucoup"), ("Il l'a vu et me l'a", "Il l'a vu et il me l'a")]:
    script = script.replace(a, b)
C = json.load(open("voix_carte.json", encoding="utf-8")); P = json.load(open("plan.json", encoding="utf-8"))
I = P["intro"]; subs = []
for k in range(8):
    s = f"S{k}"
    sec = re.search(rf"## {s}\..*?\n(.*?)(?=\n## |\Z)", script, re.S).group(1)
    texte = " ".join(l for l in sec.split("\n") if l.strip() and not l.startswith("Images"))
    sw = texte.split()
    ww = [m for m in C["mots"] if m["seq"] == s]
    a, b = [norm(w) for w in sw], [norm(m["w"]) for m in ww]
    t = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for j in range(blk.size): t[blk.a + j] = (ww[blk.b + j]["s"], ww[blk.b + j]["e"])
    # interpolation des mots non retrouvés
    for i in range(len(sw)):
        if t[i] is None:
            p = next((t[j][1] for j in range(i - 1, -1, -1) if t[j]), ww[0]["s"])
            n = next((t[j][0] for j in range(i + 1, len(sw)) if t[j]), ww[-1]["e"])
            t[i] = (p, max(p, n))
    # découpage : phrase ou 84 caractères au plus
    cur = []
    for i, w in enumerate(sw):
        cur.append(i)
        txt = " ".join(sw[j] for j in cur)
        fin_phrase = re.search(r"[.?!…:;]$", w) and len(txt) > 25
        trop = i + 1 < len(sw) and len(txt + " " + sw[i + 1]) > 84
        virg = re.search(r",$", w) and len(txt) > 55
        if trop and not fin_phrase and not virg:
            cs = [k for k, j in enumerate(cur[:-1]) if re.search(r"[,:;]$", sw[j]) and len(" ".join(sw[x] for x in cur[:k + 1])) >= 20]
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
    mots = txt.split(); best = min(range(1, len(mots)), key=lambda k: abs(len(" ".join(mots[:k])) - len(txt) / 2))
    return " ".join(mots[:best]) + "\n" + " ".join(mots[best:])
with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i, (a, b, txt) in enumerate(subs, 1):
        f.write(f"{i}\n{fmt(a)} --> {fmt(b)}\n{lignes(txt)}\n\n")
print(len(subs), "sous-titres")
