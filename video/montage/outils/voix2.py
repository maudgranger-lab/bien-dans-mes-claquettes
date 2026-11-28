# Assemble la voix V2 : coupe les répétitions, raccourcit les longues pauses, enchaîne les séquences.
import sys, json, wave, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
SR = 48000
SEQS = ["S0", "S1", "S2", "S3c", "D1", "D2", "D3", "D4", "S4c", "S5", "S6", "S7", "S8"]
COUPES = {  # répétitions après bafouillage : on garde la dernière prise
    "S3c": [(23.70, 29.83)],   # « Chez les filles, 28 %… » dit deux fois
    "D3": [(26.20, 36.19)],    # « et la table comparabilité… » dit trois fois
    "S6": [(46.06, 61.09)],    # « D'autres erreurs… par exemple… » dit deux fois
    "S8": [(44.96, 54.72)],    # « Mais si ce projet permet… » dit deux fois
}
PAUSE_MAX, GARDE = 0.80, 0.38     # une pause plus longue que PAUSE_MAX est ramenée à 2 x GARDE
ENTRE = {"S1": 1.2, "S2": 1.2, "S3c": 1.6, "D1": 4.0, "D2": 1.2, "D3": 1.2, "D4": 1.2,
         "S4c": 3.8, "S5": 3.6, "S6": 2.0, "S7": 1.6, "S8": 3.6}   # silence avant la séquence (cartons)
XF = int(0.012 * SR)              # fondu aux raccords
out, carte, mots, t = [], [], [], 0.0
for s in SEQS:
    e = ENTRE.get(s, 0.0)
    out.append(np.zeros(int(e * SR), np.float32)); t += e
    w = wave.open(f"clean2/{s}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); dur = len(x) / SR
    ev = [l.split(": ") for l in open(f"sil2/{s}.sil").read().split("\n") if l]
    sil, a = [], None
    for kk, v in ev:
        if kk == "silence_start": a = float(v)
        elif a is not None: sil.append((a, float(v))); a = None
    if a is not None: sil.append((a, dur))
    if sil and sil[0][0] < 0.05: sil[0] = (0.0, sil[0][1])
    debut = sil[0][1] - 0.15 if sil and sil[0][0] == 0.0 else 0.0
    fin = sil[-1][0] + 0.35 if sil and sil[-1][1] >= dur - 0.05 else dur
    ws = [w for g in json.load(open(f"tr2/{s}.json", encoding="utf-8")) for w in g["words"]]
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
    n0 = len(carte)
    for a, b in garder:
        seg = x[int(a * SR):int(b * SR)].copy()
        r = np.linspace(0, 1, XF); seg[:XF] *= r; seg[-XF:] *= r[::-1]
        carte.append((s, a, b, t)); out.append(seg); t += b - a
    for wd in ws:
        for ss, a, b, t0 in carte[n0:]:
            if a - 0.05 <= wd["s"] < b:
                mots.append({"seq": s, "w": wd["w"], "s": t0 + max(0, wd["s"] - a), "e": t0 + min(b, wd["e"]) - a}); break
    print(f"{s:4s}: {dur:6.1f}s -> {sum(b - a for a, b in garder):6.1f}s, {len(enlever)} coupes, debut global {carte[n0][3]:6.1f}")
y = np.concatenate(out)
w = wave.open("voix2_brute.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes()); w.close()
json.dump({"carte": carte, "mots": mots}, open("voix2_carte.json", "w", encoding="utf-8"), ensure_ascii=False)
print(f"total {t:.1f}s")
