# Cartes de la vidéo (Natural Earth, domaine public) : rendu Pillow en PNG, les textes sont posés par anim.typ.
# Usage : python cartes.py geo/ne_10m.geojson geo/ne_50m.geojson <dossier de sortie>
import sys, json, math
from PIL import Image, ImageDraw
SS = 3   # suréchantillonnage (anticrénelage)
MER, TERRE, TRAIT = (223, 232, 244), (236, 234, 228), (200, 197, 190)
NEUTRE, ORANGE, BLEU = (205, 202, 195), (235, 104, 52), (42, 120, 214)

def polys(geo):
    g = geo["geometry"]
    return g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]

def charge(p):
    return {f["properties"]["ADM0_A3"]: polys(f) for f in json.load(open(p, encoding="utf-8"))["features"]}

def rendu(pays, boite, taille, couleurs, sortie, mer=MER, terre=TERRE, decale=None, contour=True):
    """boite = (lon0, lon1, lat0, lat1) ; couleurs : {code: couleur} (les autres en `terre`) ;
    decale(ring) -> décalage de longitude à appliquer à l'anneau (carte centrée sur le Pacifique)."""
    W, H = taille[0] * SS, taille[1] * SS
    lon0, lon1, lat0, lat1 = boite
    k = math.cos(math.radians((lat0 + lat1) / 2)) if decale is None else 1.0
    def xy(lon, lat): return ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    im = Image.new("RGB", (W, H), mer); d = ImageDraw.Draw(im)
    ordre = [c for c in pays if c not in couleurs] + [c for c in pays if c in couleurs]
    for code in ordre:
        coul = couleurs.get(code, terre)
        for poly in pays[code]:
            ring = poly[0]
            dx = decale(ring) if decale else 0
            lons = [p[0] + dx for p in ring]; lats = [p[1] for p in ring]
            if max(lons) < lon0 or min(lons) > lon1 or max(lats) < lat0 or min(lats) > lat1: continue
            pts = [xy(a, b) for a, b in zip(lons, lats)]
            if len(pts) < 3: continue
            d.polygon(pts, fill=coul, outline=TRAIT if contour else None, width=SS)
            for trou in poly[1:]:
                d.polygon([xy(p[0] + dx, p[1]) for p in trou], fill=mer)
    im = im.resize(taille, Image.LANCZOS); im.save(sortie)
    return k

if __name__ == "__main__":
    P10, P50 = charge(sys.argv[1]), charge(sys.argv[2]); out = sys.argv[3]
    # France métropolitaine : boîte au rapport largeur/hauteur fidèle (cos de la latitude moyenne)
    def boite_fidele(lon_c, lat_c, h_deg, ratio):
        k = math.cos(math.radians(lat_c)); w_deg = h_deg * ratio / k
        return (lon_c - w_deg / 2, lon_c + w_deg / 2, lat_c - h_deg / 2, lat_c + h_deg / 2)
    # on ne garde de la France que les polygones de la métropole (les DOM sont dans les médaillons)
    def filtre(code, b):
        return {**P10, code: [p for p in P10[code] if b[0] - 1 <= p[0][0][0] <= b[1] + 1 and b[2] - 1 <= p[0][0][1] <= b[3] + 1]}
    vues = {
        "metropole": (boite_fidele(2.6, 46.4, 11.0, 1.0), (1100, 1100)),
        "reunion": (boite_fidele(55.53, -21.12, 0.9, 1.6), (640, 400)),
        "guyane": (boite_fidele(-53.1, 4.0, 4.6, 1.6), (640, 400)),
        "caledonie": (boite_fidele(165.6, -21.3, 3.4, 1.6), (640, 400)),
    }
    for nom, (b, t) in vues.items():
        code = "NCL" if nom == "caledonie" else "FRA"
        pays = filtre(code, b)
        base = BLEU if code == "NCL" else NEUTRE
        rendu(pays, b, t, {code: base}, f"{out}/carte-{nom}-0.png")
        if code == "FRA": rendu(pays, b, t, {code: ORANGE}, f"{out}/carte-{nom}-1.png")
    # Monde centré sur le Pacifique (longitudes de -20 à 340), équirectangulaire
    decale = lambda ring: 360 if sum(p[0] for p in ring) / len(ring) < -20 else 0
    bm = (-20, 340, -58, 78)
    rendu(P50, bm, (1800, 680), {"NCL": ORANGE}, f"{out}/carte-monde-0.png", decale=decale, contour=False)
    rendu(P50, bm, (1800, 680), {"NCL": ORANGE, "FRA": BLEU}, f"{out}/carte-monde-1.png", decale=decale, contour=False)
    # positions utiles pour placer les étiquettes (fraction de la largeur / hauteur)
    def frac(lon, lat): return round((lon - bm[0]) / (bm[1] - bm[0]), 4), round((bm[3] - lat) / (bm[3] - bm[2]), 4)
    print("Nouméa", frac(166.45, -22.27), "Paris", frac(2.35, 48.86), "Réunion", frac(55.5, -21.1), "Guyane", frac(-53 + 360, 4))
    R = 6371; a1, b1, a2, b2 = map(math.radians, (166.45, -22.27, 2.35, 48.86))
    dist = 2 * R * math.asin(math.sqrt(math.sin((b2 - b1) / 2) ** 2 + math.cos(b1) * math.cos(b2) * math.sin((a2 - a1) / 2) ** 2))
    print("Nouméa-Paris", round(dist), "km")
