"""Illustration originale du 02/12/2026 (SVG dessiné par la rédaction, aucun droit tiers).
Usage : python3 outils/illus_2026_12_02.py  -> outils/photos/course-peres-noel-illustration.jpg
Rue de centre-ville la nuit, guirlandes, bonnets de Père Noël qui courent, arche d'arrivée.
"""
import pathlib, random
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent


def bonnet(x, y, s, rot):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            '<path d="M -60 0 Q -40 -110 40 -150 Q 70 -160 95 -120 Q 30 -100 60 0 Z" fill="#D7263D"/>'
            '<path d="M -60 0 Q -40 -110 40 -150 Q 10 -90 0 0 Z" fill="#B01E33" opacity=".55"/>'
            '<circle cx="98" cy="-118" r="24" fill="#FFFFFF"/>'
            '<rect x="-78" y="-14" width="156" height="40" rx="20" fill="#FFFFFF"/></g>')


def coureur(x, y, s, phase):
    # silhouette simple, bonnet rouge, tenue rouge
    jambe = 30 if phase else -30
    return (f'<g transform="translate({x},{y}) scale({s})" stroke-linecap="round">'
            f'<line x1="0" y1="40" x2="{jambe}" y2="110" stroke="#7A1222" stroke-width="22"/>'
            f'<line x1="0" y1="40" x2="{-jambe}" y2="105" stroke="#9E1A2C" stroke-width="22"/>'
            '<rect x="-24" y="-40" width="48" height="90" rx="22" fill="#D7263D"/>'
            '<rect x="-24" y="18" width="48" height="12" fill="#FFFFFF"/>'
            f'<line x1="-10" y1="-20" x2="{-40 if phase else 36}" y2="20" stroke="#D7263D" stroke-width="18"/>'
            f'<line x1="10" y1="-20" x2="{36 if phase else -40}" y2="10" stroke="#B01E33" stroke-width="18"/>'
            '<circle cx="0" cy="-66" r="24" fill="#F2C9A5"/>'
            '<path d="M -18 -60 Q 0 -30 18 -60 Q 10 -40 0 -38 Q -10 -40 -18 -60 Z" fill="#FFFFFF"/>'
            '<path d="M -26 -78 Q -6 -122 30 -116 Q 14 -98 26 -78 Z" fill="#D7263D"/>'
            '<circle cx="32" cy="-114" r="8" fill="#FFFFFF"/>'
            '<rect x="-28" y="-84" width="56" height="12" rx="6" fill="#FFFFFF"/></g>')


def scene():
    random.seed(12)
    s = '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000">'
    s += ('<defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1830"/>'
          '<stop offset="1" stop-color="#1E3A66"/></linearGradient>'
          '<radialGradient id="halo"><stop offset="0" stop-color="#FFE7A3" stop-opacity=".9"/>'
          '<stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient></defs>')
    s += '<rect width="1600" height="1000" fill="url(#ciel)"/>'
    # façades en tuffeau
    for x, w, h, c in [(0, 300, 620, '#C9B48E'), (290, 260, 540, '#D8C6A2'), (1060, 270, 560, '#D2BF99'), (1320, 280, 640, '#C4AE87')]:
        s += f'<rect x="{x}" y="{1000-h-160}" width="{w}" height="{h}" fill="{c}"/>'
        s += f'<polygon points="{x-10},{1000-h-160} {x+w/2},{1000-h-260} {x+w+10},{1000-h-160}" fill="#3B4A63"/>'
        for r in range(int((h - 80) / 120)):
            for k in range(2):
                fx = x + 50 + k * (w / 2)
                fy = 1000 - h - 120 + r * 120
                s += f'<rect x="{fx:.0f}" y="{fy}" width="{w/2-100:.0f}" height="78" rx="6" fill="{"#FFD36B" if (r+k) % 2 == 0 else "#33496B"}"/>'
    # guirlandes
    for gy in (150, 250):
        s += f'<path d="M 0 {gy} Q 800 {gy+120} 1600 {gy}" fill="none" stroke="#2C3E5C" stroke-width="3"/>'
        for i in range(41):
            t = i / 40
            x = 1600 * t
            y = gy + 120 * 4 * t * (1 - t) / 2 * 2 * 0.5 * 2
            col = random.choice(['#FFD36B', '#FF8FA3', '#8FD3FF', '#FFFFFF'])
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="url(#halo)" opacity=".5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{col}"/>'
    # chaussée
    s += '<rect y="840" width="1600" height="160" fill="#2A3346"/><rect y="836" width="1600" height="8" fill="#56627A"/>'
    for i in range(8):
        s += f'<rect x="{i*220+40}" y="915" width="120" height="10" rx="5" fill="#C9D3E0" opacity=".5"/>'
    # arche d'arrivée
    s += ('<rect x="560" y="430" width="34" height="420" fill="#1D5FD0"/><rect x="1006" y="430" width="34" height="420" fill="#1D5FD0"/>'
          '<rect x="540" y="400" width="520" height="90" rx="14" fill="#1D5FD0"/>'
          '<g fill="#FFFFFF">' + ''.join(f'<rect x="{570+i*40}" y="{418 + (i % 2) * 27}" width="27" height="27"/>' for i in range(12)) + '</g>')
    # flocons
    for _ in range(70):
        x, y, r = random.randint(0, 1600), random.randint(0, 820), random.choice([2, 3, 4])
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" opacity=".75"/>'
    # coureurs
    for x, y, sc, ph in [(250, 770, 1.15, 1), (430, 790, 1.3, 0), (700, 760, 1.0, 1), (880, 780, 1.2, 0), (1130, 770, 1.1, 1), (1330, 795, 1.35, 0), (1500, 760, 1.0, 1)]:
        s += coureur(x, y, sc, ph)
    s += bonnet(800, 330, 0.9, -6)
    s += '</svg>'
    return s


def rendre(svg, sortie, w=1600, h=1000):
    tmp = sortie.with_suffix('.html')
    tmp.write_text(f'<!doctype html><html><body style="margin:0">{svg}</body></html>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto('file://' + str(tmp))
        pg.screenshot(path=str(sortie), type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
        b.close()
    tmp.unlink()
    __import__('auteur').signer(str(sortie))
    print('ok', sortie)


if __name__ == '__main__':
    rendre(scene(), ICI / 'photos' / 'course-peres-noel-illustration.jpg')
