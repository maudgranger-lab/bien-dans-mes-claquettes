import json
P = json.load(open("plan.json", encoding="utf-8")); c = P["cues"]; X = 0.35; fin = P["fin"]
ins = " ".join(f"-i clips/c{i:02d}.mp4" for i in range(len(c)))
f, prev = [], "[0:v]"
for k in range(1, len(c)):
    out = f"[x{k}]"
    f.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={c[k]['t']:.3f}{out}"); prev = out
f.append(f"{prev}fade=t=in:st=0:d=1.0,fade=t=out:st={fin-3:.2f}:d=3,format=yuv420p[v]")
n = len(c)
cmd = (f'pixi exec --spec ffmpeg ffmpeg -hide_banner -loglevel error -y {ins} -i mix.wav -i bdmc_video.srt '
       f'-filter_complex "{";".join(f)}" -map "[v]" -map {n}:a -map {n+1}:s -c:v libx264 -preset medium -crf 20 -r 25 '
       f'-c:a aac -b:a 192k -c:s mov_text -metadata:s:s:0 language=fre -metadata:s:s:0 title="Français" -t {fin:.2f} -movflags +faststart bdmc_video.mp4')
open("assembler.sh", "w").write(cmd + "\n")
