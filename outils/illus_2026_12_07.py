"""Illustrations originales du 07/12/2026 (SVG dessiné par la rédaction, aucun droit tiers).
Usage : python3 outils/illus_2026_12_07.py
  -> outils/photos/friperie-portant-vetements-illustration.jpg : portant de friperie, cintres, vêtements colorés,
     jean, bobine de fil (mode durable, seconde main, friperies, trocs de vêtements)
  -> outils/photos/theatre-seul-en-scene-illustration.jpg : scène de théâtre nue, plancher, un seul projecteur,
     une chaise et un livre ouvert (seul-en-scène, théâtre classique)
"""
import pathlib
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent
W, H = 1600, 1100


def cintre(x, y):
    return (f'<path d="M {x} {y - 46} q 0 -18 14 -18 q 14 0 14 14 q 0 10 -14 16 l 0 10" stroke="#8C8C8C" stroke-width="6" fill="none"/>'
            f'<path d="M {x - 70} {y + 14} L {x + 14} {y - 22} L {x + 98} {y + 14} Z" stroke="#B5844F" stroke-width="10" fill="none" stroke-linejoin="round"/>')


def tshirt(x, y, c, motif=''):
    cx = x + 14
    return (cintre(x, y)
            + f'<path d="M {cx - 60} {y + 10} L {cx - 120} {y + 60} L {cx - 90} {y + 110} L {cx - 70} {y + 95} L {cx - 70} {y + 330} '
              f'L {cx + 70} {y + 330} L {cx + 70} {y + 95} L {cx + 90} {y + 110} L {cx + 120} {y + 60} L {cx + 60} {y + 10} '
              f'Q {cx} {y + 50} {cx - 60} {y + 10} Z" fill="{c}"/>' + motif)


def robe(x, y, c, c2):
    cx = x + 14
    return (cintre(x, y)
            + f'<path d="M {cx - 50} {y + 10} L {cx - 55} {y + 150} L {cx - 130} {y + 470} L {cx + 130} {y + 470} '
              f'L {cx + 55} {y + 150} L {cx + 50} {y + 10} Q {cx} {y + 50} {cx - 50} {y + 10} Z" fill="{c}"/>'
              f'<rect x="{cx - 56}" y="{y + 140}" width="112" height="20" fill="{c2}"/>'
            + ''.join(f'<circle cx="{cx - 80 + 40 * i}" cy="{y + 300 + 50 * (i % 2)}" r="12" fill="{c2}" opacity=".8"/>' for i in range(5)))


def veste(x, y, c):
    cx = x + 14
    return (cintre(x, y)
            + f'<path d="M {cx - 70} {y + 8} L {cx - 125} {y + 70} L {cx - 125} {y + 390} L {cx + 125} {y + 390} L {cx + 125} {y + 70} '
              f'L {cx + 70} {y + 8} L {cx} {y + 120} Z" fill="{c}"/>'
              f'<path d="M {cx} {y + 120} L {cx} {y + 390}" stroke="#00000033" stroke-width="5"/>'
            + ''.join(f'<circle cx="{cx + 14}" cy="{y + 170 + 60 * i}" r="8" fill="#E9D8B4"/>' for i in range(4))
            + f'<rect x="{cx - 100}" y="{y + 250}" width="60" height="10" rx="4" fill="#00000033"/>'
              f'<rect x="{cx + 40}" y="{y + 250}" width="60" height="10" rx="4" fill="#00000033"/>')


def jean(x, y):
    cx = x + 14
    return (cintre(x, y)
            + f'<path d="M {cx - 80} {y + 20} L {cx + 80} {y + 20} L {cx + 95} {y + 440} L {cx + 15} {y + 440} L {cx} {y + 150} '
              f'L {cx - 15} {y + 440} L {cx - 95} {y + 440} Z" fill="#2E5C9E"/>'
              f'<rect x="{cx - 80}" y="{y + 20}" width="160" height="26" fill="#244B84"/>'
              f'<path d="M {cx - 60} {y + 60} Q {cx - 40} {y + 100} {cx - 10} {y + 70}" stroke="#E2A84A" stroke-width="4" fill="none" stroke-dasharray="8 6"/>'
              f'<path d="M {cx + 60} {y + 60} Q {cx + 40} {y + 100} {cx + 10} {y + 70}" stroke="#E2A84A" stroke-width="4" fill="none" stroke-dasharray="8 6"/>')


