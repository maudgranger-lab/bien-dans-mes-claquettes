# Nappe douce générée : accords lents + notes de piano clairsemées. Sortie WAV stéréo 48 kHz.
import sys, wave, numpy as np
duree = float(sys.argv[1]); out = sys.argv[2]
sr = 48000; n = int(duree * sr); t = np.arange(n) / sr
f = lambda note: 440 * 2 ** ((note - 69) / 12)
# Do maj7, La m7, Fa maj7, Sol 6 (notes MIDI)
accords = [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 52]]
L = 8.0  # secondes par accord
g = np.zeros((2, n))
rng = np.random.default_rng(7)
for k in range(int(duree / L) + 2):
    t0 = k * L - 1.5
    i0, i1 = max(0, int(t0 * sr)), min(n, int((t0 + L + 3) * sr))
    if i0 >= n: break
    tt = t[i0:i1] - t0
    env = np.sin(np.pi * np.clip(tt / (L + 3), 0, 1)) ** 2
    for note in accords[k % 4]:
        for d, pan in ((-0.12, 0.3), (0.12, 0.7)):
            fr = f(note) * 2 ** (d / 12 / 4)
            s = np.sin(2 * np.pi * fr * tt) + 0.25 * np.sin(4 * np.pi * fr * tt)
            g[0, i0:i1] += s * env * (1 - pan) * 0.05
            g[1, i0:i1] += s * env * pan * 0.05
    # deux ou trois notes de piano aigu par accord
    for j in rng.choice(4, 3, replace=False):
        tn = t0 + 1.5 + rng.uniform(0, L - 1)
        a, b = int(tn * sr), min(n, int((tn + 3) * sr))
        if a < 0 or a >= n: continue
        tt2 = t[a:b] - tn
        fr = f(accords[k % 4][j] + 24)
        s = (np.sin(2 * np.pi * fr * tt2) + 0.3 * np.sin(4 * np.pi * fr * tt2)) * np.exp(-tt2 * 1.6) * np.minimum(1, tt2 / 0.01)
        pan = rng.uniform(0.3, 0.7)
        g[0, a:b] += s * (1 - pan) * 0.06; g[1, a:b] += s * pan * 0.06
g /= np.abs(g).max() * 1.12
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((g.T * 32767).astype(np.int16).tobytes()); w.close()
