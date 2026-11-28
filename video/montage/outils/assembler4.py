# Assemble la vidéo en deux temps pour ménager la mémoire : 4 blocs de plans enchaînés (fondus ou glissés),
# puis les blocs entre eux, avec la bande son et les sous-titres. Écrit assembler4.sh.
import json
P = json.load(open("plan4.json", encoding="utf-8")); c = P["plans"]; X = P["x"]; fin = P["fin"]
FF = "pixi exec --spec ffmpeg ffmpeg -hide_banner -loglevel error -y"
n = len(c); G = 4; taille = -(-n // G)
blocs = [list(range(i, min(n, i + taille))) for i in range(0, n, taille)]
cmds = []
for g, idx in enumerate(blocs):
    a = idx[0]
    ins = " ".join(f"-threads 2 -i clips4/c{i:03d}.mp4" for i in idx)
    f, prev = [], "[0:v]"
    for j, k in enumerate(idx[1:], 1):
        out = f"[x{j}]"
        f.append(f"{prev}[{j}:v]xfade=transition={c[k]['trans']}:duration={X}:offset={c[k]['t'] - c[a]['t']:.3f}{out}"); prev = out
    graph = ";".join(f) + f";{prev}format=yuv420p[v]" if f else "[0:v]format=yuv420p[v]"
    cmds.append(f'{FF} {ins} -filter_complex "{graph}" -map "[v]" -c:v libx264 -preset veryfast -crf 14 -r 25 bloc4_{g}.mp4')
ins = " ".join(f"-i bloc4_{g}.mp4" for g in range(len(blocs)))
f, prev = [], "[0:v]"
for g in range(1, len(blocs)):
    k = blocs[g][0]; out = f"[y{g}]"
    f.append(f"{prev}[{g}:v]xfade=transition={c[k]['trans']}:duration={X}:offset={c[k]['t']:.3f}{out}"); prev = out
f.append(f"{prev}fade=t=in:st=0:d=1.0,fade=t=out:st={fin - 2.5:.2f}:d=2.5,format=yuv420p[v]")
m = len(blocs)
cmds.append(f'{FF} {ins} -i mix4.wav -i bdmc_video4.srt -filter_complex "{";".join(f)}" -map "[v]" -map {m}:a -map {m + 1}:s '
            f'-c:v libx264 -preset medium -crf 20 -r 25 -c:a aac -b:a 192k -c:s mov_text -metadata:s:s:0 language=fre '
            f'-metadata:s:s:0 title="Français" -t {fin:.2f} -movflags +faststart bdmc_video4.mp4')
open("assembler4.sh", "w").write("\n".join(cmds) + "\n")
print(len(blocs), "blocs :", [len(b) for b in blocs])
