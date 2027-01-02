"""Reel ALERTE INFO (1080x1920) : mêmes animations et carte de fin que outils/video.py, habillage de outils/alerte.py (modèle info)."""
import json, pathlib, runpy, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'outils'))
import video
from video import anim, bleu, e, NUIT, FONDU
ROUGE = '#E5322D'


def scene(s, t0, d):
    lignes = ''.join(f'<div style="border-left:7px solid {ROUGE};padding:4px 0 4px 28px;margin-top:30px;font-weight:500;font-size:44px;line-height:1.3;color:#E3E8EF;{anim("monte", t0 + .6 + .25 * i, .6)}">{e(l)}</div>'
                     for i, l in enumerate(s.get('lignes', [])))
    gros = (f'<div style="font-family:\'Barlow Condensed\';font-weight:700;font-size:{s.get("taille", 210)}px;line-height:1;margin-bottom:26px;{anim("monte", t0 + .25, .6)}">{e(s["chiffre"])}</div>'
            if s.get('chiffre') else '')
    return f'''<div class="scene" style="background:{NUIT};{anim("entree", t0, FONDU, "linear")}">
<div style="position:absolute;left:-270px;top:-480px;width:1620px;height:1152px;background:radial-gradient(ellipse at 50% 40%,rgba(120,180,255,.22) 0%,rgba(60,120,220,.10) 38%,rgba(15,27,45,0) 70%)"></div>
<div style="position:absolute;left:90px;top:330px;display:flex;align-items:center;gap:18px"><div style="width:26px;height:26px;border-radius:50%;background:{ROUGE};box-shadow:0 0 0 10px rgba(229,50,45,.25)"></div>
<div style="font-family:'Barlow Condensed';font-weight:700;font-size:44px;letter-spacing:6px">ALERTE INFO</div></div>
<div style="position:absolute;left:90px;right:180px;top:410px;height:2px;background:rgba(255,255,255,.18)"></div>
<div style="position:absolute;left:90px;right:180px;top:470px">
<div style="display:inline-block;background:{ROUGE};padding:4px 26px;transform:skewX(-12deg);margin-bottom:44px;{anim("tag", t0 + .1, .5)}"><div style="transform:skewX(12deg);font-family:'Barlow Condensed';font-weight:600;font-size:38px;letter-spacing:2px">{e(s["tag"])}</div></div>
{gros}<div style="font-family:'Barlow Condensed';font-weight:700;font-size:{92 if gros else 112}px;line-height:1.05;{anim("monte", t0 + .4, .6)}">{bleu(s["titre"])}</div>{lignes}</div></div>'''


video.scene_texte = scene
video.main()
