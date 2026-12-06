"""Vytvoří 3D tisknutelnou kartičku hry Noční čtvrtmíle (STL + 3MF).
Spuštění: pip install trimesh shapely manifold3d mapbox-earcut segno matplotlib && python3 karta3d.py"""
import segno, trimesh, numpy as np
import manifold3d as mf
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

URL = "https://kamen006.github.io/nocni-ctrvrmile/"
W, H, R = 76.0, 46.0, 3.5      # rozměr karty v mm
BASE = 1.4                      # tloušťka podložky
RAISE = 0.8                     # výška vystouplých prvků
BOLD = FontProperties(fname="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
MONO = FontProperties(fname="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")

def text(s, font, height, x, y, maxw=None):
    """Text jako shapely plocha: výška velkých písmen = height mm, levý dolní roh v (x, y)."""
    tp = TextPath((0, 0), s, size=10, prop=font)
    geom = Polygon()
    for ring in tp.to_polygons():
        if len(ring) >= 3:
            geom = geom.symmetric_difference(Polygon(ring).buffer(0))
    cap = TextPath((0, 0), "H", size=10, prop=font).get_extents().height
    k = height / cap
    g = affinity.scale(geom, k, k, origin=(0, 0))
    if maxw and g.bounds[2] - g.bounds[0] > maxw:
        f = maxw / (g.bounds[2] - g.bounds[0]); g = affinity.scale(g, f, f, origin=(0, 0))
    b = g.bounds
    return affinity.translate(g, x - b[0], y)

def ext(geom, z0, h):
    """Vytlačí 2D plochu (i s dírami) do výšky h od z0 pomocí knihovny manifold."""
    parts = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    rings = []
    for p in parts:
        if p.area < 1e-4: continue
        rings.append(np.array(p.exterior.coords[:-1]))
        rings += [np.array(i.coords[:-1]) for i in p.interiors]
    cs = mf.CrossSection(rings, mf.FillRule.EvenOdd)
    return mf.Manifold.extrude(cs, h).translate((0, 0, z0))

def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts))

base2d = box(R, R, W - R, H - R).buffer(R, quad_segs=16)
hole = Point(5.5, H - 5.5).buffer(2.0, quad_segs=24)          # otvor na klíčenku
base2d = base2d.difference(hole)

# QR kód vpravo nahoře
qr = segno.make(URL, error="l", micro=False)
mat = np.array(qr.matrix, dtype=bool); n = mat.shape[0]
QS = 29.0; mod = QS / n; qx, qy = W - 4.0 - QS, H - 4.0 - QS
cells = [box(qx + c * mod, qy + (n - 1 - r) * mod, qx + (c + 1) * mod, qy + (n - r) * mod)
         for r in range(n) for c in range(n) if mat[r, c]]
qr2d = unary_union(cells).buffer(0.03, join_style="mitre")  # spojí moduly dotýkající se rohem

frame = box(1.6, 1.6, W - 1.6, H - 1.6).buffer(1.9).difference(box(1.6, 1.6, W - 1.6, H - 1.6).buffer(1.0)) \
        .intersection(base2d)
lw = qx - 4 - 10.5
title = unary_union([text("NOČNÍ", BOLD, 5.6, 10.5, H - 11.0, lw),
                     text("ČTVRTMÍLE", BOLD, 5.6, 4.5, H - 20.5, qx - 8.0)])
lights = unary_union([Point(6.5 + 3.6 * i, 17.2).buffer(1.2, quad_segs=12) for i in range(4)])  # startovní semafor
url = text("kamen006.github.io/nocni-ctrvrmile", MONO, 2.6, 4.5, 4.6, W - 9.0)
sub = text("3D DRAG RACING", BOLD, 2.4, 4.5, 10.0, qx - 8.5)
top2d = unary_union([frame, title, lights, qr2d, url, sub]).intersection(base2d.buffer(-0.01))

mb = ext(base2d, 0, BASE)
mt = ext(top2d, BASE - 0.01, RAISE + 0.01)
whole = tm(mb + mt); base = tm(mb); top = tm(mt)
whole.export("karta-nocni-ctvrtmile.stl")
base.export("karta-podlozka.stl"); top.export("karta-napisy.stl")
sc = trimesh.Scene(); sc.add_geometry(base, node_name="podlozka"); sc.add_geometry(top, node_name="napisy")
sc.export("karta-nocni-ctvrtmile.3mf")
print("QR", n, "modulů, modul", round(mod, 2), "mm; rozměr", whole.extents.round(2), "watertight", whole.is_watertight)
