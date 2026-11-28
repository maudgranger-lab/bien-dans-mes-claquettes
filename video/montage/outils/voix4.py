# Voix V4 : comme V3, plus deux pauses de lecture en S4c (encart « même classe », diapo 14). V3 : comme V2 (coupes des répétitions, pauses raccourcies), mais
# - audio des prises originales à peine traitées (clean3 : passe-haut seul), la résonance venait du débruitage ;
# - insertion de la phrase « écrans » (prise E) dans S3c, après « cannabis » ;
# - pauses ajoutées (D4 : laisser lire le terminal Kaggle) ;
# - S8 : première prise de « Prévenir plutôt que culpabiliser » coupée.
# Les silences (sil2) et les mots (tr2) restent ceux des prises débruitées : mêmes instants.
import sys, json, wave, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
SR = 48000
SEQS = ["S0", "S1", "S2", "S3c", "D1", "D2", "D3", "D4", "S4c", "S5", "S6", "S7", "S8"]
COUPES = {
    "S3c": [(23.70, 29.83)],
    "D3": [(26.20, 36.19)],
    "S6": [(46.06, 61.09)],
    "S8": [(23.55, 27.40), (44.96, 54.72)],   # « Prévenir plutôt que culpabiliser » dit deux fois ; « Mais si ce projet… » idem
}
INSERE = {"S3c": (17.60, "E", 1.85, 15.30)}   # (instant local, prise, début, fin)
PAUSES = {"D4": [(8.40, 2.0)], "S4c": [(42.95, 2.5), (117.60, 2.0)]}                 # (instant local, durée de silence ajoutée)
PAUSE_MAX, GARDE = 0.80, 0.38
ENTRE = {"S1": 1.2, "S2": 1.2, "S3c": 1.6, "D1": 4.0, "D2": 1.2, "D3": 1.2, "D4": 1.2,
         "S4c": 3.8, "S5": 3.6, "S6": 2.0, "S7": 1.6, "S8": 3.6}
XF = int(0.012 * SR)

def charge(s):
    w = wave.open(f"clean3/{s}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    return x, len(x) / SR
def mots(s): return [w for g in json.load(open(f"tr2/{s}.json", encoding="utf-8")) for w in g["words"]]
def silences(s, dur):
    ev = [l.split(": ") for l in open(f"sil2/{s}.sil").read().split("\n") if l]
    sil, a = [], None
    for kk, v in ev:
        if kk == "silence_start": a = float(v)
        elif a is not None: sil.append((a, float(v))); a = None
    if a is not None: sil.append((a, dur))
    if sil and sil[0][0] < 0.05: sil[0] = (0.0, sil[0][1])
    return sil

out, carte, MOTS, t = [], [], [], 0.0
def colle(seg):
    global t
    seg = seg.copy(); r = np.linspace(0, 1, XF); seg[:XF] *= r; seg[-XF:] *= r[::-1]
    out.append(seg); t += len(seg) / SR
def silence(d):
    global t
    out.append(np.zeros(int(d * SR), np.float32)); t += int(d * SR) / SR

for s in SEQS:
    silence(ENTRE.get(s, 0.0))
    x, dur = charge(s); sil = silences(s, dur); ws = mots(s)
    debut = sil[0][1] - 0.15 if sil and sil[0][0] == 0.0 else 0.0
    fin = sil[-1][0] + 0.35 if sil and sil[-1][1] >= dur - 0.05 else dur
    fin = min(fin, ws[-1]["e"] + 0.5)
    enlever = list(COUPES.get(s, []))
    for a, b in sil:
        if b - a > PAUSE_MAX and a > debut and b < fin and not any(c <= a <= d or c <= b <= d for c, d in COUPES.get(s, [])):
            enlever.append((a + GARDE, b - GARDE))
    enlever.sort()
    garder, cur = [], max(0.0, debut)
    for a, b in enlever:
        if a > cur: garder.append((cur, a))
        cur = max(cur, b)
    garder.append((cur, fin))
    # points de coupure : insertion d'une autre prise ou pause ajoutée
    evts = sorted([(p, "pause", d) for p, d in PAUSES.get(s, [])] + ([(INSERE[s][0], "ins", INSERE[s][1:])] if s in INSERE else []))
    # un point tombé dans une pause supprimée est ramené à la fin du morceau gardé qui le précède
    evts = [(p if any(a < p <= b for a, b in garder) else max(b for a, b in garder if b <= p), k, g) for p, k, g in evts]
    morceaux = []
    for a, b in garder:
        for p, kind, arg in evts:
            if a < p <= b: morceaux.append((a, p)); morceaux.append((kind, arg)); a = p
        if b > a: morceaux.append((a, b))
    for m in morceaux:
        if m[0] == "pause": silence(m[1])
        elif m[0] == "ins":
            src, a, b = m[1]; y, _ = charge(src)
            carte.append((s, a, b, t, src)); colle(y[int(a * SR):int(b * SR)])
        else:
            a, b = m; carte.append((s, a, b, t, s)); colle(x[int(a * SR):int(b * SR)])
    print(f"{s:4s}: fin globale {t:6.1f}")
# mots : chaque mot est placé dans le morceau de sa prise qui le contient
for s in SEQS:
    for src in [s] + ([INSERE[s][1]] if s in INSERE else []):
        for wd in mots(src):
            for ss, a, b, t0, sr in carte:
                if ss == s and sr == src and a - 0.05 <= wd["s"] < b:
                    MOTS.append({"seq": s, "w": wd["w"], "s": t0 + max(0, wd["s"] - a), "e": t0 + min(b, wd["e"]) - a}); break
MOTS.sort(key=lambda m: m["s"])
y = np.concatenate(out)
w = wave.open("voix4_brute.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes()); w.close()
json.dump({"carte": [c[:4] for c in carte], "mots": MOTS}, open("voix4_carte.json", "w", encoding="utf-8"), ensure_ascii=False)
print(f"total {t:.1f}s")
