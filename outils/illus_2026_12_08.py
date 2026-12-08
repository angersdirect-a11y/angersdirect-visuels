"""Illustrations originales du 08/12/2026 (SVG dessiné par la rédaction, aucun droit tiers).
Usage : python3 outils/illus_2026_12_08.py
  -> outils/photos/village-bougies-nuit-illustration.jpg : ruelle de village la nuit, clocher, maisons en pierre,
     centaines de bougies posées au sol et sur les rebords (illuminations à la bougie, fêtes de village)
  -> outils/photos/chateau-marche-noel-illustration.jpg : remparts de château fort la nuit, tours rayées,
     guirlandes lumineuses, étals de créateurs sous des toiles (marchés de Noël dans un monument)
"""
import pathlib, random
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent
W, H = 1600, 1100


def bougie(x, y, s=1.0):
    return (f'<circle cx="{x}" cy="{y - 18 * s}" r="{26 * s}" fill="url(#halo)"/>'
            f'<rect x="{x - 7 * s}" y="{y - 10 * s}" width="{14 * s}" height="{16 * s}" rx="{2 * s}" fill="#F3E6C8"/>'
            f'<path d="M {x} {y - 26 * s} q {6 * s} {8 * s} 0 {14 * s} q {-6 * s} {-6 * s} 0 {-14 * s} Z" fill="#FFD36B"/>')


def village():
    random.seed(8)
    defs = ('<defs><radialGradient id="halo"><stop offset="0" stop-color="#FFC861" stop-opacity=".75"/>'
            '<stop offset="1" stop-color="#FFC861" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1630"/>'
            '<stop offset="1" stop-color="#23365E"/></linearGradient>'
            '<radialGradient id="sol" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#5A4632"/>'
            '<stop offset="1" stop-color="#1E1912"/></radialGradient></defs>')
    etoiles = ''.join(f'<circle cx="{random.randint(0, W)}" cy="{random.randint(0, 420)}" r="{random.choice([1.5, 2, 2.5])}" fill="#FFFFFF" opacity="{random.uniform(.4, .9):.2f}"/>' for _ in range(90))
    # église et clocher au fond
    eglise = ('<path d="M 690 520 L 690 300 L 760 200 L 830 300 L 830 520 Z" fill="#2E3446"/>'
              '<path d="M 760 200 L 760 120" stroke="#2E3446" stroke-width="8"/><path d="M 740 140 L 780 140" stroke="#2E3446" stroke-width="8"/>'
              '<rect x="560" y="380" width="380" height="160" fill="#343A4D"/><path d="M 550 385 L 750 300 L 950 385 Z" fill="#2A2F40"/>'
              '<path d="M 735 470 q 25 -40 50 0 L 785 540 L 735 540 Z" fill="#FFB84D" opacity=".85"/>')
    maisons = ''
    for x, w, h, c in [(0, 300, 420, '#4A4136'), (260, 220, 360, '#564B3E'), (1080, 260, 380, '#514638'), (1300, 300, 440, '#463D33')]:
        y = 1100 - 380 - h
        maisons += (f'<rect x="{x}" y="{y + 380}" width="{w}" height="{h}" fill="{c}"/>'
                    f'<path d="M {x - 20} {y + 385} L {x + w / 2} {y + 260} L {x + w + 20} {y + 385} Z" fill="#2B2620"/>')
        for wx in range(x + 40, x + w - 60, 110):
            maisons += f'<rect x="{wx}" y="{y + 450}" width="56" height="74" fill="#FFC56B" opacity=".9"/><rect x="{wx}" y="{y + 450}" width="56" height="74" fill="none" stroke="#2B2620" stroke-width="6"/>'
            maisons += bougie(wx + 28, y + 528, .8)
    ruelle = '<path d="M 480 1100 L 690 560 L 830 560 L 1080 1100 Z" fill="url(#sol)"/>'
    bougies = ''
    for i in range(170):
        t = random.random() ** 1.6
        y = 580 + t * 520
        demi = 70 + t * 300
        x = 760 + random.uniform(-demi, demi)
        bougies += bougie(x, y, .35 + t * 1.1)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{defs}<rect width="{W}" height="{H}" fill="url(#ciel)"/>{etoiles}{eglise}{ruelle}{maisons}{bougies}</svg>'


