#!/usr/bin/env python3
"""Ролл-ап 85x200 см, вариант v2: спокойный корпоративный, без декора.
Делает два цвета: тёмный (как старый баннер) и светлый."""
import pathlib, sys, qrcode
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import logo_paths as L

OUT = pathlib.Path(__file__).parent
W, H = 850, 2000
SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
HANDLE = "hoteliers_uz"
QR_URL = "https://instagram.com/hoteliers_uz"   # проверить, куда должен вести QR


def logo(x, y, width, main, ribbon):
    s = width / L.W
    return (f'<g transform="translate({x},{y}) scale({s:.4f})" fill-rule="evenodd">'
            f'<path d="{L.RIBBON}" fill="{ribbon}"/><path d="{L.NAVY}" fill="{main}"/></g>')


def qr(x, y, size, fg, bg):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(QR_URL); q.make()
    m = q.get_matrix(); n = len(m); c = size / n
    d = "".join(f"M{x+j*c:.2f},{y+i*c:.2f}h{c:.2f}v{c:.2f}h-{c:.2f}z"
                for i, row in enumerate(m) for j, v in enumerate(row) if v)
    pad = 14
    return (f'<rect x="{x-pad}" y="{y-pad}" width="{size+2*pad}" height="{size+2*pad}" rx="8" fill="{bg}"/>'
            f'<path d="{d}" fill="{fg}" shape-rendering="crispEdges"/>')


def icons(x, y, r, color, knock):
    """Instagram, Telegram, Facebook — простые глифы в кружках."""
    out = []
    # Instagram
    cx = x + r
    out.append(f'<circle cx="{cx}" cy="{y}" r="{r}" fill="{color}"/>')
    s = r * 1.05
    out.append(f'<rect x="{cx-s/2}" y="{y-s/2}" width="{s}" height="{s}" rx="{s*0.28}" fill="none" stroke="{knock}" stroke-width="{r*0.11}"/>')
    out.append(f'<circle cx="{cx}" cy="{y}" r="{s*0.23}" fill="none" stroke="{knock}" stroke-width="{r*0.11}"/>')
    out.append(f'<circle cx="{cx+s*0.27}" cy="{y-s*0.27}" r="{r*0.07}" fill="{knock}"/>')
    # Telegram
    cx = x + r * 3.4
    out.append(f'<circle cx="{cx}" cy="{y}" r="{r}" fill="{color}"/>')
    k = r / 24
    out.append(f'<path transform="translate({cx-24*k},{y-24*k}) scale({k})" d="M9.5,23.2 L36.5,12.8 C37.8,12.3 38.9,13.1 38.5,15.1 L33.9,36.8 C33.6,38.3 32.6,38.7 31.3,38 L24.3,32.8 L20.9,36.1 C20.5,36.5 20.2,36.8 19.5,36.8 L20,29.6 L33.1,17.8 C33.7,17.3 33,17 32.2,17.5 L16,27.7 L9.1,25.5 C7.6,25 7.6,24 9.5,23.2 Z" fill="{knock}"/>')
    # Facebook
    cx = x + r * 5.8
    out.append(f'<circle cx="{cx}" cy="{y}" r="{r}" fill="{color}"/>')
    out.append(f'<path transform="translate({cx-24*k},{y-24*k}) scale({k})" d="M26.5,39 V26.2 H30.8 L31.4,21.2 H26.5 V18 C26.5,16.6 26.9,15.6 28.9,15.6 H31.5 V11.2 C31,11.1 29.5,11 27.8,11 C24.1,11 21.6,13.2 21.6,17.4 V21.2 H17.3 V26.2 H21.6 V39 Z" fill="{knock}"/>')
    return "\n".join(out)


def text(x, y, rows, size, weight, fill, lh, ls=0):
    return "\n".join(f'<text x="{x}" y="{y+i*lh}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
                     f'letter-spacing="{ls}" fill="{fill}">{r}</text>' for i, r in enumerate(rows))


def banner(name, bg1, bg2, logo_main, logo_ribbon, h1, h2, h3, rule, foot_bg, foot_ink, foot_mute):
    M = 75
    b = [f'<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         logo(M, 150, 600, logo_main, logo_ribbon),
         f'<rect x="{M}" y="640" width="{W-2*M}" height="2" fill="{rule}"/>',
         text(M, 790, ["O‘zbekiston hududidagi", "mehmonxona faoliyati", "haqida to‘liq ma’lumot"], 56, 700, h1, 70),
         text(M, 1070, ["Всё об отельном бизнесе", "в Узбекистане"], 44, 500, h2, 58),
         text(M, 1240, ["All about hotel business in Uzbekistan"], 31, 400, h3, 40),
         # нижняя плашка с контактами
         f'<rect y="1430" width="{W}" height="{H-1430}" fill="{foot_bg}"/>',
         qr(M + 14, 1534, 210, "#2a2b6e", "#ffffff"),
         text(345, 1590, ["Мы в соцсетях · Biz ijtimoiy tarmoqlarda"], 24, 500, foot_mute, 30),
         f'<text x="343" y="1665" font-family="{SANS}" font-size="56" font-weight="700" fill="{foot_ink}">@{HANDLE}</text>',
         icons(345, 1730, 26, foot_ink, foot_bg)]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'
           + "\n".join(b) + "\n</svg>\n")
    (OUT / f"{name}.svg").write_text(svg)


# тёмный: глубокий сине-фиолетовый, как у старого паучка; логотип белый с серебряной лентой
banner("v2_dark", "#2a2b6e", "#1d1e52", "#ffffff", "#c9ccdc",
       "#ffffff", "#d3d5ee", "#9da1cf", "rgba(255,255,255,.22)", "#ffffff", "#2a2b6e", "#6e7196")
# светлый: белый фон, логотип в родных цветах, низ тёмный
banner("v2_light", "#ffffff", "#f1f2f7", "#353863", "#e6e7e8",
       "#2a2b6e", "#3d4070", "#7c7fa3", "#d9dbe8", "#2a2b6e", "#ffffff", "#b9bce0")
print("ok")
