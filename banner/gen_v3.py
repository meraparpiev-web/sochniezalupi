#!/usr/bin/env python3
"""Ролл-ап v3: спокойная база + живые узбекские мотивы.
- фон: звёзды-хатам тон в тон, как тиснение;
- полоса иката со ступенчатыми краями и «поплывшей» краской (эффект ткани);
- слоган по девизу с hoteliers.uz, кого объединяет ассоциация, её проекты."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_v2
from gen_v2 import logo, qr, text, W, H, SANS

OUT = pathlib.Path(__file__).parent
NAVY1, NAVY2 = "#2a2b6e", "#1d1e52"
RED, OCHRE, TURQ, CREAM, INK = "#b3262f", "#e0a52b", "#1f8a8c", "#f3ead6", "#23245c"
SITE, TG = "hoteliers.uz", "hoteliers_uz"
gen_v2.QR_URL = "https://www.hoteliers.uz"

# Слоган: сокращение девиза с главной hoteliers.uz
# («Действуя сообща … мы будем гораздо более эффективны, чем поодиночке»)
SLOGAN_UZ = ["Birgalikda —", "samaraliroq"]
SLOGAN_RU = "Вместе — эффективнее"
SLOGAN_EN = "Together we achieve more"

# «Ассоциация объединяет» — с главной сайта
UNITES = [("hotel", "Mehmonxonalar", "Отели и гостиницы", "Hotels"),
          ("supply", "Yetkazib beruvchilar", "Поставщики HoReCa", "Suppliers"),
          ("edu", "Ta’lim muassasalari", "Учебные заведения", "Education")]
PROJECTS = ["Hotel Business Forum", "National Hospitality Award", "HoReCa Expo", "Upgrade School"]


def star8(cx, cy, r, fill):
    pts = []
    for i in range(16):
        a = math.radians(-90 + i * 22.5)
        rr = r if i % 2 == 0 else r * 0.55
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def khatam_pattern(pid, s, fill, stroke):
    c = s / 2; r = s * 0.36
    sq = lambda a0: " ".join(f"{c + r*math.cos(math.radians(a0+90*i)):.2f},{c + r*math.sin(math.radians(a0+90*i)):.2f}" for i in range(4))
    return (f'<pattern id="{pid}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">'
            f'<polygon points="{sq(0)}" fill="{fill}"/><polygon points="{sq(45)}" fill="{fill}"/>'
            f'<polygon points="{sq(0)}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
            f'<polygon points="{sq(45)}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
            f'<circle cx="{c}" cy="{c}" r="{s*0.09:.2f}" fill="none" stroke="{stroke}" stroke-width="1.2"/></pattern>')


def stepped_diamond(cx, cy, w, h, steps):
    """Ромб со ступенчатыми краями — так выглядит рисунок иката, связанный пучками нитей."""
    right = []
    for i in range(steps + 1):
        y = cy - h/2 + h/2 * i/steps
        x = cx + w/2 * i/steps
        right += [(x, y), (x, y + h/2/steps)] if i < steps else [(x, y)]
    half = right + [(x, 2*cy - y) for x, y in reversed(right)]
    left = [(2*cx - x, y) for x, y in reversed(half)]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in half + left)


def ikat_band(y0, hgt, cid, cols=5, edge=6):
    out = [f'<clipPath id="{cid}"><rect y="{y0}" width="{W}" height="{hgt}"/></clipPath>',
           f'<g clip-path="url(#{cid})">',
           f'<rect x="0" y="{y0}" width="{W}" height="{hgt}" fill="{CREAM}"/>', '<g filter="url(#bleed)">']
    cw = W / cols
    palette = [(RED, OCHRE, INK), (TURQ, CREAM, RED), (INK, OCHRE, TURQ)]
    cy = y0 + hgt/2
    for k in range(-1, cols + 1):
        cx = cw/2 + k*cw
        a, b2, dot = palette[k % 3]
        out.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.98, hgt*1.02, 7)}" fill="{a}"/>')
        out.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.62, hgt*0.64, 5)}" fill="{b2}"/>')
        out.append(f'<polygon points="{stepped_diamond(cx, cy, cw*0.28, hgt*0.3, 3)}" fill="{dot}"/>')
        ex = cx + cw/2
        out.append(f'<polygon points="{stepped_diamond(ex, y0, cw*0.36, hgt*0.55, 3)}" fill="{INK}"/>')
        out.append(f'<polygon points="{stepped_diamond(ex, y0+hgt, cw*0.36, hgt*0.55, 3)}" fill="{INK}"/>')
    out.append('</g>')
    out.append(f'<rect x="0" y="{y0}" width="{W}" height="{hgt}" fill="url(#threads)" opacity=".12"/>')
    if edge:
        out.append(f'<rect x="0" y="{y0}" width="{W}" height="{edge}" fill="{OCHRE}"/>')
        out.append(f'<rect x="0" y="{y0+hgt-edge}" width="{W}" height="{edge}" fill="{OCHRE}"/>')
    out.append('</g>')
    return "\n".join(out)


SUZANI = {  # лепестки, сердцевина, контур/шов, внешнее кольцо
    "hotel":  (RED, OCHRE, INK, TURQ, 8),
    "supply": (TURQ, RED, INK, OCHRE, 6),
    "edu":    ("#3b3f96", OCHRE, RED, RED, 10),
}


def suzani(kind, cx, cy, r):
    """Вышитая розетка сюзане: атласные стежки в лепестках, тамбурный шов по контуру,
    узелки-«бусинки» по кругу. Лёгкая неровность — как у ручной вышивки."""
    petal, core, seam, ring, n = SUZANI[kind]
    o = [f'<g filter="url(#handmade)">',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#linen)" opacity=".5"/>',
         # внешнее кольцо тамбурным швом
         f'<circle cx="{cx}" cy="{cy}" r="{r*0.88:.1f}" fill="none" stroke="{ring}" stroke-width="{r*0.07:.1f}" '
         f'stroke-dasharray="{r*0.06:.1f} {r*0.05:.1f}" stroke-linecap="round"/>']
    # лепестки-капли
    r0, r1, wdt = r*0.22, r*0.74, r*0.24
    for i in range(n):
        a = 360 / n * i
        d = (f"M{cx},{cy-r0:.1f} C{cx+wdt:.1f},{cy-r0-wdt*0.6:.1f} {cx+wdt*0.9:.1f},{cy-r1+wdt*0.5:.1f} {cx},{cy-r1:.1f} "
             f"C{cx-wdt*0.9:.1f},{cy-r1+wdt*0.5:.1f} {cx-wdt:.1f},{cy-r0-wdt*0.6:.1f} {cx},{cy-r0:.1f} Z")
        rot = f'transform="rotate({a:.1f} {cx} {cy})"'
        o.append(f'<path d="{d}" {rot} fill="{petal}"/>')
        o.append(f'<path d="{d}" {rot} fill="url(#satin)" opacity=".35"/>')
        o.append(f'<path d="{d}" {rot} fill="none" stroke="{seam}" stroke-width="{r*0.035:.2f}" '
                 f'stroke-dasharray="{r*0.05:.1f} {r*0.035:.1f}" stroke-linecap="round"/>')
        # узелок между лепестками
        b_ = math.radians(a + 180 / n - 90)
        o.append(f'<circle cx="{cx + r*0.62*math.cos(b_):.1f}" cy="{cy + r*0.62*math.sin(b_):.1f}" r="{r*0.05:.1f}" fill="{seam}"/>')
    # сердцевина
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.24:.1f}" fill="{core}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.24:.1f}" fill="url(#satin)" opacity=".3"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.11:.1f}" fill="{seam}"/>')
    o.append('</g>')
    return "\n".join(o)


def tg_icon(cx, cy, r, col, knock):
    k = r / 24
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
            f'<path transform="translate({cx-24*k},{cy-24*k}) scale({k})" d="M9.5,23.2 L36.5,12.8 C37.8,12.3 38.9,13.1 38.5,15.1 L33.9,36.8 C33.6,38.3 32.6,38.7 31.3,38 L24.3,32.8 L20.9,36.1 C20.5,36.5 20.2,36.8 19.5,36.8 L20,29.6 L33.1,17.8 C33.7,17.3 33,17 32.2,17.5 L16,27.7 L9.1,25.5 C7.6,25 7.6,24 9.5,23.2 Z" fill="{knock}"/>')


def t(x, y, s, size, weight, fill, anchor="start", ls=0, style=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{ls}" fill="{fill}" {style}>{s}</text>')


def build():
    M = 75
    BAND_Y, BAND_H = 1215, 190
    FOOT_Y = BAND_Y + BAND_H
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY1}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>'
            + khatam_pattern("kh", 106, "#30327a", "#383a86")
            + '<linearGradient id="fadeg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
              '<stop offset=".5" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity=".15"/></linearGradient>'
            f'<mask id="fade"><rect width="{W}" height="{BAND_Y}" fill="url(#fadeg)"/></mask>'
            '<filter id="bleed" x="-5%" y="-10%" width="110%" height="120%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.22 0.012" numOctaves="2" seed="7" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="A" yChannelSelector="G"/></filter>'
            '<pattern id="threads" width="4" height="10" patternUnits="userSpaceOnUse"><rect width="1.4" height="10" fill="#000"/></pattern>'
            # атласный стежок: частые светлые/тёмные нити под углом
            '<pattern id="satin" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
            '<rect width="1" height="2.4" fill="#fff"/><rect x="1.4" width=".6" height="2.4" fill="#000" opacity=".5"/></pattern>'
            # льняная основа
            '<pattern id="linen" width="3" height="3" patternUnits="userSpaceOnUse">'
            '<rect width="3" height=".7" fill="#c9b994"/><rect width=".7" height="3" fill="#c9b994"/></pattern>'
            # неровность ручной работы
            '<filter id="handmade" x="-10%" y="-10%" width="120%" height="120%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="11" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" xChannelSelector="R" yChannelSelector="G"/></filter>')
    b = [f'<defs>{defs}</defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{BAND_Y}" fill="url(#kh)" mask="url(#fade)"/>',
         logo(M, 110, 500, "#ffffff", "#c9ccdc"),
         # слоган
         star8(M + 12, 520, 12, OCHRE),
         f'<rect x="{M+36}" y="519" width="{W-2*M-36}" height="2" fill="{OCHRE}" opacity=".6"/>',
         t(M, 640, SLOGAN_UZ[0], 96, 800, "#ffffff", ls=-1),
         t(M, 745, SLOGAN_UZ[1], 96, 800, OCHRE, ls=-1),
         t(M, 825, SLOGAN_RU, 46, 600, "#e3e4f6"),
         t(M, 880, SLOGAN_EN, 38, 400, "#a7abd6", style='font-style="italic"'),
         # кого объединяет ассоциация
         t(M, 975, "Birlashtiramiz · Объединяем · We unite", 22, 600, "#8e92c6", ls=2.5)]
    colw = (W - 2*M) / 3
    for i, (kind, uz, ru, en) in enumerate(UNITES):
        x = M + i*colw
        b.append(suzani(kind, x + 44, 1040, 44))
        b.append(t(x, 1122, uz, 21, 700, "#ffffff"))
        b.append(t(x, 1150, ru, 19, 400, "#d3d5ee"))
        b.append(t(x, 1175, en, 19, 400, "#8e92c6"))
    b.append(ikat_band(BAND_Y, BAND_H, "band1"))
    # низ
    b += [f'<rect y="{FOOT_Y}" width="{W}" height="{H-FOOT_Y}" fill="#ffffff"/>',
          t(W/2, FOOT_Y + 80, "Loyihalarimiz · Наши проекты · Our projects", 22, 600, "#8a8db0", "middle", 2.5)]
    rows = [PROJECTS[:2], PROJECTS[2:]]
    for r_i, row in enumerate(rows):
        y = FOOT_Y + 135 + r_i * 52
        sep = f'</tspan><tspan fill="{RED}" dx="16">✦</tspan><tspan dx="16">'
        b.append(t(W/2, y, '<tspan>' + sep.join(row) + '</tspan>', 27, 700, NAVY1, 'middle'))
    qy = FOOT_Y + 270
    b += [f'<rect x="{M}" y="{FOOT_Y+225}" width="{W-2*M}" height="1.5" fill="#dcdeea"/>',
          qr(M + 14, qy, 200, NAVY1, "#ffffff"),
          t(330, qy + 45, "Batafsil · Подробнее · Learn more", 22, 500, "#8a8db0"),
          t(328, qy + 118, SITE, 68, 800, NAVY1, ls=-1),
          tg_icon(352, qy + 172, 24, NAVY1, "#ffffff"),
          t(388, qy + 182, f"@{TG}", 32, 600, NAVY1)]
    # узкая полоска иката по низу — рамка у пола
    b.append(ikat_band(H - 70, 70, "band2", cols=9, edge=4))
    (OUT / "v3_ikat.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n' + "\n".join(b) + "\n</svg>\n")


build()
print("ok v3")