def chateau():
    random.seed(12)
    defs = ('<defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1430"/>'
            '<stop offset="1" stop-color="#2A3A66"/></linearGradient>'
            '<radialGradient id="halo"><stop offset="0" stop-color="#FFD27A" stop-opacity=".8"/>'
            '<stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient></defs>')
    etoiles = ''.join(f'<circle cx="{random.randint(0, W)}" cy="{random.randint(0, 300)}" r="2" fill="#FFFFFF" opacity="{random.uniform(.3, .9):.2f}"/>' for _ in range(70))
    mur = '<rect x="0" y="330" width="1600" height="470" fill="#3B3240"/>'
    tours = ''
    for x in [40, 380, 720, 1060, 1400]:
        tours += f'<rect x="{x}" y="240" width="170" height="560" fill="#463A47"/>'
        for k in range(0, 560, 46):  # bandes de schiste et de tuffeau
            tours += f'<rect x="{x}" y="{240 + k}" width="170" height="20" fill="#5E5262" opacity=".75"/>'
        tours += f'<rect x="{x}" y="240" width="170" height="560" fill="url(#ombre)" opacity="0"/>'
    guirlandes = ''
    for x0 in range(0, 1600, 200):
        guirlandes += f'<path d="M {x0} 520 Q {x0 + 100} 590 {x0 + 200} 520" stroke="#2A2230" stroke-width="3" fill="none"/>'
        for j in range(1, 9):
            t = j / 9
            x = x0 + 200 * t
            y = 520 + 4 * 70 * t * (1 - t)
            c = random.choice(['#FFD27A', '#FF8A6B', '#FFF1C4'])
            guirlandes += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="url(#halo)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{c}"/>'
    sol = '<rect x="0" y="800" width="1600" height="300" fill="#241E26"/>'
    etals = ''
    for i, x in enumerate(range(60, 1600, 390)):
        c = ['#B0283E', '#1F6E5C', '#C27A1A', '#2C4E9A'][i % 4]
        etals += (f'<path d="M {x} 760 L {x + 160} 690 L {x + 320} 760 Z" fill="{c}"/>'
                  + ''.join(f'<path d="M {x + 40 * k} 760 q 20 22 40 0" fill="{c}"/>' for k in range(8))
                  + f'<rect x="{x + 20}" y="760" width="280" height="150" fill="#7A5634"/>'
                  f'<rect x="{x + 10}" y="890" width="300" height="24" fill="#5C3F25"/>'
                  f'<rect x="{x + 40}" y="790" width="240" height="90" fill="#FFCF80" opacity=".35"/>')
        for k in range(5):
            cx = x + 70 + 45 * k
            etals += f'<rect x="{cx - 14}" y="{850 - 18 * (k % 3)}" width="28" height="{40 + 18 * (k % 3)}" rx="4" fill="{random.choice(["#E9D7B4", "#C9A46A", "#E07A5F", "#81B29A"])}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{defs}<rect width="{W}" height="{H}" fill="url(#ciel)"/>{etoiles}{mur}{tours}{sol}{guirlandes}{etals}</svg>'


def rendu(svg, sortie):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        pg.screenshot(path=str(sortie), type='jpeg', quality=92)
        b.close()


if __name__ == '__main__':
    rendu(village(), ICI / 'photos/village-bougies-nuit-illustration.jpg')
    rendu(chateau(), ICI / 'photos/chateau-marche-noel-illustration.jpg')
    import subprocess
    subprocess.run(['python3', str(ICI / 'auteur.py'), str(ICI / 'photos/village-bougies-nuit-illustration.jpg'),
                    str(ICI / 'photos/chateau-marche-noel-illustration.jpg')])
