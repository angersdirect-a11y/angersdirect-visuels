"""Visuel TikTok 1080x1920 : photo plein cadre, texte hors des boutons (droite) et de la légende (bas)."""
import sys, pathlib
R=pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/'outils'))
from visuel import COULEURS, BLOC, ACCENTS, polices, ICI
from playwright.sync_api import sync_playwright
import auteur
BC="font-family:'Barlow Condensed';font-weight:700;"
h=f'''<!doctype html><meta charset=utf-8><style>{polices()}body{{margin:0}}</style>
<div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#0F1B2D;font-family:Barlow;color:#fff">
<img src="file://{R}/outils/sel/silhouettes-theatre-rideau-rouge.jpg" style="position:absolute;height:1920px;left:-920px;top:-190px">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,22,38,.55) 0%,rgba(13,22,38,0) 20%,rgba(13,22,38,0) 36%,rgba(15,27,45,.88) 56%,#0F1B2D 72%)"></div>
<img src="file://{ICI}/assets/logo_blanc.png" style="position:absolute;left:72px;top:190px;width:230px">
<div style="position:absolute;left:72px;width:830px;top:850px;display:flex;flex-direction:column;align-items:flex-start">
<div style="padding:6px 22px;background:{COULEURS['CULTURE']};transform:skewX(-12deg);margin-bottom:22px"><div style="transform:skewX(12deg);{BC}font-size:36px;letter-spacing:1px">CULTURE</div></div>
<div style="{BC}font-size:100px;line-height:1.02">Du théâtre d'impro aux P'tites Folies d'Angers</div>
<div style="margin-top:28px;padding:10px 34px;margin-left:8px;background:{BLOC};transform:skewX(-12deg)"><div style="transform:skewX(12deg);{BC}font-size:58px">DIMANCHE 10 JANVIER · 17H</div></div>
<div style="margin-top:28px;font-weight:500;font-size:38px;line-height:1.35">1h30 d'improvisation avec Impro'Explo<br><span style="color:{ACCENTS['CULTURE']}">Participation libre, réservation conseillée</span><br>24 avenue Pasteur, à Angers</div>
<div style="margin-top:18px;font-weight:500;font-size:30px;letter-spacing:1px;color:#C9D3E0">angersdirect.fr</div>
</div></div>'''
t=pathlib.Path('/tmp/tk.html');t.write_text(h);o=pathlib.Path(__file__).with_name('improfolies-tiktok.jpg')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///tmp/tk.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.screenshot(path=str(o),type='jpeg',quality=93);b.close()
auteur.signer(str(o))
