"""Illustrations originales du 30/11/2026 (SVG dessinés par la rédaction, aucun droit tiers).
Usage : python3 outils/illus_2026_11_30.py  -> outils/photos/echange-logements-illustration.jpg
                                              outils/photos/bande-dessinee-planches-illustration.jpg
"""
import pathlib
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent


def immeuble(x, y, w, h, couleur, toit, fen_on):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{couleur}"/>'
    s += f'<rect x="{x-10}" y="{y-18}" width="{w+20}" height="22" fill="{toit}"/>'
    cols, rows = 4, int((h - 140) / 95)
    fw, fh = (w - 60) / cols - 18, 58
    for r in range(rows):
        for c in range(cols):
            fx = x + 30 + c * ((w - 60) / cols) + 9
            fy = y + 40 + r * 95
            on = (r * 3 + c * 7 + fen_on) % 5 < 2
            s += f'<rect x="{fx:.0f}" y="{fy:.0f}" width="{fw:.0f}" height="{fh}" rx="4" fill="{"#FFD36B" if on else "#2B4A6F"}"/>'
            s += f'<rect x="{fx:.0f}" y="{fy+fh-8:.0f}" width="{fw:.0f}" height="8" fill="#1B2F48" opacity=".5"/>'
    s += f'<rect x="{x+w/2-45:.0f}" y="{y+h-110}" width="90" height="110" rx="6" fill="#1B2F48"/>'
    return s


def cle(cx, cy, rot, coul):
    return (f'<g transform="translate({cx},{cy}) rotate({rot})" fill="{coul}">'
            '<circle cx="0" cy="0" r="46"/><circle cx="0" cy="0" r="20" fill="#0F1B2D"/>'
            '<rect x="38" y="-12" width="150" height="24" rx="6"/>'
            '<rect x="150" y="10" width="18" height="34" rx="3"/><rect x="118" y="10" width="18" height="26" rx="3"/></g>')


def logements():
    s = '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="960" viewBox="0 0 1600 960">'
    s += '<defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7EC8F0"/><stop offset="1" stop-color="#D8EEF8"/></linearGradient></defs>'
    s += '<rect width="1600" height="960" fill="url(#ciel)"/>'
    s += '<circle cx="1380" cy="170" r="70" fill="#FFF3C4" opacity=".9"/>'
    for cx, cy, r in [(260, 150, 40), (310, 135, 52), (360, 155, 36), (1050, 110, 34), (1095, 98, 44), (1140, 115, 30)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" opacity=".85"/>'
    s += '<rect y="860" width="1600" height="100" fill="#8FBF6A"/><rect y="880" width="1600" height="80" fill="#6E9F4E"/>'
    s += immeuble(110, 300, 440, 560, '#E9DCC6', '#B8A68A', 1)
    s += immeuble(1050, 250, 440, 610, '#F2E6D2', '#C2AE90', 3)
    s += immeuble(640, 560, 320, 300, '#D9C8AE', '#A8957A', 2)
    # flèches d'échange
    s += ('<g fill="none" stroke="#1D5FD0" stroke-width="26" stroke-linecap="round">'
          '<path d="M 560 330 Q 800 150 1030 300"/><path d="M 1030 470 Q 800 650 560 500" stroke="#F0587F"/></g>'
          '<polygon points="1050,312 990,262 1002,330" fill="#1D5FD0"/>'
          '<polygon points="540,488 600,538 588,470" fill="#F0587F"/>')
    s += cle(735, 395, -8, '#F5B841')
    s += '</svg>'
    return s


def bulle(x, y, w, h, qx, qy):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:.0f}" fill="#FFFFFF" stroke="#13233A" stroke-width="6"/>'
            f'<polygon points="{x+w*0.3:.0f},{y+h-4} {x+w*0.45:.0f},{y+h-4} {qx},{qy}" fill="#FFFFFF" stroke="#13233A" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{x+w*0.3+4:.0f}" y="{y+h-12}" width="{w*0.15-8:.0f}" height="10" fill="#FFFFFF"/>'
            + ''.join(f'<rect x="{x+30}" y="{y+24+i*26}" width="{(w-60)*(1-0.25*i):.0f}" height="10" rx="5" fill="#9AA9BC"/>' for i in range(max(1, int((h-40)/26)))))


