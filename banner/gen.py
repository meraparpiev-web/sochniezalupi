#!/usr/bin/env python3
"""Генерирует 3 концепта ролл-апа (паучка) 85x200 см для Ассоциации отельеров Узбекистана.
Каждый концепт: отдельный векторный SVG 850x2000 (1 ед. = 1 мм)."""
import math, pathlib

OUT = pathlib.Path(__file__).parent
W, H = 850, 2000

UZ = ["O‘ZBEKISTON HUDUDIDAGI", "MEHMONXONA FAOLIYATI", "HAQIDA TO‘LIQ MA’LUMOT"]
RU = ["ВСЁ ОБ ОТЕЛЬНОМ", "БИЗНЕСЕ В УЗБЕКИСТАНЕ"]
EN = ["ALL ABOUT HOTEL", "BUSINESS IN UZBEKISTAN"]

SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
SERIF = "Caladea, 'Times New Roman', FreeSerif, serif"


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def logo(x, y, s, letters, swoosh, sub):
    """Знак AH: буквы, волна со звёздами. Перерисовка по фото: перед печатью
    заменить на оригинальный вектор логотипа."""
    g = [f'<g transform="translate({x},{y}) scale({s})">']
    g.append(f'<text x="0" y="150" font-family="{SERIF}" font-size="190" font-weight="700" fill="{letters}">A</text>')
    g.append(f'<text x="150" y="190" font-family="{SERIF}" font-size="190" font-weight="700" fill="{letters}">H</text>')
    g.append(f'<path d="M-10,150 C60,95 140,140 210,105 C255,82 290,60 320,40 C300,85 260,118 210,135 C140,160 70,135 -10,150 Z" fill="{swoosh}"/>')
    for i, (sx, sy) in enumerate([(80, 128), (115, 130), (150, 125), (185, 117), (218, 104)]):
        g.append(star(sx, sy, 11, letters if swoosh != letters else "#fff"))
    g.append(f'<text x="2" y="225" font-family="{SANS}" font-size="22" font-weight="600" fill="{sub}">Association of</text>')
    g.append(f'<text x="2" y="252" font-family="{SANS}" font-size="22" font-weight="600" fill="{sub}">Hoteliers of Uzbekistan</text>')
    g.append('</g>')
    return "\n".join(g)


def girih_pattern(pid, stroke, size=120, sw=2):
    """8-конечная звезда (хатам) — классический мотив узбекских изразцов."""
    c = size / 2
    r1, r2 = size * 0.42, size * 0.42
    sq1 = " ".join(f"{c + r1 * math.cos(math.radians(a)):.1f},{c + r1 * math.sin(math.radians(a)):.1f}" for a in (0, 90, 180, 270))
    sq2 = " ".join(f"{c + r2 * math.cos(math.radians(a)):.1f},{c + r2 * math.sin(math.radians(a)):.1f}" for a in (45, 135, 225, 315))
    return (f'<pattern id="{pid}" width="{size}" height="{size}" patternUnits="userSpaceOnUse">'
            f'<polygon points="{sq1}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<polygon points="{sq2}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<circle cx="{c}" cy="{c}" r="{size*0.12:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<path d="M0,0 L{size*0.08},{size*0.08} M{size},0 L{size-size*0.08},{size*0.08} M0,{size} L{size*0.08},{size-size*0.08} M{size},{size} L{size-size*0.08},{size-size*0.08}" stroke="{stroke}" stroke-width="{sw}"/>'
            '</pattern>')