def friperie():
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    s += ('<defs><linearGradient id="mur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9E1D2"/>'
          '<stop offset="1" stop-color="#D9CCB4"/></linearGradient>'
          '<radialGradient id="lum" cx="50%" cy="20%" r="70%"><stop offset="0" stop-color="#FFF6E2" stop-opacity=".9"/>'
          '<stop offset="1" stop-color="#FFF6E2" stop-opacity="0"/></radialGradient></defs>')
    s += f'<rect width="{W}" height="{H}" fill="url(#mur)"/><rect width="{W}" height="{H}" fill="url(#lum)"/>'
    # plante et étagère au fond
    s += '<rect x="1290" y="160" width="260" height="16" fill="#A97C4B"/>'
    s += ''.join(f'<rect x="{1300 + 46 * i}" y="{96 + (i % 2) * 12}" width="36" height="{64 - (i % 2) * 12}" rx="4" fill="{c}"/>'
                 for i, c in enumerate(['#3E7C6B', '#C8553D', '#E2B44A', '#4A5E9A', '#8C5A8C']))
    # sol
    s += '<rect x="0" y="960" width="1600" height="140" fill="#B89B74"/>'
    s += ''.join(f'<line x1="{x}" y1="960" x2="{x - 60}" y2="1100" stroke="#A3865F" stroke-width="4"/>' for x in range(80, 1700, 160))
    # portant
    s += '<rect x="150" y="200" width="16" height="760" fill="#4A4A4A"/><rect x="1230" y="200" width="16" height="760" fill="#4A4A4A"/>'
    s += '<rect x="130" y="192" width="1136" height="16" rx="8" fill="#5A5A5A"/>'
    s += '<rect x="100" y="950" width="120" height="14" rx="6" fill="#3A3A3A"/><rect x="1178" y="950" width="120" height="14" rx="6" fill="#3A3A3A"/>'
    # vêtements
    s += veste(250, 258, '#C8553D')
    s += tshirt(450, 258, '#E2B44A', '<circle cx="464" cy="420" r="40" fill="#FFFFFF" opacity=".55"/>')
    s += robe(640, 258, '#3E7C6B', '#F2E6C8')
    s += jean(850, 258)
    s += tshirt(1040, 258, '#4A5E9A', ''.join(f'<rect x="984" y="{390 + 46 * i}" width="140" height="18" fill="#F2E6C8" opacity=".7"/>' for i in range(4)))
    # étiquettes de prix
    for x in (320, 510, 712, 920, 1110):
        s += f'<line x1="{x}" y1="300" x2="{x + 8}" y2="350" stroke="#7A6A55" stroke-width="2"/><rect x="{x - 4}" y="348" width="34" height="22" rx="3" fill="#F7F1E4" stroke="#B5A486" stroke-width="2"/>'
    # bobine de fil et aiguille au premier plan
    s += ('<g transform="translate(1390,880)"><rect x="-60" y="-110" width="120" height="22" rx="6" fill="#A97C4B"/>'
          '<rect x="-46" y="-90" width="92" height="96" fill="#C8553D"/>'
          + ''.join(f'<line x1="-46" y1="{-84 + 12 * i}" x2="46" y2="{-80 + 12 * i}" stroke="#A8402C" stroke-width="3"/>' for i in range(8))
          + '<rect x="-60" y="6" width="120" height="22" rx="6" fill="#A97C4B"/>'
          '<path d="M 46 -30 Q 120 -10 100 60 Q 80 110 160 70" stroke="#C8553D" stroke-width="4" fill="none"/></g>')
    s += '<line x1="1470" y1="960" x2="1580" y2="900" stroke="#9AA3AD" stroke-width="6" stroke-linecap="round"/>'
    # panier de vêtements pliés
    s += ('<g transform="translate(40,840)"><path d="M 0 0 L 200 0 L 180 120 L 20 120 Z" fill="#C9A46A"/>'
          + ''.join(f'<line x1="{10 + 20 * i}" y1="4" x2="{24 + 16 * i}" y2="118" stroke="#B08A50" stroke-width="3"/>' for i in range(10))
          + '<rect x="20" y="-34" width="160" height="34" rx="8" fill="#8C5A8C"/><rect x="34" y="-62" width="132" height="30" rx="8" fill="#E2B44A"/></g>')
    return s + '</svg>'


