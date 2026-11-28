# Plan de montage lisible (minutage, séquence, image, apparitions) à partir de plan4.json.
import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
P = json.load(open("plan4.json", encoding="utf-8"))
NOMS = {"S0": "Accroche", "S1": "Le projet", "S2": "L'équipe et le dépôt", "S3c": "Ce que disent les données", "D1": "Démo · architecture et formats",
        "D2": "Démo · terminal", "D3": "Démo · code", "D4": "Démo · robustesse", "S4c": "Comparer : six cercles", "S5": "Interopérabilité",
        "S6": "Ce que j'ai appris", "S7": "Recommandations et conclusion", "S8": "Épilogue", "G": "Générique"}
def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"
def nom(p): return os.path.basename(p).replace(".png", "").replace(".mp4", "")
L = ["# Plan de montage V4", "", f"Durée totale : {mmss(P['fin'])}. Minutage dans la vidéo `bdmc_video4.mp4`.", "",
     "| début | durée | séquence | ce qu'on voit | apparitions |", "|---|---|---|---|---|"]
for p in P["plans"]:
    f = p["fond"]
    if f["type"] == "video": quoi = "démo : " + ", ".join(f"{nom(s['src'])} {s['a']:.0f}-{s['b']:.0f} s" for s in f["segs"])
    elif f["type"] == "etapes": quoi = nom(f["etapes"][-1][1]).rsplit("-e", 1)[0] + f" (apparitions en {len(f['etapes'])} temps)"
    elif f["type"] == "image": quoi = nom(f["path"])
    else: quoi = "fond " + f["nom"]
    if p["sprites"]: quoi += " + " + ", ".join(nom(s["path"]) for s in p["sprites"])
    cal = sorted({nom(c["path"]).rsplit("-e", 1)[0] for c in p["calques"]})
    anc = p["anc"] if isinstance(p["anc"], str) and p["anc"] not in ("fin",) else ""
    L.append(f"| {mmss(p['t'])} | {p['d']:.1f} s | {NOMS.get(p['seq'], p['seq'])}{' · « ' + anc + ' »' if anc and p['seq'] != 'G' else ''} | {quoi} | {', '.join(cal)} |")
open("plan_de_montage4.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print(len(P["plans"]), "lignes")
