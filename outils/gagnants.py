"""Visuels « gagnants d'un concours » Angers Direct : post 1080x1350 et story 1080x1920.

Même charte que le type « article » de visuel.py (photo en haut, bandeau bleu incliné,
carte blanche, étiquette de rubrique, titre Barlow Condensed) et que story_points.py.

Usage : python3 outils/gagnants.py fiche.json sortie-post.png sortie-story.png
Fiche : {"photo": "...", "bloc": "LES GAGNANTS", "rubrique": "CONCOURS", "titre": "...",
         "gagnants": ["P. Dupont", ...], "texte": "..."}
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
from visuel import BLOC, COULEURS, ACCENTS, polices, e, ICI


def lignes(f, fond, bord, couleur_nom, rond, pad=14):
    return ''.join(
        f'''<div style="display:flex;align-items:center;gap:20px;padding:{pad}px 22px;background:{fond};border:2px solid {bord};border-radius:8px">
<div style="flex:0 0 46px;height:46px;border-radius:50%;background:{rond};display:flex;align-items:center;justify-content:center;font-family:'Barlow Condensed';font-weight:700;font-size:30px;color:#FFFFFF">{i}</div>
<div style="font-family:'Barlow Condensed';font-weight:700;font-size:44px;line-height:1;color:{couleur_nom}">{e(n)}</div></div>'''
        for i, n in enumerate(f['gagnants'], 1))


def post(f):
    couleur = COULEURS.get(f['rubrique'].upper(), COULEURS['ACTU'])
    photo = __import__('photo_reelle').verifier(f['photo'])
    long = len(f['gagnants']) > 6  # liste longue : photo plus courte et lignes resserrées
    d = 100 if long else 0
    noms = lignes(f, '#F4F7FB', '#E1E7EF', '#0F1B2D', BLOC, 10 if long else 18)
    return f'''<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:#FFFFFF;font-family:Barlow;color:#0F1B2D">
<img src="file://{photo}" style="position:absolute;left:0;top:0;width:1080px;height:{540 - d}px;object-fit:cover;object-position:{f.get('cadrage', '50% 40%')}">
<div style="position:absolute;left:0;top:{475 - d}px;height:120px;box-sizing:border-box;padding:0 70px 0 72px;background:{BLOC};clip-path:polygon(0 0,100% 0,calc(100% - 30px) 100%,0 100%);display:flex;align-items:center;font-family:'Barlow Condensed';font-weight:700;font-size:76px;line-height:1;color:#FFFFFF">{e(f['bloc'])}</div>
<div style="position:absolute;left:72px;right:72px;top:{640 - d}px;display:flex;flex-direction:column;align-items:flex-start;gap:22px">
<div style="padding:6px 22px;background:{couleur};transform:skewX(-12deg)"><div style="transform:skewX(12deg);font-family:'Barlow Condensed';font-weight:600;font-size:34px;letter-spacing:1px;color:#FFFFFF">{e(f['rubrique'].upper())}</div></div>
<div style="font-family:'Barlow Condensed';font-weight:700;font-size:58px;line-height:1.06">{e(f['titre']).replace('-', '\u2011')}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;width:100%">{noms}</div>
<div style="font-size:28px;line-height:1.45;color:#3B4656">{e(f['texte'])}</div></div>
<img src="file://{ICI}/assets/logo_bleu.png" style="position:absolute;left:72px;top:1222px;width:146px">
<div style="position:absolute;right:70px;top:1240px;font-size:26px;letter-spacing:1px;color:#3B4656">angersdirect.fr</div></div>'''


def story(f):
    couleur = COULEURS.get(f['rubrique'].upper(), COULEURS['ACTU'])
    accent = ACCENTS.get(f['rubrique'].upper(), ACCENTS['ACTU'])
    photo = __import__('photo_reelle').verifier(f['photo'])
    noms = lignes(f, 'rgba(255,255,255,0.08)', 'rgba(255,255,255,0.16)', '#FFFFFF', BLOC)
    colonnes = '1fr 1fr' if len(f['gagnants']) > 6 else '1fr'
    return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#0F1B2D;font-family:Barlow;color:#FFFFFF">
<img src="file://{photo}" style="position:absolute;left:0;top:0;width:1080px;height:900px;object-fit:cover;object-position:{f.get('cadrage', '50% 40%')}">
<div style="position:absolute;left:0;top:0;width:1080px;height:900px;background:linear-gradient(180deg,rgba(13,22,38,0.6) 0%,rgba(13,22,38,0) 30%,rgba(13,22,38,0) 55%,#0F1B2D 100%)"></div>
<img src="file://{ICI}/assets/logo_blanc.png" style="position:absolute;left:72px;top:250px;width:210px;filter:drop-shadow(0 2px 10px rgba(0,0,0,0.6))">
<div style="position:absolute;left:72px;right:72px;top:{700 if len(f['gagnants']) > 6 else 610}px;display:flex;flex-direction:column;align-items:flex-start">
<div style="padding:6px 22px;background:{couleur};transform:skewX(-12deg);margin-bottom:24px"><div style="transform:skewX(12deg);font-family:'Barlow Condensed';font-weight:600;font-size:34px;letter-spacing:1px">{e(f['rubrique'].upper())}</div></div>
<div style="font-family:'Barlow Condensed';font-weight:700;font-size:96px;line-height:1;color:{accent}">{e(f['bloc'].capitalize())}</div>
<div style="font-family:'Barlow Condensed';font-weight:700;font-size:66px;line-height:1.04;margin:10px 0 32px">{e(f['titre']).replace('-', '\u2011')}</div>
<div style="display:grid;grid-template-columns:{colonnes};gap:16px;width:100%">{noms}</div>
<div style="margin-top:34px;padding:26px 30px;background:{couleur};border-radius:6px;align-self:stretch">
<div style="font-weight:600;font-size:34px;line-height:1.3;color:#FFFFFF">{e(f['texte'])}</div></div></div>
<div style="position:absolute;right:72px;top:1760px;font-weight:500;font-size:28px;letter-spacing:1px;color:#C9D3E0">angersdirect.fr</div></div>'''


def rendre(corps, H, sortie):
    sortie = pathlib.Path(sortie).resolve()
    tmp = sortie.with_suffix('.html')
    tmp.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{polices()}body{{margin:0}}</style></head><body>{corps}</body></html>")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': H})
        pg.goto('file://' + str(tmp))
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(sortie), clip={'x': 0, 'y': 0, 'width': 1080, 'height': H})
        __import__('auteur').signer(str(sortie))
        b.close()
    tmp.unlink()
    print('ok', sortie)


if __name__ == '__main__':
    f = json.load(open(sys.argv[1]))
    rendre(post(f), 1350, sys.argv[2])
    if len(sys.argv) > 3:
        rendre(story(f), 1920, sys.argv[3])