def arch(x, y, w, h, stroke, sw=3, fill="none"):
    """Стрельчатая арка (пештак) — как на Регистане."""
    spring = y + w * 0.62
    return (f'<path d="M{x},{y+h} L{x},{spring} Q{x},{y+w*0.18} {x+w/2},{y} '
            f'Q{x+w},{y+w*0.18} {x+w},{spring} L{x+w},{y+h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def footer(y, ink, mute, line, qr_bg):
    s = [f'<line x1="70" y1="{y}" x2="{W-70}" y2="{y}" stroke="{line}" stroke-width="2"/>']
    # QR-заглушка — сюда вставить настоящий QR
    s.append(f'<rect x="70" y="{y+40}" width="170" height="170" rx="10" fill="{qr_bg}"/>')
    s.append(f'<rect x="70" y="{y+40}" width="170" height="170" rx="10" fill="none" stroke="{mute}" stroke-width="2" stroke-dasharray="8 6"/>')
    s.append(f'<text x="155" y="{y+132}" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="600" fill="{mute}">QR</text>')
    s.append(f'<text x="280" y="{y+100}" font-family="{SANS}" font-size="26" fill="{mute}">Наведите камеру · Skanerlang</text>')
    s.append(f'<text x="280" y="{y+160}" font-family="{SANS}" font-size="52" font-weight="700" fill="{ink}">@hoteliers_uz</text>')
    for i, lab in enumerate(["f", "ig", "tg"]):
        cx = 300 + i * 62
        s.append(f'<circle cx="{cx}" cy="{y+200}" r="22" fill="none" stroke="{ink}" stroke-width="2.5"/>')
        s.append(f'<text x="{cx}" y="{y+208}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="{ink}">{lab}</text>')
    return "\n".join(s)


def lines(x, y, rows, size, weight, fill, lh, anchor="start", ls=0):
    return "\n".join(
        f'<text x="{x}" y="{y + i*lh}" text-anchor="{anchor}" font-family="{SANS}" font-size="{size}" '
        f'font-weight="{weight}" letter-spacing="{ls}" fill="{fill}">{r}</text>' for i, r in enumerate(rows))


def svg(body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<defs>{defs}</defs>\n{body}\n</svg>\n')


# ---------- 1. «Ночь над Регистаном»: тёмно-синий + золото ----------
NAVY, GOLD, CREAM = "#141c4a", "#d8b46a", "#f4ecd8"
b = [f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
     f'<rect width="{W}" height="520" fill="url(#g1)" opacity=".55"/>',
     f'<rect y="440" width="{W}" height="120" fill="url(#fade1)"/>',
     logo(250, 150, 1.25, CREAM, GOLD, GOLD),
     f'<rect x="70" y="640" width="90" height="6" fill="{GOLD}"/>',
     lines(70, 730, UZ, 50, 800, CREAM, 64),
     lines(70, 960, RU, 50, 800, GOLD, 64),
     lines(70, 1115, EN, 34, 500, "#a9b0d6", 46, ls=2),
     # силуэт Регистана
     arch(85, 1270, 180, 360, GOLD, 4),
     arch(335, 1200, 180, 430, GOLD, 4),
     arch(585, 1270, 180, 360, GOLD, 4),
     arch(115, 1330, 120, 300, GOLD, 1.5),
     arch(365, 1260, 120, 370, GOLD, 1.5),
     arch(615, 1330, 120, 300, GOLD, 1.5),
     f'<path d="M335,1270 Q425,1150 515,1270" fill="none" stroke="{GOLD}" stroke-width="4"/>',
     f'<line x1="40" y1="1630" x2="{W-40}" y2="1630" stroke="{GOLD}" stroke-width="4"/>',
     footer(1690, CREAM, "#a9b0d6", "#2c3670", "#1d2660")]
defs1 = girih_pattern("g1", GOLD, 120, 1.6) + \
    f'<linearGradient id="fade1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY}" stop-opacity="0"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
(OUT / "concept1_night.svg").write_text(svg("\n".join(b), defs1))

# ---------- 2. «Икат»: светлый, акцентная полоса узбекского иката ----------
IV, INK, TERR, TURQ = "#f7f2e8", "#1a2350", "#c0472e", "#1b8c8a"


def ikat_band(x, w):
    out = []
    cols = [TERR, TURQ, INK, "#e2a93b"]
    for i in range(0, 16):
        cy = 60 + i * 125
        c = cols[i % 4]
        out.append(f'<path d="M{x+w/2},{cy-60} L{x+w-8},{cy} L{x+w/2},{cy+60} L{x+8},{cy} Z" fill="{c}"/>')
        out.append(f'<path d="M{x+w/2},{cy-30} L{x+w-40},{cy} L{x+w/2},{cy+30} L{x+40},{cy} Z" fill="{IV}"/>')
        out.append(f'<circle cx="{x+w/2}" cy="{cy}" r="9" fill="{c}"/>')
    return "\n".join(out)

b = [f'<rect width="{W}" height="{H}" fill="{IV}"/>',
     f'<rect x="{W-150}" width="150" height="{H}" fill="#efe6d4"/>',
     ikat_band(W - 150, 150),
     logo(70, 130, 1.15, INK, TERR, INK),
     f'<text x="70" y="620" font-family="{SANS}" font-size="28" font-weight="600" letter-spacing="6" fill="{TERR}">HOTEL INDUSTRY HUB</text>',
     lines(70, 720, ["O‘zbekiston", "hududidagi", "mehmonxona", "faoliyati haqida", "to‘liq ma’lumot"], 62, 800, INK, 74),
     f'<rect x="70" y="1100" width="120" height="6" fill="{TURQ}"/>',
     lines(70, 1190, ["Всё об отельном", "бизнесе в Узбекистане"], 44, 600, INK, 58),
     lines(70, 1340, ["All about hotel business", "in Uzbekistan"], 32, 400, "#6b6f86", 44),
     f'<g opacity=".9">{arch(70, 1450, 120, 170, TURQ, 3)}{arch(220, 1420, 140, 200, TERR, 3)}{arch(390, 1450, 120, 170, TURQ, 3)}</g>',
     footer(1680, INK, "#6b6f86", "#ddd3bf", "#ffffff").replace(f'x2="{W-70}"', f'x2="{W-190}"')]
(OUT / "concept2_ikat.svg").write_text(svg("\n".join(b)))

# ---------- 3. «Майолика»: бирюзовая самаркандская плитка ----------
T1, T2, G3, WH = "#0e6e72", "#0a4d57", "#e8c879", "#ffffff"
b = [f'<rect width="{W}" height="{H}" fill="url(#lg3)"/>',
     f'<rect width="{W}" height="{H}" fill="url(#g3)" opacity=".18"/>',
     # большая арка-окно, в которой лежит весь текст
     f'<path d="M60,1960 L60,560 Q60,170 425,90 Q790,170 790,560 L790,1960 Z" fill="{T2}" opacity=".93"/>',
     f'<path d="M85,1960 L85,565 Q85,200 425,118 Q765,200 765,565 L765,1960" fill="none" stroke="{G3}" stroke-width="3"/>',
     logo(265, 260, 1.15, WH, G3, G3),
     star(425, 650, 16, G3),
     lines(425, 760, UZ, 46, 800, WH, 60, "middle"),
     f'<line x1="345" y1="920" x2="505" y2="920" stroke="{G3}" stroke-width="3"/>',
     lines(425, 1000, RU, 46, 800, G3, 60, "middle"),
     lines(425, 1140, EN, 30, 500, "#b9dcd9", 42, "middle", ls=3),
     # плиточный бордюр
     f'<rect x="85" y="1230" width="680" height="110" fill="url(#g3b)"/>',
     f'<line x1="85" y1="1230" x2="765" y2="1230" stroke="{G3}" stroke-width="3"/>',
     f'<line x1="85" y1="1340" x2="765" y2="1340" stroke="{G3}" stroke-width="3"/>',
     lines(425, 1450, ["Hotels · Hostels · Guest houses"], 30, 500, WH, 40, "middle", ls=1),
     lines(425, 1500, ["Отели · Хостелы · Гостевые дома"], 30, 500, "#b9dcd9", 40, "middle", ls=1),
     footer(1600, WH, "#b9dcd9", "#2a7f86", "#0d5d66").replace('x1="70"', 'x1="110"').replace(f'x2="{W-70}"', f'x2="{W-110}"')
         .replace('x="70" y', 'x="115" y').replace('x="155"', 'x="200"').replace('x="280"', 'x="320"')]
defs3 = (f'<linearGradient id="lg3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T1}"/><stop offset="1" stop-color="{T2}"/></linearGradient>'
         + girih_pattern("g3", WH, 110, 2) + girih_pattern("g3b", G3, 110, 2.5).replace('id="g3b"', 'id="g3b" y="1230"'))
s3 = svg("\n".join(b), defs3)
# сдвигаем элементы футера, у которых x был больше 280, чтобы влезть в арку
s3 = s3.replace('cx="300"', 'cx="340"').replace('cx="362"', 'cx="402"').replace('cx="424"', 'cx="464"')
s3 = s3.replace('x="300" y', 'x="340" y').replace('x="362" y', 'x="402" y').replace('x="424" y', 'x="464" y')
(OUT / "concept3_majolica.svg").write_text(s3)
print("ok")
