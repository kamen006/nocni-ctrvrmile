"""Velká verze bez QR kódu: vytvoří 3D tisknutelnou kartičku hry Noční čtvrtmíle (STL + 3MF).
Spuštění: pip install trimesh shapely manifold3d mapbox-earcut segno matplotlib && python3 karta3d.py"""
import segno, trimesh, numpy as np
import manifold3d as mf
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

URL = "https://kamen006.github.io/nocni-ctrvrmile/"
W, H, R = 100.0, 60.0, 4.0     # rozměr karty v mm
BASE = 2.0                      # tloušťka podložky
RAISE = 1.0                     # výška vystouplých prvků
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
base2d = base2d.difference(Point(7.0, H - 7.0).buffer(2.6, quad_segs=24))     # otvor na klíčenku
frame = box(2, 2, W - 2, H - 2).buffer(2.2).difference(box(2, 2, W - 2, H - 2).buffer(1.0)).intersection(base2d)
inner = W - 12.0
title = unary_union([text("NOČNÍ", BOLD, 9.0, 14.0, 44.5, inner - 8),
                     text("ČTVRTMÍLE", BOLD, 9.0, 6.0, 31.0, inner)])
sub = text("3D DRAG RACING", BOLD, 3.6, 6.0, 23.5)
sx = sub.bounds[2] + 4.0
lights = unary_union([Point(sx + 2.2 + 5.0 * i, 25.3).buffer(1.9, quad_segs=16) for i in range(4)])  # startovní semafor
line = box(6.0, 19.6, W - 6.0, 20.4)
url = unary_union([text("kamen006.github.io/", BOLD, 4.6, 6.0, 12.4, inner),
                   text("nocni-ctrvrmile", BOLD, 4.6, 6.0, 5.2, inner)])
top2d = unary_union([frame, title, sub, lights, line, url]).intersection(base2d.buffer(-0.01))

mb = ext(base2d, 0, BASE)
mt = ext(top2d, BASE - 0.01, RAISE + 0.01)
whole = tm(mb + mt); base = tm(mb); top = tm(mt)
whole.export("karta-velka.stl"); base.export("karta-velka-podlozka.stl"); top.export("karta-velka-napisy.stl")
sc = trimesh.Scene(); sc.add_geometry(base, node_name="podlozka"); sc.add_geometry(top, node_name="napisy")
sc.export("karta-velka.3mf")
print("rozměr", whole.extents.round(2), "watertight", whole.is_watertight, "bounds napisy", [round(v,1) for v in top2d.bounds])
