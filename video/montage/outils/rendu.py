# Moteur de rendu des plans : calques (fond, sprites, surimpressions), caméra, extraits vidéo.
# Usage : python rendu.py plan3.json <indice du plan> [<indice>...]   → clips2/cNNN.mp4
import sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageFilter
W, H, FPS = 1920, 1080, 25
FF = ["pixi", "exec", "--spec", "ffmpeg", "ffmpeg", "-hide_banner", "-loglevel", "error"]
P = json.load(open(sys.argv[1], encoding="utf-8"))
X = P["x"]
SORTIE = P.get("clips", "clips2")

_cache = {}
def charge(path, mode="RGBA"):
    k = (path, mode)
    if k not in _cache: _cache[k] = Image.open(path).convert(mode)
    return _cache[k]

def couvre_path(path, fond=None, contenir=False):
    k = ("couvre", path, contenir, fond)
    if k not in _cache: _cache[k] = couvre(charge(path), fond, contenir)
    return _cache[k]

def couvre(im, fond=None, contenir=False):
    """Ramène une image à 1920 x 1080 : recadrage centré (cover) ou contenu sur fond uni."""
    if im.size == (W, H): return im
    r = max(W / im.width, H / im.height) if not contenir else min(W / im.width, H / im.height)
    im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    c = Image.new("RGBA", (W, H), fond or (0, 0, 0, 255))
    c.alpha_composite(im2.convert("RGBA"), ((W - im2.width) // 2, (H - im2.height) // 2))
    return c

def degrade(haut, bas):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(haut)[None, None, :] * (1 - a) + np.array(bas)[None, None, :] * a).repeat(W, 1)
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

FONDS = {"doux": ((253, 233, 220), (223, 232, 244)), "nuit": ((19, 35, 63), (36, 62, 104)), "sombre": ((12, 12, 12), (12, 12, 12))}

def ease(u, kind="out"):
    u = min(1.0, max(0.0, u))
    if kind == "out": return 1 - (1 - u) ** 3
    if kind == "back": c = 1.5; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    if kind == "inout": return 3 * u * u - 2 * u ** 3
    return u

def alpha_mul(im, a):
    if a >= 0.999: return im
    r, g, b, al = im.split()
    al = al.point(lambda v: int(v * a))
    return Image.merge("RGBA", (r, g, b, al))

def opacite(c, t, d):
    fi, fo = c.get("fi", 0.35), c.get("fo", 0.3)
    t0, t1 = c.get("t0", 0.0), c.get("t1")
    if t < t0: return 0.0
    a = 1.0 if fi <= 0 else min(1.0, (t - t0) / fi)
    if t1 is not None:
        if t >= t1 + fo: return 0.0
        if t > t1: a = min(a, 1 - (t - t1) / fo)
    return a

def rendre_monde(spec, t, d):
    """Fond + sprites, avant caméra."""
    f = spec["fond"]
    if f["type"] == "image": f = {**f, "type": "etapes", "etapes": [[0.0, f["path"]]]}
    if f["type"] == "etapes":   # suite d'images plein cadre qui se remplacent en fondu
        base = None
        for k, (t0, path) in enumerate(f["etapes"]):
            if t < t0 and base is not None: break
            im = couvre_path(path, contenir=f.get("contenir", False), fond=tuple(f.get("couleur", (0, 0, 0))) + (255,))
            if base is None: base = im.copy(); continue
            a = min(1.0, (t - t0) / 0.3)
            base = Image.blend(base, im, a) if a < 1 else im.copy()
    else:
        k = ("degrade", f["nom"])
        if k not in _cache: _cache[k] = degrade(*FONDS[f["nom"]])
        base = _cache[k].copy()
    for s in spec.get("sprites", []):
        a = opacite(s, t, d)
        if a <= 0: continue
        im = charge(s["path"])
        h = s["h"]; w = round(im.width * h / im.height)
        key = (s["path"], h)
        if key not in _cache: _cache[key] = im.resize((w, h), Image.LANCZOS)
        im = _cache[key]
        u = ease((t - s.get("t0", 0)) / s.get("mt", 0.8), s.get("ease", "back"))
        x = s["x"] + s.get("dx", 0) * (1 - u); y = s["y"] + s.get("dy", 0) * (1 - u)
        y += s.get("bob", 6) * math.sin(2 * math.pi * t / 3.2)
        base.alpha_composite(alpha_mul(im, a), (round(x), round(y)))
    return base

def camera(im, spec, t, d):
    c = spec.get("cam", {})
    z0, z1 = c.get("z0", 1.0), c.get("z1", 1.035)
    u = ease(t / max(d, 0.01), "inout") if c.get("ease") else t / max(d, 0.01)
    z = z0 + (z1 - z0) * u
    cx = c.get("cx0", c.get("cx", 0.5)) + (c.get("cx1", c.get("cx", 0.5)) - c.get("cx0", c.get("cx", 0.5))) * u
    cy = c.get("cy0", c.get("cy", 0.5)) + (c.get("cy1", c.get("cy", 0.5)) - c.get("cy0", c.get("cy", 0.5))) * u
    if abs(z - 1) < 1e-4: return im
    w, h = W / z, H / z
    x0 = min(max(cx * W - w / 2, 0), W - w); y0 = min(max(cy * H - h / 2, 0), H - h)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))