def bd():
    s = '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="960" viewBox="0 0 1600 960">'
    s += '<rect width="1600" height="960" fill="#F4D35E"/>'
    # trame de points
    s += '<defs><pattern id="pt" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="14" cy="14" r="5" fill="#E8B931"/></pattern></defs>'
    s += '<rect width="1600" height="960" fill="url(#pt)"/>'
    # planche inclinée
    s += '<g transform="translate(250,90) rotate(-4)"><rect x="0" y="0" width="760" height="800" fill="#FFFFFF" stroke="#13233A" stroke-width="10"/>'
    cases = [(30, 30, 330, 300, '#7EC8F0'), (390, 30, 340, 300, '#F0587F'), (30, 360, 700, 180, '#3DCB6E'),
             (30, 570, 420, 200, '#9B6BFF'), (480, 570, 250, 200, '#F5B841')]
    for x, y, w, h, c in cases:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#13233A" stroke-width="7"/>'
    # décors simples dans les cases
    s += '<circle cx="250" cy="110" r="45" fill="#FFF3C4"/><rect x="30" y="250" width="330" height="80" fill="#4E8F3A"/>'
    s += '<polygon points="440,330 520,170 600,330" fill="#B01E4C"/><polygon points="560,330 640,200 720,330" fill="#7A1534"/>'
    s += '<rect x="80" y="440" width="120" height="100" fill="#16834A"/><rect x="230" y="400" width="140" height="140" fill="#0F6E3C"/><rect x="400" y="430" width="110" height="110" fill="#16834A"/>'
    s += '<path d="M 60 740 Q 240 620 420 740" fill="none" stroke="#5B28CC" stroke-width="14"/>'
    s += '<polygon points="605,600 625,650 680,650 636,682 652,735 605,703 558,735 574,682 530,650 585,650" fill="#FFFFFF"/>'
    s += bulle(60, 60, 220, 90, 150, 190)
    s += bulle(420, 380, 260, 100, 470, 520)
    s += '</g>'
    # crayon
    s += ('<g transform="translate(1080,620) rotate(-35)">'
          '<rect x="0" y="0" width="420" height="56" fill="#F0587F" stroke="#13233A" stroke-width="7"/>'
          '<rect x="0" y="0" width="70" height="56" fill="#C9D3E0" stroke="#13233A" stroke-width="7"/>'
          '<polygon points="420,0 500,28 420,56" fill="#F3D9B1" stroke="#13233A" stroke-width="7" stroke-linejoin="round"/>'
          '<polygon points="474,19 500,28 474,37" fill="#13233A"/></g>')
    # livres empilés
    for i, (c, w) in enumerate([('#1D5FD0', 420), ('#F0587F', 390), ('#3DCB6E', 440)]):
        y = 470 - i * 70
        s += f'<rect x="{1100 - (w-400)/2:.0f}" y="{y}" width="{w}" height="62" rx="6" fill="{c}" stroke="#13233A" stroke-width="7"/>'
        s += f'<rect x="{1100 - (w-400)/2 + 30:.0f}" y="{y+22}" width="{w*0.5:.0f}" height="12" rx="6" fill="#FFFFFF" opacity=".8"/>'
    s += bulle(1120, 120, 300, 130, 1220, 300)
    s += '</svg>'
    return s


def main():
    out = ICI / 'photos'
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1600, 'height': 960})
        for nom, svg in [('echange-logements-illustration', logements()), ('bande-dessinee-planches-illustration', bd())]:
            pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
            pg.screenshot(path=str(out / f'{nom}.jpg'), type='jpeg', quality=92)
        b.close()


if __name__ == '__main__':
    main()
