import sys, json, time, wave
import numpy as np
from faster_whisper import WhisperModel
modele, wavdir, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
seqs = sys.argv[4:]
m = WhisperModel(modele, device="cpu", compute_type="int8", cpu_threads=8)
for s in seqs:
    t = time.time()
    w = wave.open(f"{wavdir}/{s}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, info = m.transcribe(a, language="fr", word_timestamps=True,
                              vad_filter=False, condition_on_previous_text=False, beam_size=5, initial_prompt="Euh... alors, hum, je, je voulais... enfin, voilà. Bien dans mes Claquettes, data.gouv.nc, Kaggle, Claude.")
    out = []
    for g in segs:
        out.append({"start": g.start, "end": g.end, "text": g.text,
                    "words": [{"w": w.word, "s": w.start, "e": w.end, "p": w.probability} for w in g.words]})
    json.dump(out, open(f"{outdir}/{s}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(s, round(time.time() - t), "s", flush=True)
