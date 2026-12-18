#!/usr/bin/env python3
"""
build_europe_map.py - one-off helper that turns open map data into the small
tools/europe_map.json used by the "journey" card in make_readme_assets.py.

You only need to run this if you want a different crop, dot spacing or set of
places. It needs shapely (pip install shapely) and a GeoJSON-like list of
countries extracted from the world-atlas npm package (Natural Earth, public
domain):

    npm install world-atlas topojson-client
    node -e 'const t=require("topojson-client"),w=require("world-atlas/countries-50m.json");
             const f=t.feature(w,w.objects.countries).features.map(f=>({id:String(f.id),name:f.properties.name,geometry:f.geometry}));
             require("fs").writeFileSync("europe.json",JSON.stringify(f))'
    python3 tools/build_europe_map.py europe.json
"""
import json
import math
import pathlib
import sys

import numpy as np
from shapely.geometry import Point, box, shape
from shapely.ops import transform, unary_union  # noqa: F401
from shapely.prepared import prep

LON0, LAT0 = 9.0, 46.5          # centre of the Lambert azimuthal equal-area projection
W, H = 700, 460                  # size of the map area in the card, in SVG units
VIEW = dict(west=(-10.8, 41.0), east=(29.5, 45.0), south=(8.0, 35.4), north=(8.0, 57.2))
STEP = 7.0                       # dot spacing
HIGHLIGHT = {"070": "ba", "724": "es", "756": "ch"}
CITIES = {
    "tuzla": (18.6735, 44.5384),
    "sarajevo": (18.4131, 43.8563),
    "barcelona": (2.1734, 41.3851),
    "zurich": (8.5417, 47.3769),
}


def laea(lon, lat):
    lam, phi = np.radians(np.asarray(lon, float) - LON0), np.radians(np.asarray(lat, float))
    phi0 = math.radians(LAT0)
    k = np.sqrt(2 / (1 + math.sin(phi0) * np.sin(phi) + math.cos(phi0) * np.cos(phi) * np.cos(lam)))
    return k * np.cos(phi) * np.sin(lam), k * (math.cos(phi0) * np.sin(phi) - math.sin(phi0) * np.cos(phi) * np.cos(lam))


def main(src):
    feats = json.loads(pathlib.Path(src).read_text())
    x_w, _ = laea(*VIEW["west"]); x_e, _ = laea(*VIEW["east"])
    _, y_s = laea(*VIEW["south"]); _, y_n = laea(*VIEW["north"])
    s = min(W / (x_e - x_w), H / (y_n - y_s))
    ox = W / 2 - s * (x_w + x_e) / 2
    oy = H / 2 + s * (y_s + y_n) / 2

    def to_screen(lon, lat, z=None):
        x, y = laea(lon, lat)
        return ox + s * x, oy - s * y

    clip = box(-45, 20, 75, 78)
    screen = box(-40, -40, W + 40, H + 40)
    groups = {"land": [], "ba": [], "es": [], "ch": []}
    for f in feats:
        g = shape(f["geometry"]).buffer(0).intersection(clip)
        if g.is_empty:
            continue
        p = transform(to_screen, g).buffer(0).intersection(screen)
        if not p.is_empty:
            groups[HIGHLIGHT.get(f["id"], "land")].append(p)
    geoms = {k: unary_union(v) for k, v in groups.items()}
    prepared = {k: prep(g) for k, g in geoms.items()}

    dots = {k: [] for k in geoms}
    row = 0
    y = STEP / 2
    while y < H:
        x = STEP / 2 + (STEP / 2 if row % 2 else 0)
        while x < W:
            pt = Point(x, y)
            for k in ("ba", "es", "ch", "land"):
                if prepared[k].contains(pt):
                    edge = min(x, W - x, y, H - y)
                    tier = 0 if edge > 64 else 1 if edge > 30 else 2
                    dots[k].append([round(x, 1), round(y, 1), tier])
                    break
            x += STEP
        y += STEP * 0.866
        row += 1

    def outline(g):
        g = g.simplify(0.5)
        polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
        d = []
        for p in polys:
            if p.area < 6:
                continue
            c = list(p.exterior.coords)
            d.append("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in c[:-1]) + "Z")
        return " ".join(d)

    out = {
        "w": W, "h": H, "step": STEP,
        "dots": dots,
        "outline": {k: outline(geoms[k]) for k in ("ba", "es", "ch")},
        "cities": {k: [round(float(v), 1) for v in to_screen(*c)] for k, c in CITIES.items()},
        "source": "Natural Earth 1:50m via the world-atlas npm package (public domain)",
    }
    dst = pathlib.Path(__file__).resolve().parent / "europe_map.json"
    dst.write_text(json.dumps(out, separators=(",", ":")))
    print("wrote", dst, {k: len(v) for k, v in dots.items()}, out["cities"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "europe.json")
