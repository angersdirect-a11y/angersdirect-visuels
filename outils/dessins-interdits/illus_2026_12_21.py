"""Illustration originale 1600x1066 : scène de théâtre, rideaux rouges, décor de désert la nuit (dunes, lune, coupoles).
Usage : python3 illus_2026_12_21.py  -> photos/scene-conte-orient-illustration.jpg"""
import math, pathlib, random
from playwright.sync_api import sync_playwright
random.seed(4)
W, H = 1600, 1066
et = ''.join(f'<circle cx="{random.uniform(230,1370):.0f}" cy="{random.uniform(90,520):.0f}" r="{random.choice([1.5,2,2.6,3.4])}" fill="#FFF3CF" opacity="{random.uniform(.5,1):.2f}"/>' for _ in range(130))
def tour(x, y, w, h, c):
    r = w * .62
    cy = y
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
            f'<path d="M{x-w*.5} {cy} C{x-r*1.35} {cy-r*.9} {x-r*.35} {cy-r*1.25} {x} {cy-r*2.05} C{x+r*.35} {cy-r*1.25} {x+r*1.35} {cy-r*.9} {x+w*.5} {cy}Z" fill="{c}"/>'
            f'<rect x="{x-2}" y="{cy-r*2.05-26}" width="4" height="30" fill="#F2B84B"/>'
            + f'<path d="M{x-w*.13} {y+h*.42} v-{w*.24} a{w*.13} {w*.13} 0 0 1 {w*.26} 0 v{w*.24}z" fill="#FFC95C"/>')
ville = ''.join(tour(*t) for t in [(560,560,90,230,'#2A1E55'),(690,500,130,290,'#33246A'),(850,430,190,360,'#3D2A7C'),(1010,510,120,280,'#33246A'),(1130,575,86,215,'#2A1E55')])
def pli(x0, x1, sens):
    n, out = 7, ''
    for i in range(n):
        a = x0 + (x1 - x0) * i / n; b = x0 + (x1 - x0) * (i + 1) / n
        out += f'<path d="M{a} 0 H{b} C{b+sens*30} 350 {b-sens*22} 640 {b+sens*8} 905 H{a+sens*8} C{a-sens*22} 640 {a+sens*30} 350 {a} 0Z" fill="url(#p)"/>'
    return out
lamb = ''.join(f'<path d="M{x} 0 H{x+200} V70 Q{x+100} 170 {x} 70Z" fill="url(#l)"/><path d="M{x} 70 Q{x+100} 170 {x+200} 70" fill="none" stroke="#F2B84B" stroke-width="7"/>' for x in range(0, 1600, 200))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs>
<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1240"/><stop offset=".55" stop-color="#3A2A80"/><stop offset=".85" stop-color="#C2587A"/></linearGradient>
<linearGradient id="p"><stop offset="0" stop-color="#5E0A18"/><stop offset=".45" stop-color="#C6263C"/><stop offset="1" stop-color="#6E0D1D"/></linearGradient>
<linearGradient id="l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E0D1D"/><stop offset="1" stop-color="#C6263C"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98142"/><stop offset="1" stop-color="#5B3014"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#FFF3CF" stop-opacity=".55"/><stop offset="1" stop-color="#FFF3CF" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#n)"/>{et}
<circle cx="455" cy="280" r="190" fill="url(#h)"/><circle cx="455" cy="280" r="74" fill="#FFF3CF"/><circle cx="435" cy="262" r="11" fill="#EBDCAE"/><circle cx="477" cy="302" r="15" fill="#EBDCAE"/>
{ville}
<path d="M0 790 C300 690 520 760 800 742 S1300 700 1600 800 V950 H0Z" fill="#B5683F"/><path d="M0 850 C360 760 640 860 960 806 S1400 800 1600 850 V960 H0Z" fill="#8C4630"/>
<rect y="895" width="{W}" height="171" fill="url(#s)"/>{''.join(f'<line x1="{800+(i-12)*70}" y1="895" x2="{800+(i-12)*150}" y2="1066" stroke="#3E1F0C" stroke-width="3" opacity=".5"/>' for i in range(25))}
<ellipse cx="800" cy="985" rx="520" ry="60" fill="#FFE2A0" opacity=".28"/>
{pli(-20,330,1)}{pli(1270,1620,-1)}{lamb}</svg>'''
out = pathlib.Path(__file__).parent / 'photos/scene-conte-orient-illustration.jpg'
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': W, 'height': H})
    g.set_content(f'<body style="margin:0">{svg}</body>'); g.screenshot(path=str(out), type='jpeg', quality=92); b.close()
print('ok', out)
