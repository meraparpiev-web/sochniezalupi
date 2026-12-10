#!/usr/bin/env python3
"""Ролл-ап v3: база v2 (тёмный) + живые узбекские мотивы:
- фон: звёзды-хатам тон в тон, как тиснение;
- полоса иката со ступенчатыми краями и «поплывшей» краской (эффект ткани)."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gen_v2 import logo, qr, icons, text, W, H, SANS, HANDLE

OUT = pathlib.Path(__file__).parent
NAVY1, NAVY2 = "#2a2b6e", "#1d1e52"
RED, OCHRE, TURQ, CREAM, INK = "#b3262f", "#e0a52b", "#1f8a8c", "#f3ead6", "#23245c"


def khatam_pattern(pid, s, fill, stroke):
    """Звезда-крест: 8-конечная звезда в каждой клетке, кресты складываются между ними."""
    c = s / 2; r = s * 0.36
    sq = lambda a0: " ".join(f"{c + r*math.cos(math.radians(a0+90*i)):.2f},{c + r*math.sin(math.radians(a0+90*i)):.2f}" for i in range(4))
    return (f'<pattern id="{pid}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">'
            f'<polygon points="{sq(0)}" fill="{fill}"/><polygon points="{sq(45)}" fill="{fill}"/>'
            f'<polygon points="{sq(0)}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
            f'<polygon points="{sq(45)}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
            f'<circle cx="{c}" cy="{c}" r="{s*0.09:.2f}" fill="none" stroke="{stroke}" stroke-width="1.2"/></pattern>')


def stepped_diamond(cx, cy, w, h, steps):
    """Ромб со ступенчатыми краями — так выглядит рисунок иката, связанный пучками нитей."""
    pts = []
    for i in range(steps + 1):          # правая верхняя четверть, сверху вниз
        y = cy - h/2 + h/2 * i/steps
        x = cx + w/2 * i/steps
        pts += [(x, y), (x, y + h/2/steps)] if i < steps else [(x, y)]
    right = pts
    lower_right = [(x, 2*cy - y) for x, y in reversed(right)]
    half = right + lower_right
    left = [(2*cx - x, y) for x, y in reversed(half)]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in half + left)


def ikat_band(y0, hgt):
    out = [f'<rect x="0" y="{y0}" width="{W}" height="{hgt}" fill="{CREAM}"/>']
    g = ['<g filter="url(#bleed)">']
    cols = 5; cw = W / cols
    palette = [(RED, OCHRE, INK), (TURQ, CREAM, RED), (INK, OCHRE, TURQ)]
    for k in range(-1, cols + 1):
        cx = cw/2 + k*cw
        a, b2, dot = palette[k % 3]
        cy = y0 + hgt/2
        # основной ромб и вписанные
        g.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.98, hgt*1.02, 7)}" fill="{a}"/>')
        g.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.62, hgt*0.64, 5)}" fill="{b2}"/>')
        g.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.28, hgt*0.3, 3)}" fill="{dot}"/>')
        # «гребешки» между ромбами
        ex = cx + cw/2
        g.append(f'<polygon points="{stepped_diamond(ex, y0, cw*0.36, hgt*0.55, 3)}" fill="{INK}"/>')
        g.append(f'<polygon points="{stepped_diamond(ex, y0+hgt, cw*0.36, hgt*0.55, 3)}" fill="{INK}"/>')
    g.append('</g>')
    out += g
    # фактура нитей основы
    out.append(f'<rect x="0" y="{y0}" width="{W}" height="{hgt}" fill="url(#threads)" opacity=".12"/>')
    out.append(f'<rect x="0" y="{y0}" width="{W}" height="6" fill="{OCHRE}"/>')
    out.append(f'<rect x="0" y="{y0+hgt-6}" width="{W}" height="6" fill="{OCHRE}"/>')
    return f'<g clip-path="url(#bandclip)">' + "\n".join(out) + '</g>'


def build():
    M = 75
    BAND_Y, BAND_H, FOOT_Y = 1250, 240, 1490
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY1}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>'
            + khatam_pattern("kh", 106, "#30327a", "#383a86")
            + '<linearGradient id="fadeg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
              '<stop offset=".45" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="fade"><rect width="{W}" height="{BAND_Y}" fill="url(#fadeg)"/></mask>'
            '<filter id="bleed" x="-5%" y="-10%" width="110%" height="120%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.22 0.012" numOctaves="2" seed="7" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="A" yChannelSelector="G"/></filter>'
            '<pattern id="threads" width="4" height="10" patternUnits="userSpaceOnUse"><rect width="1.4" height="10" fill="#000"/></pattern>'
            f'<clipPath id="bandclip"><rect y="{BAND_Y}" width="{W}" height="{BAND_H}"/></clipPath>')
    b = [f'<defs>{defs}</defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{BAND_Y}" fill="url(#kh)" mask="url(#fade)"/>',
         logo(M, 140, 600, "#ffffff", "#c9ccdc"),
         f'<rect x="{M}" y="610" width="{W-2*M}" height="2" fill="{OCHRE}" opacity=".7"/>',
         text(M, 740, ["O‘zbekiston hududidagi", "mehmonxona faoliyati", "haqida to‘liq ma’lumot"], 56, 700, "#ffffff", 70),
         text(M, 1000, ["Всё об отельном бизнесе", "в Узбекистане"], 44, 500, "#d3d5ee", 58),
         text(M, 1160, ["All about hotel business in Uzbekistan"], 31, 400, "#9da1cf", 40),
         ikat_band(BAND_Y, BAND_H),
         f'<rect y="{FOOT_Y}" width="{W}" height="{H-FOOT_Y}" fill="#ffffff"/>',
         qr(M + 14, FOOT_Y + 90, 210, NAVY1, "#ffffff"),
         text(345, FOOT_Y + 145, ["Мы в соцсетях · Biz ijtimoiy tarmoqlarda"], 24, 500, "#6e7196", 30),
         f'<text x="343" y="{FOOT_Y+220}" font-family="{SANS}" font-size="56" font-weight="700" fill="{NAVY1}">@{HANDLE}</text>',
         icons(345, FOOT_Y + 285, 26, NAVY1, "#ffffff")]
    (OUT / "v3_ikat.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n' + "\n".join(b) + "\n</svg>\n")


build()
print("ok v3")
