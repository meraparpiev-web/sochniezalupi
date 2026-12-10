"""Векторизует logo_original.png (2 цвета) -> logo_paths.py с контурами."""
import numpy as np, potrace
from PIL import Image
S = 3
im = Image.open('logo_original.png').convert('RGBA')
w, h = im.size
big = np.array(im.resize((w*S, h*S), Image.LANCZOS)).astype(int)
a = big[..., 3] > 128
lum = big[..., :3].mean(axis=2)
masks = {'navy': a & (lum < 140), 'ribbon': a & (lum >= 140)}

def to_d(mask):
    bm = potrace.Bitmap(~mask)
    pl = bm.trace(turdsize=8, alphamax=1.0, opticurve=True, opttolerance=0.2)
    d = []
    f = lambda p: f"{p.x/S:.2f},{p.y/S:.2f}"
    for c in pl:
        d.append("M" + f(c.start_point))
        for s in c.segments:
            d.append(("L" + f(s.c) + " L" + f(s.end_point)) if s.is_corner else
                     ("C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point)))
        d.append("Z")
    return "".join(d)

with open('logo_paths.py', 'w') as o:
    o.write(f"W, H = {w}, {h}\n")
    for k, m in masks.items():
        o.write(f"{k.upper()} = {to_d(m)!r}\n")
print("done", w, h)
