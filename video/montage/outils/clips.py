# Écrit une commande ffmpeg par plan (zoom lent ou défilement), à lancer en parallèle.
import json
P = json.load(open("plan.json", encoding="utf-8")); X = 0.35; FPS = 25
cmds = []
for i, c in enumerate(P["cues"]):
    L = c["d"] + (X if i + 1 < len(P["cues"]) else 0)
    N = round(L * FPS); A = min(0.07, 0.025 + 0.0012 * c["d"])
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if c["mv"] == "in":   z, x, y = f"1+{A:.4f}*on/{N}", cx, cy
    elif c["mv"] == "out": z, x, y = f"{1+A:.4f}-{A:.4f}*on/{N}", cx, cy
    else:                  z, x, y = "1.10", cx, f"(ih-ih/zoom)*on/{N}"
    vf = f"scale=3840:2160,zoompan=z='{z}':x='{x}':y='{y}':d={N}:s=1920x1080:fps={FPS},setsar=1,format=yuv420p"
    cmds.append(f'pixi exec --spec ffmpeg ffmpeg -hide_banner -loglevel error -y -i img/{c["img"]}.png -vf "{vf}" -frames:v {N} -c:v libx264 -preset veryfast -crf 16 clips/c{i:02d}.mp4')
open("clips.sh", "w").write("\n".join(cmds) + "\n")
print(len(cmds), "plans")