def surimpressions(im, spec, t, d):
    for c in spec.get("calques", []):
        a = opacite(c, t, d)
        if a <= 0: continue
        ov = charge(c["path"])
        u = ease((t - c.get("t0", 0)) / 0.45)
        if c.get("pop"):
            s = 1 + 0.6 * (1 - ease((t - c["t0"]) / 0.35, "back"))
            if s > 1.001:
                cx, cy = c["pop"]
                ov = ov.resize((round(W * s), round(H * s)), Image.BILINEAR)
                tmp = Image.new("RGBA", (W, H)); tmp.alpha_composite(ov, (0, 0), (round(cx * s - cx), round(cy * s - cy)))
                ov = tmp
            im.alpha_composite(alpha_mul(ov, a), (0, 0))
        else:
            dy = round(c.get("monte", 24) * (1 - u))
            if dy:
                tmp = Image.new("RGBA", (W, H)); tmp.alpha_composite(ov, (0, dy), (0, 0, W, H - dy)); ov = tmp
            im.alpha_composite(alpha_mul(ov, a), (0, 0))
    return im

def lire_video(seg, n):
    """Extrait vidéo : [début, fin] de la source accéléré pour durer n images (moins la « tenue » finale, où la
    dernière image reste à l'écran), recadré, en 1920 x 1080 (« contenir » : toute la largeur, bandes sombres).
    Générateur : une image à la fois (un extrait entier en mémoire dépasserait plusieurs Go)."""
    src, a, b = seg["src"], seg["a"], seg["b"]
    x, y, w, h = seg["crop"]
    m = max(1, n - round(seg.get("tenue", 0) * FPS))
    vitesse = (b - a) / (m / FPS)
    cadre = (f"scale={W}:-2:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x0c0c0c" if seg.get("contenir")
             else f"scale={W}:{H}:flags=lanczos")
    vf = f"setpts=PTS/{vitesse:.4f},fps={FPS},crop={w}:{h}:{x}:{y},{cadre},format=rgb24"
    p = subprocess.Popen(FF + ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", src, "-vf", vf, "-frames:v", str(m), "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    der = None
    for k in range(n):
        if k < m:
            buf = p.stdout.read(W * H * 3)
            if len(buf) == W * H * 3: der = buf
        yield der
    p.stdout.close(); p.wait()

def images_video(spec, d):
    segs = spec["fond"]["segs"]
    for k, sg in enumerate(segs):
        fin = segs[k + 1]["t0"] if k + 1 < len(segs) else d
        n = round(fin * FPS) - round(sg["t0"] * FPS)
        if "jeu" in sg: sg = {**sg, "tenue": max(0.0, fin - sg["t0"] - sg["jeu"])}
        yield from lire_video(sg, n)

def rendre(i):
    spec = P["plans"][i]
    d = spec["d"] + (X if i + 1 < len(P["plans"]) else 0)
    N = round(d * FPS)
    enc = subprocess.Popen(FF + ["-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"{SORTIE}/c{i:03d}.mp4"],
                           stdin=subprocess.PIPE)
    video = images_video(spec, d) if spec["fond"]["type"] == "video" else None
    der = None
    for f in range(N):
        t = f / FPS
        if video is not None:
            buf = next(video, None) or der; der = buf
            im = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
        else:
            im = camera(rendre_monde(spec, t, d), spec, t, d)
        im = surimpressions(im, spec, t, d)
        enc.stdin.write(im.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait()
    print(f"plan {i:3d} : {d:5.1f} s", flush=True)

for a in sys.argv[2:]:
    rendre(int(a))
