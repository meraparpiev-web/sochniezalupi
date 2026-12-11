#!/usr/bin/env python3
"""Ролл-ап v4: светлый, минимум текста.
Логотип, слоган на трёх языках, QR + сайт + Telegram. Декор: тонкий золотой гирих,
икат, силуэт городов (вариант B) или большая сюзане в углу (вариант A)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen_v3 as V
from gen_v3 import (W, H, logo, qr, t, star8, gold_girih, ikat_band, skyline, suzani_big, tg_icon,
                    SLOGAN_UZ, SLOGAN_RU, SLOGAN_EN, SITE, TG)

OUT = pathlib.Path(__file__).parent
BG1, BG2 = "#fbf8f2", "#f2ebde"
INK = "#2a2b6e"          # весь текст одним цветом
GOLD_D = "#b8913f"       # золото, которое читается на светлом


def defs():
    return (f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/></linearGradient>'
            + gold_girih("kh", 120, GOLD_D, 0.9)
            + '<linearGradient id="fadeg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
              '<stop offset=".55" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>'
            '<filter id="bleed" x="-5%" y="-10%" width="110%" height="120%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.22 0.012" numOctaves="2" seed="7" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="22" xChannelSelector="A" yChannelSelector="G"/></filter>'
            '<pattern id="threads" width="4" height="10" patternUnits="userSpaceOnUse"><rect width="1.4" height="10" fill="#000"/></pattern>'
            '<pattern id="satin" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
            '<rect width="1" height="2.4" fill="#fff"/><rect x="1.4" width=".6" height="2.4" fill="#000" opacity=".5"/></pattern>'
            '<pattern id="linen" width="3" height="3" patternUnits="userSpaceOnUse">'
            '<rect width="3" height=".7" fill="#c9b994"/><rect width=".7" height="3" fill="#c9b994"/></pattern>'
            '<filter id="handmade" x="-10%" y="-10%" width="120%" height="120%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="11" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" xChannelSelector="R" yChannelSelector="G"/></filter>')


def build(corner, name):
    M = 75
    BAND_Y, BAND_H = 1215, 190
    FOOT_Y = BAND_Y + BAND_H
    b = [f'<defs>{defs()}<mask id="fade"><rect width="{W}" height="{BAND_Y}" fill="url(#fadeg)"/></mask></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{BAND_Y}" fill="url(#kh)" mask="url(#fade)" opacity=".55"/>']
    if corner == "suzani":
        # сюзане выглядывает справа между слоганом и икатом и уходит под полосу
        b.append(suzani_big(915, 1010, 280).replace('fill="#000" opacity=".25"', 'fill="#6b5a3a" opacity=".12"'))
    if corner == "skyline":
        b.append(skyline(BAND_Y, fill="#e8dfca", deep="#dbcfb4"))
    b += [logo(M, 110, 500, "#353863", "#e6e7e8"),
          star8(M + 12, 520, 12, GOLD_D),
          f'<rect x="{M+36}" y="519" width="{W-2*M-36}" height="2" fill="{GOLD_D}" opacity=".7"/>',
          t(M, 640, SLOGAN_UZ[0], 96, 800, INK, ls=-1),
          t(M, 745, SLOGAN_UZ[1], 96, 800, INK, ls=-1),
          t(M, 825, SLOGAN_RU, 46, 600, INK),
          t(M, 880, SLOGAN_EN, 38, 400, INK, style='font-style="italic"'),
          ikat_band(BAND_Y, BAND_H, "band1")]
    # контакты: QR + сайт + Telegram, по центру нижней зоны
    from PIL import ImageFont
    fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 740)
    site_w = fb.getlength(SITE) / 10 - 12 * 1     # letter-spacing -1
    qs, gap = 230, 44
    block = qs + 28 + gap + site_w
    x0 = (W - block) / 2 + 14                     # +14: белая подложка QR выступает на 14
    tx = x0 + qs + 14 + gap
    qy = FOOT_Y + (H - 70 - FOOT_Y - qs) / 2
    b += [qr(x0, qy, qs, INK, "#ffffff"),
          t(tx, qy + 120, SITE, 74, 800, INK, ls=-1),
          tg_icon(tx + 26, qy + 188, 26, INK, "#ffffff"),
          t(tx + 66, qy + 199, f"@{TG}", 36, 600, INK)]
    b.append(ikat_band(H - 70, 70, "band2", cols=9, edge=4))
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n' + "\n".join(b) + "\n</svg>\n")


if __name__ == "__main__":
    build("skyline", "v4b_light_skyline")
    build("suzani", "v4a_light_suzani")
    print("ok v4")
