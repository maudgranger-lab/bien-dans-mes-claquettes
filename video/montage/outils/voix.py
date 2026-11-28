# Assemble la voix : coupe les cafouillages, raccourcit les longues pauses, enchaîne les séquences.
import sys, json, wave, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
SR = 48000
COUPES = {"S6": [(51.55, 53.95)], "S7": [(60.50, 61.60)]}   # « le rapport de l'ONU cite… », « Moi, »
PAUSE_MAX, GARDE = 0.80, 0.38     # une pause plus longue que PAUSE_MAX est ramenée à 2 x GARDE
ENTRE = 1.2                       # silence entre deux séquences
XF = int(0.012 * SR)              # fondu aux raccords
out, carte, mots, t = [], [], [], 0.0
for k in range(8):
    s = f"S{k}"
    w = wave.open(f"clean/{s}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); dur = len(x) / SR
    ev = [l.split(": ") for l in open(f"tr/{s}.sil").read().split("\n") if l]
    sil, a = [], None
    for kk, v in ev:
        if kk == "silence_start": a = float(v)
        elif a is not None: sil.append((a, float(v))); a = None
    if a is not None: sil.append((a, dur))
    if sil and sil[0][0] < 0.05: sil[0] = (0.0, sil[0][1])
    debut = sil[0][1] - 0.15 if sil and sil[0][0] == 0.0 else 0.0
    fin = sil[-1][0] + 0.35 if sil and sil[-1][1] >= dur - 0.05 else dur
    ws0 = [w for g in json.load(open(f"tr/{s}.json", encoding="utf-8")) for w in g["words"]]
    fin = min(fin, ws0[-1]["e"] + 0.5)
    enlever = [c for c in COUPES.get(s, [])]
    for a, b in sil:
        if b - a > PAUSE_MAX and a > debut and b < fin:
            enlever.append((a + GARDE, b - GARDE))
    enlever.sort()
    garder, cur = [], max(0.0, debut)
    for a, b in enlever:
        if a > cur: garder.append((cur, a))
        cur = max(cur, b)
    garder.append((cur, fin))
    for a, b in garder:
        seg = x[int(a * SR):int(b * SR)].copy()
        r = np.linspace(0, 1, XF); seg[:XF] *= r; seg[-XF:] *= r[::-1]
        carte.append((s, a, b, t)); out.append(seg); t += b - a
    ws = [w for g in json.load(open(f"tr/{s}.json", encoding="utf-8")) for w in g["words"]]
    for wd in ws:
        for ss, a, b, t0 in carte:
            if ss == s and a - 0.05 <= wd["s"] < b:
                mots.append({"seq": s, "w": wd["w"], "s": t0 + max(0, wd["s"] - a), "e": t0 + min(b, wd["e"]) - a}); break
    print(f"{s}: {dur:6.1f}s -> {sum(b - a for a, b in garder):6.1f}s, {len(enlever)} coupes, debut global {carte[-len(garder)][3]:.1f}")
    out.append(np.zeros(int(ENTRE * SR), np.float32)); t += ENTRE
y = np.concatenate(out)
w = wave.open("voix_brute.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes()); w.close()
json.dump({"carte": carte, "mots": mots}, open("voix_carte.json", "w", encoding="utf-8"), ensure_ascii=False)
print(f"total {t:.1f}s")