def seul_en_scene():
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    s += ('<defs><linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1D0" stop-opacity=".55"/>'
          '<stop offset="1" stop-color="#FFF1D0" stop-opacity=".08"/></linearGradient>'
          '<radialGradient id="tache" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7B0" stop-opacity=".9"/>'
          '<stop offset="1" stop-color="#FFE7B0" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="plancher" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2618"/>'
          '<stop offset="1" stop-color="#6B4A30"/></linearGradient></defs>')
    s += f'<rect width="{W}" height="{H}" fill="#0C0F17"/>'
    # mur du fond sombre, coulisses
    s += '<rect x="0" y="0" width="140" height="760" fill="#06080D"/><rect x="1460" y="0" width="140" height="760" fill="#06080D"/>'
    s += '<rect x="0" y="0" width="1600" height="70" fill="#06080D"/>'
    # plancher
    s += '<path d="M 0 760 L 1600 760 L 1600 1100 L 0 1100 Z" fill="url(#plancher)"/>'
    s += ''.join(f'<line x1="{800 + (x - 800) * 0.45:.0f}" y1="760" x2="{x}" y2="1100" stroke="#2A1A10" stroke-width="3"/>' for x in range(-400, 2100, 130))
    s += ''.join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#2A1A10" stroke-width="2" opacity=".6"/>' for y in (800, 855, 925, 1010))
    # projecteur et cône de lumière
    s += '<rect x="770" y="60" width="60" height="40" rx="6" fill="#2A2F3A"/><circle cx="800" cy="110" r="22" fill="#FFF1D0"/>'
    s += '<path d="M 785 112 L 815 112 L 1110 900 L 490 900 Z" fill="url(#cone)"/>'
    s += '<ellipse cx="800" cy="900" rx="330" ry="80" fill="url(#tache)"/>'
    # chaise en bois
    s += ('<g transform="translate(700,640)"><rect x="0" y="0" width="16" height="250" fill="#5A3A1E"/>'
          '<rect x="104" y="0" width="16" height="250" fill="#5A3A1E"/>'
          '<rect x="0" y="20" width="120" height="14" fill="#6E4826"/><rect x="0" y="60" width="120" height="14" fill="#6E4826"/>'
          '<path d="M -10 130 L 130 130 L 150 160 L 10 160 Z" fill="#7A522C"/>'
          '<rect x="10" y="160" width="14" height="110" fill="#5A3A1E"/><rect x="132" y="160" width="14" height="110" fill="#5A3A1E"/>'
          '<rect x="96" y="160" width="12" height="96" fill="#4A2E16"/></g>')
    # livre ouvert posé au sol
    s += ('<g transform="translate(900,880)"><path d="M 0 0 Q 50 -22 100 -6 L 100 30 Q 50 14 0 36 Z" fill="#F4EDE0"/>'
          '<path d="M 0 0 Q -50 -22 -100 -6 L -100 30 Q -50 14 0 36 Z" fill="#E9E0CF"/>'
          '<path d="M -104 32 Q -50 18 0 40 Q 50 18 104 32 L 104 40 Q 50 26 0 48 Q -50 26 -104 40 Z" fill="#8C2A2A"/>'
          + ''.join(f'<line x1="{-86 + 0 * i}" y1="{2 + 7 * i}" x2="-14" y2="{8 + 7 * i}" stroke="#B5AA96" stroke-width="2"/>' for i in range(4))
          + ''.join(f'<line x1="14" y1="{8 + 7 * i}" x2="86" y2="{2 + 7 * i}" stroke="#B5AA96" stroke-width="2"/>' for i in range(4))
          + '</g>')
    # poussière dans le faisceau
    import random
    random.seed(7)
    s += ''.join(f'<circle cx="{random.uniform(620, 980):.0f}" cy="{random.uniform(200, 820):.0f}" r="{random.uniform(1.5, 3.5):.1f}" '
                 f'fill="#FFF6DE" opacity="{random.uniform(.3, .8):.2f}"/>' for _ in range(70))
    return s + '</svg>'


def rendu(svg, sortie):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        pg.screenshot(path=str(sortie), type='jpeg', quality=92)
        b.close()


if __name__ == '__main__':
    rendu(friperie(), ICI / 'photos/friperie-portant-vetements-illustration.jpg')
    rendu(seul_en_scene(), ICI / 'photos/theatre-seul-en-scene-illustration.jpg')
    print('ok')
