"""Illustrations originales du 06/12/2026 (SVG dessiné par la rédaction, aucun droit tiers).
Usage : python3 outils/illus_2026_12_06.py
  -> outils/photos/casse-noisette-scene-illustration.jpg : scène de théâtre, rideaux rouges, projecteur,
     neige, figurine de casse-noisette en bois (spectacles de ballet de Noël)
  -> outils/photos/chalets-noel-nuit-illustration.jpg : chalets de marché de Noël la nuit, guirlandes, sapin
     illuminé, neige (marchés et villages de Noël)
"""
import pathlib, random
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent


def neige(n, w, h, seed):
    random.seed(seed)
    return ''.join(f'<circle cx="{random.uniform(0, w):.0f}" cy="{random.uniform(0, h):.0f}" '
                   f'r="{random.uniform(2, 6):.1f}" fill="#FFFFFF" opacity="{random.uniform(.35, .9):.2f}"/>'
                   for _ in range(n))


def casse_noisette(x, y, s):
    """Figurine en bois générique : chapeau haut, visage, barbe blanche, veste rouge, pantalon bleu."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            # socle
            '<rect x="-95" y="380" width="190" height="34" rx="8" fill="#5A3A1E"/>'
            # jambes
            '<rect x="-52" y="230" width="42" height="150" rx="10" fill="#1F3E8C"/>'
            '<rect x="10" y="230" width="42" height="150" rx="10" fill="#1F3E8C"/>'
            '<rect x="-58" y="345" width="54" height="36" rx="8" fill="#151515"/>'
            '<rect x="4" y="345" width="54" height="36" rx="8" fill="#151515"/>'
            # veste
            '<rect x="-72" y="40" width="144" height="200" rx="26" fill="#C8202F"/>'
            '<rect x="-72" y="200" width="144" height="26" fill="#151515"/>'
            '<rect x="-14" y="200" width="28" height="26" fill="#E8B83A"/>'
            + ''.join(f'<circle cx="0" cy="{70 + 32 * i}" r="8" fill="#E8B83A"/>' for i in range(4))
            # épaulettes et bras
            + '<rect x="-108" y="50" width="40" height="150" rx="18" fill="#B01A28"/>'
            '<rect x="68" y="50" width="40" height="150" rx="18" fill="#B01A28"/>'
            '<rect x="-116" y="40" width="54" height="22" rx="10" fill="#E8B83A"/>'
            '<rect x="62" y="40" width="54" height="22" rx="10" fill="#E8B83A"/>'
            '<circle cx="-88" cy="210" r="18" fill="#F2D3B0"/><circle cx="88" cy="210" r="18" fill="#F2D3B0"/>'
            # tête
            '<rect x="-56" y="-80" width="112" height="124" rx="30" fill="#F2D3B0"/>'
            '<path d="M -58 0 Q -60 60 0 70 Q 60 60 58 0 Q 30 30 0 26 Q -30 30 -58 0 Z" fill="#FFFFFF"/>'
            '<rect x="-30" y="8" width="60" height="14" rx="7" fill="#151515"/>'
            '<circle cx="-24" cy="-34" r="9" fill="#151515"/><circle cx="24" cy="-34" r="9" fill="#151515"/>'
            '<circle cx="-36" cy="-10" r="10" fill="#E79A8A" opacity=".7"/><circle cx="36" cy="-10" r="10" fill="#E79A8A" opacity=".7"/>'
            '<path d="M -40 -52 Q -24 -62 -8 -52" stroke="#151515" stroke-width="6" fill="none"/>'
            '<path d="M 8 -52 Q 24 -62 40 -52" stroke="#151515" stroke-width="6" fill="none"/>'
            # chapeau
            '<rect x="-64" y="-200" width="128" height="130" rx="14" fill="#151515"/>'
            '<rect x="-74" y="-90" width="148" height="22" rx="8" fill="#E8B83A"/>'
            '<path d="M 0 -196 L 0 -250" stroke="#FFFFFF" stroke-width="16" stroke-linecap="round"/>'
            '<circle cx="0" cy="-150" r="18" fill="#E8B83A"/></g>')


def scene_ballet():
    w, h = 1600, 1100
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    s += ('<defs><radialGradient id="spot" cx="50%" cy="78%" r="55%"><stop offset="0" stop-color="#FFE9B8" stop-opacity=".85"/>'
          '<stop offset="1" stop-color="#FFE9B8" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1426"/><stop offset="1" stop-color="#1B2E52"/></linearGradient>'
          '<linearGradient id="rideau" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A0F1C"/><stop offset=".5" stop-color="#B3182B"/><stop offset="1" stop-color="#7A0F1C"/></linearGradient>'
          '<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4D6" stop-opacity=".55"/><stop offset="1" stop-color="#FFF4D6" stop-opacity=".05"/></linearGradient></defs>')
    s += f'<rect width="{w}" height="{h}" fill="url(#fond)"/>'
    s += '<path d="M 700 0 L 900 0 L 1180 900 L 420 900 Z" fill="url(#cone)"/>'
    s += neige(160, w, 900, 6)
    # plancher
    s += '<rect x="0" y="880" width="1600" height="220" fill="#3B2412"/>'
    s += ''.join(f'<line x1="{x}" y1="880" x2="{x * 1.3 - 240:.0f}" y2="1100" stroke="#2A190B" stroke-width="4"/>' for x in range(0, 1700, 110))
    s += '<ellipse cx="800" cy="900" rx="420" ry="70" fill="url(#spot)"/>'
    s += casse_noisette(800, 470, 1.0)
    # rideaux latéraux plissés
    for side in (0, 1):
        x0 = 0 if side == 0 else 1600
        sgn = 1 if side == 0 else -1
        for i in range(6):
            x = x0 + sgn * (i * 46)
            s += (f'<path d="M {x} 0 Q {x + sgn * 30} 400 {x + sgn * (10 + i * 12)} 1100 L {x + sgn * (56 + i * 12)} 1100 '
                  f'Q {x + sgn * 70} 400 {x + sgn * 46} 0 Z" fill="url(#rideau)"/>')
    # lambrequin
    s += '<rect x="0" y="0" width="1600" height="90" fill="#8E1222"/>'
    s += ''.join(f'<path d="M {x} 90 Q {x + 80} 160 {x + 160} 90 Z" fill="#8E1222"/>' for x in range(0, 1600, 160))
    s += '<rect x="0" y="84" width="1600" height="10" fill="#E8B83A"/>'
    return s + '</svg>'


def chalet(x, y, s, toit, bois):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-120" y="-90" width="240" height="190" fill="{bois}"/>'
            + ''.join(f'<line x1="-120" y1="{-90 + 24 * i}" x2="120" y2="{-90 + 24 * i}" stroke="#4A2C14" stroke-width="3" opacity=".5"/>' for i in range(1, 8))
            + '<rect x="-96" y="-40" width="192" height="80" fill="#FFC86B"/>'
            '<rect x="-96" y="-40" width="192" height="80" fill="#FF9F3A" opacity=".35"/>'
            '<rect x="-110" y="38" width="220" height="16" fill="#6B3E1C"/>'
            + ''.join(f'<rect x="{-84 + 34 * i}" y="{8 - (i % 2) * 12}" width="22" height="{28 + (i % 2) * 12}" rx="4" fill="{c}"/>'
                      for i, c in enumerate(['#C8202F', '#2F7D4A', '#E8B83A', '#FFFFFF', '#C8202F', '#2F7D4A']))
            + f'<path d="M -150 -88 L 0 -190 L 150 -88 Z" fill="{toit}"/>'
            '<path d="M -150 -88 L 0 -190 L 150 -88 L 130 -80 L 0 -168 L -130 -80 Z" fill="#FFFFFF" opacity=".9"/>'
            + ''.join(f'<circle cx="{-140 + 28 * i}" cy="{-84 - (0 if i < 5 else 0)}" r="7" fill="{["#FFE27A", "#FF6B6B", "#7AD3FF"][i % 3]}"/>'
                      for i in range(11))
            + '</g>')


def sapin(x, y, s):
    random.seed(3)
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<rect x="-20" y="300" width="40" height="60" fill="#4A2C14"/>'
    for i, (w, yy) in enumerate([(300, 300), (240, 180), (180, 60), (120, -50)]):
        g += f'<path d="M {-w / 2} {yy} L 0 {yy - 200} L {w / 2} {yy} Z" fill="{["#1E5A35", "#22663C", "#277244", "#2C7E4B"][i]}"/>'
    g += ''.join(f'<circle cx="{random.uniform(-130, 130):.0f}" cy="{random.uniform(-200, 290):.0f}" r="9" '
                 f'fill="{random.choice(["#FFE27A", "#FF6B6B", "#7AD3FF", "#FFFFFF"])}"/>' for _ in range(40))
    g += '<path d="M 0 -300 L 14 -262 L 54 -262 L 22 -238 L 34 -200 L 0 -222 L -34 -200 L -22 -238 L -54 -262 L -14 -262 Z" fill="#FFD447"/>'
    return g + '</g>'


def scene_chalets():
    w, h = 1600, 1100
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    s += ('<defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#081229"/>'
          '<stop offset="1" stop-color="#22406E"/></linearGradient>'
          '<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFC86B" stop-opacity=".45"/>'
          '<stop offset="1" stop-color="#FFC86B" stop-opacity="0"/></radialGradient></defs>')
    s += f'<rect width="{w}" height="{h}" fill="url(#ciel)"/>'
    s += neige(220, w, h, 9)
    # guirlandes suspendues
    for (x1, x2, yy) in [(-50, 820, 120), (780, 1650, 150)]:
        s += f'<path d="M {x1} {yy} Q {(x1 + x2) / 2} {yy + 130} {x2} {yy}" stroke="#2A2F3A" stroke-width="3" fill="none"/>'
        for i in range(1, 16):
            t = i / 16
            px = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * (x1 + x2) / 2 + t * t * x2
            py = (1 - t) ** 2 * yy + 2 * (1 - t) * t * (yy + 130) + t * t * yy
            c = ["#FFE27A", "#FF6B6B", "#7AD3FF", "#FFFFFF"][i % 4]
            s += f'<circle cx="{px:.0f}" cy="{py + 10:.0f}" r="22" fill="{c}" opacity=".25"/><circle cx="{px:.0f}" cy="{py + 10:.0f}" r="10" fill="{c}"/>'
    s += '<rect x="0" y="900" width="1600" height="200" fill="#DCE6F2"/>'
    s += '<rect x="0" y="900" width="1600" height="20" fill="#B8C6D8"/>'
    s += '<ellipse cx="800" cy="760" rx="760" ry="260" fill="url(#halo)"/>'
    s += sapin(800, 560, 1.15)
    s += chalet(330, 790, 1.25, '#7A2A1C', '#8A5A2E')
    s += chalet(1270, 790, 1.25, '#1E4A3A', '#9A6634')
    s += chalet(-60, 830, 1.0, '#5A2A5A', '#7E4E26')
    s += chalet(1660, 830, 1.0, '#7A2A1C', '#7E4E26')
    return s + '</svg>'


def rendu(svg, sortie):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1600, 'height': 1100})
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        pg.screenshot(path=str(sortie), type='jpeg', quality=92)
        b.close()


if __name__ == '__main__':
    rendu(scene_ballet(), ICI / 'photos/casse-noisette-scene-illustration.jpg')
    rendu(scene_chalets(), ICI / 'photos/chalets-noel-nuit-illustration.jpg')
    print('ok')
