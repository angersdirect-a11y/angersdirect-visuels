"""Visuels sport Angers Direct : score final, classement, calendrier, jour de match (story et paysage).

Usage : python3 outils/sport.py fiche.json sortie.png
Polices : cd outils && npm i --silent (une fois par session).
Logos : outils/logos/<slug>.png (PNG transparent). Sans fichier, un badge avec les initiales est affiché.

Fiches (exemples complets dans outils/exemples/) :
  sport (facultatif : football, hockey, basket, handball ou roller, choisit la photo de fond) ; competition (facultatif, défaut « Ligue 1 » ; ex. « Ligue Magnus », « Nationale 1 ») et journee (« 8e journée », sans le nom de la compétition)
  score       : (entete facultatif, défaut « SCORE FINAL », ex. « EN DIRECT » ou « FIN DU 1ER TIERS » pour un live) (score_story = même fiche en story pleine page 1080x1920) journee, dom{nom,logo}, ext{nom,logo}, score[a,b], buteurs_dom[], buteurs_ext[], stats[{label,dom,ext,vdom,vext}] (facultatif), pied
  classement  : titre, sous_titre, lignes[{rang,nom,logo,diff,j,pts,surligne}]
  calendrier  : mois ("d'octobre"), matchs[{date,adversaire,logo,domicile(bool),lieu,heure}], pied
  jdm_story / jdm_paysage / jdm_post (1080x1350, fil Instagram) : entete (facultatif, défaut « JOUR DE MATCH », ex. « NOUVEL HORAIRE »), journee, dom{nom,logo}, ext{nom,logo}, date, heure, stade, diffusion (facultatif), live (facultatif, défaut true : false retire « Live texte sur angersdirect.fr »)
Les valeurs non vérifiées ne doivent jamais être inventées : laisser une liste vide plutôt.
"""
import html, json, pathlib, sys
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).resolve().parent
FONTS = ICI / 'node_modules/@fontsource'
BLEU = '#5AB6F1'
BC = "font-family:'Barlow Condensed'"


def e(t):
    return html.escape(str(t))


def polices():
    __import__('charte').verifier_polices(FONTS)
    out = ''
    for fam, d, ws in [('Barlow', 'barlow', [400, 500, 600]), ('Barlow Condensed', 'barlow-condensed', [600, 700])]:
        for w in ws:
            out += f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{FONTS}/{d}/files/{d}-latin-{w}-normal.woff2') format('woff2');}}\n"
    return out


ALIAS = {'angers': 'angers-sco', 'sco': 'angers-sco', 'auxerre': 'aj-auxerre', 'brest': 'stade-brestois',
         'havre': 'le-havre-ac', 'le mans': 'le-mans-fc', 'lens': 'rc-lens', 'lille': 'losc-lille', 'losc': 'losc-lille',
         'lorient': 'fc-lorient', 'lyon': 'olympique-lyonnais', 'lyonnais': 'olympique-lyonnais',
         'marseille': 'olympique-de-marseille', 'monaco': 'as-monaco', 'nice': 'ogc-nice', 'paris fc': 'paris-fc',
         'saint-germain': 'paris-saint-germain', 'psg': 'paris-saint-germain', 'strasbourg': 'rc-strasbourg',
         'toulouse': 'toulouse-fc', 'troyes': 'estac-troyes', 'estac': 'estac-troyes', 'rennes': 'stade-rennais',
         'rennais': 'stade-rennais'}
ALIAS_AUTRES = {'ducs': 'ducs-angers', 'étoile angers': 'eab', 'eab': 'eab'}
ALIAS_SPORT = {'handball': {'lanester': 'lanester-handball', 'tremblay': 'tremblay-handball', 'molsheim': 'molsheim-handball', 'sco': 'sco-handball', 'angers': 'sco-handball', 'belfort': 'belfort-handball', 'paris': 'psg-handball', 'psg': 'psg-handball', 'saint-germain': 'psg-handball'},
               'hockey': {'angers': 'ducs-angers', 'rouen': 'rouen-dragons', 'chamonix': 'chamonix-pionniers', 'nice': 'nice-aigles', 'amiens': 'amiens-gothiques', 'anglet': 'anglet-hormadi', 'bordeaux': 'bordeaux-boxers', 'briançon': 'briancon-diables-rouges', 'briancon': 'briancon-diables-rouges', 'cergy': 'cergy-jokers', 'gap': 'gap-rapaces', 'grenoble': 'grenoble-bruleurs-de-loups', 'marseille': 'marseille-spartiates'},
               'roller': {'hawks': 'hawks-angers', 'angers': 'hawks-angers', 'aiglons': 'valence-aiglons', 'valence': 'valence-aiglons'},
               'basket': {'angers': 'eab', 'vitré': 'aurore-vitre-basket', 'vitre': 'aurore-vitre-basket', 'tarbes': 'union-tarbes-lourdes', 'rennes': 'union-rennes-basket', 'challans': 'challans', 'sables': 'les-sables-basket', 'lorient': 'cep-lorient-basket', 'tours': 'tours-metropole-basket', 'bordeaux': 'jsa-bordeaux-basket', 'jsa': 'jsa-bordeaux-basket'}}
CTX = {'foot': True, 'fond': 'stade-tribunes.jpg', 'sport': 'football'}


def trouver_slug(nom):
    n = nom.lower()
    table = {**(ALIAS if CTX['foot'] else {}), **ALIAS_SPORT.get(CTX['sport'], {}), **ALIAS_AUTRES}
    for cle in sorted(table, key=len, reverse=True):
        if cle in n:
            return table[cle]
    return ''


# Règle de Valentin (20 nov. 2026) : jamais de score ni d'affiche de match publiés sans logo.
# Tout club sans fichier dans outils/logos/ est noté ici ; main() refuse alors de produire le visuel.
MANQUANTS = set()


# Logos très hauts (écusson vertical) : agrandis pour remplir le rond comme les autres.
ECHELLE = {'tours-metropole-basket': 1.22, 'molsheim-handball': 1.15}


def logo(slug, nom, taille):
    slug = slug or trouver_slug(nom)
    f = ICI / 'logos' / f'{slug}.png'
    if slug and f.exists():
        taille = int(taille * ECHELLE.get(slug, 1))
        return f'<img src="file://{f}" style="width:{taille}px;height:{taille}px;object-fit:contain">'
    MANQUANTS.add(nom)
    init = ''.join(w[0] for w in nom.replace('-', ' ').split() if w[0].isalpha())[:3].upper()
    return f'<div style="{BC};font-weight:700;font-size:{int(taille*0.42)}px;color:#3B4656">{e(init)}</div>'


def rond(slug, nom, d):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:#FFFFFF;display:flex;align-items:center;justify-content:center;box-sizing:border-box;'
            f'border:{max(4, d//40)}px solid #FFFFFF;box-shadow:inset 0 0 0 {max(6, d//30)}px #1F2B3B">{logo(slug, nom, int(d*0.62))}</div>')


def fond(w, h, photo=True):
    """Fond bleu nuit, photo du stade qui apparaît en dégradé dans le bas, voile sombre par-dessus."""
    p = ICI / 'photos' / CTX['fond']
    ph = int(h * 0.62)
    img = (f'<img src="file://{p}" style="position:absolute;left:-20px;bottom:-10px;width:{w+40}px;height:{ph}px;object-fit:cover;object-position:center 40%;'
           f'filter:blur(3px) grayscale(0.4) brightness(0.85);-webkit-mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,0.55) 40%,#000 75%);mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,0.55) 40%,#000 75%)">'
           f'<div style="position:absolute;left:0;right:0;bottom:0;height:{ph}px;background:linear-gradient(180deg,rgba(15,27,45,0.66) 0%,rgba(11,20,34,0.72) 100%)"></div>') if photo else ''
    return (f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0D1626 0%,#16233A 55%,#0F1B2D 100%)"></div>{img}')


def entete(w, tag, rouge=False, top=70):
    bg = '#E53935' if rouge else '#FFFFFF'
    col = '#FFFFFF' if rouge else '#0F1B2D'
    return (f'<img src="file://{ICI}/assets/logo_blanc.png" style="position:absolute;left:72px;top:{top}px;width:196px">'
            f'<div style="position:absolute;right:72px;top:{top+8}px;padding:6px 26px;background:{bg};transform:skewX(-12deg)">'
            f'<div style="transform:skewX(12deg);{BC};font-weight:600;font-size:38px;letter-spacing:2px;color:{col}">{e(tag)}</div></div>')


def score(f, H=1350):
    """Score final ; H=1920 donne la story pleine page (même contenu, centré, fond jusqu'aux bords)."""
    a, b = f['score']
    dy = (H - 1350) // 2
    def buts(l, align):
        return ''.join(f'<div style="text-align:{align}">{e(x)}</div>' for x in l)
    stats = ''
    y = f.get('stats_y', 940)  # plus bas quand un club a 5 buteurs ou plus
    for s in f.get('stats', []):
        tot = (s['vdom'] + s['vext']) or 1
        wl, wr = int(460 * s['vdom'] / tot), int(460 * s['vext'] / tot)
        stats += f'''<div style="position:absolute;left:70px;right:70px;top:{y}px;display:flex;justify-content:space-between;align-items:center">
<div style="{BC};font-weight:600;font-size:42px">{e(s['dom'])}</div><div style="font-size:28px;letter-spacing:3px;color:{BLEU}">{e(s['label'])}</div><div style="{BC};font-weight:600;font-size:42px">{e(s['ext'])}</div></div>
<div style="position:absolute;left:70px;top:{y+56}px;width:460px;height:9px;background:#2A3646"></div><div style="position:absolute;left:{530-wl}px;top:{y+56}px;width:{wl}px;height:9px;background:#FFFFFF"></div>
<div style="position:absolute;left:550px;top:{y+56}px;width:460px;height:9px;background:#2A3646"></div><div style="position:absolute;left:550px;top:{y+56}px;width:{wr}px;height:9px;background:#D3D5D9"></div>'''
        y += 92
    return f'''<div style="width:1080px;height:{H}px;position:relative;overflow:hidden;font-family:Barlow;color:#FFFFFF">{fond(1080,H)}<div style="position:absolute;left:0;top:{dy}px;width:1080px;height:1350px">{entete(1080,f.get('entete','SCORE FINAL'),True)}
<div style="position:absolute;left:0;right:0;top:272px;text-align:center;font-size:34px;letter-spacing:4px;color:{BLEU}">{e(f.get('competition', 'Ligue 1')).upper()}{(' · ' + e(f['journee']).upper()) if f.get('journee') else ''}</div>
<div style="position:absolute;left:0;right:0;top:346px;height:282px;background:rgba(255,255,255,0.10);border-top:2px solid rgba(255,255,255,0.4);border-bottom:2px solid rgba(255,255,255,0.4)"></div>
<div style="position:absolute;left:44px;top:369px">{rond(f['dom'].get('logo'),f['dom']['nom'],236)}</div>
<div style="position:absolute;right:44px;top:369px">{rond(f['ext'].get('logo'),f['ext']['nom'],236)}</div>
<div style="position:absolute;left:330px;top:366px;width:420px;height:240px;background:#111C2C;transform:skewX(-8deg);display:flex;align-items:center;justify-content:center"><div style="transform:skewX(8deg);{BC};font-weight:700;font-size:{200 if len(f'{a}{b}') <= 2 else (140 if len(f'{a}{b}') <= 4 else 110)}px;line-height:1;white-space:nowrap">{a} - {b}</div></div>
<div style="position:absolute;left:56px;top:652px;{BC};font-weight:600;font-size:46px">{e(f['dom']['nom'])}</div>
<div style="position:absolute;right:75px;top:652px;{BC};font-weight:600;font-size:46px">{e(f['ext']['nom'])}</div>
<div style="position:absolute;left:70px;right:70px;top:746px;height:2px;background:rgba(255,255,255,0.25)"></div>
<div style="position:absolute;left:90px;top:782px;font-size:32px;line-height:1.6">{buts(f.get('buteurs_dom',[]),'left')}</div>
<div style="position:absolute;right:90px;top:782px;font-size:32px;line-height:1.6">{buts(f.get('buteurs_ext',[]),'right')}</div>
{stats}
<div style="position:absolute;left:0;right:0;top:1240px;text-align:center;font-size:32px;color:{BLEU}">{e(f.get('pied','Le résumé et les réactions sur angersdirect.fr'))}</div></div></div>'''


def classement(f):
    rows = ''
    y = 370
    for i, l in enumerate(f['lignes']):
        hi = l.get('surligne')
        bg = '#E6E9EE' if hi else ('rgba(255,255,255,0.07)' if i % 2 == 0 else 'rgba(255,255,255,0.03)')
        col = '#0F1B2D' if hi else '#FFFFFF'
        rows += f'''<div style="position:absolute;left:56px;right:56px;top:{y}px;height:46px;background:{bg};border-radius:{10 if hi else 0}px;color:{col};{BC};font-weight:600;font-size:28px">
<div style="position:absolute;left:24px;width:40px;top:6px;text-align:center">{l['rang']}</div>
<div style="position:absolute;left:86px;top:5px;width:36px;height:36px;border-radius:50%;background:#FFFFFF;display:flex;align-items:center;justify-content:center">{logo(l.get('logo'),l['nom'],28)}</div>
<div style="position:absolute;left:149px;top:6px">{e(l['nom'])}</div>
<div style="position:absolute;right:264px;top:6px">{e(l['diff'])}</div>
<div style="position:absolute;right:150px;width:60px;top:6px;text-align:center">{l['j']}</div>
<div style="position:absolute;right:30px;width:60px;top:6px;text-align:center">{l['pts']}</div></div>'''
        y += 49.5
    return f'''<div style="width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Barlow;color:#FFFFFF">
<div style="position:absolute;inset:0;background:#0F1B2D"></div><div style="position:absolute;inset:0;background:rgba(255,255,255,0.05);clip-path:polygon(100% 260px,100% 100%,850px 100%)"></div>
{entete(1080,'CLASSEMENT')}
<div style="position:absolute;left:70px;top:196px;{BC};font-weight:700;font-size:96px;line-height:1">{e(f.get('titre','Ligue 1'))}</div>
<div style="position:absolute;left:72px;top:292px;font-size:32px;color:{BLEU}">{e(f['sous_titre'])}</div>
<div style="position:absolute;right:320px;top:336px;font-size:22px;letter-spacing:2px;color:{BLEU}">DIFF.</div>
<div style="position:absolute;right:206px;width:60px;top:336px;text-align:center;font-size:22px;color:{BLEU}">J</div>
<div style="position:absolute;right:86px;width:60px;top:336px;text-align:center;font-size:22px;letter-spacing:2px;color:{BLEU}">PTS</div>
{rows}
</div>'''  # jamais de source affichée sur un visuel


def calendrier(f):
    rows = ''
    y = 440
    for m in f['matchs'][:5]:
        pre = 'vs' if m['domicile'] else 'à'
        sous = ('Domicile · ' if m['domicile'] else 'Extérieur · ') + m['lieu']
        rows += f'''<div style="position:absolute;left:70px;right:70px;top:{y}px;height:140px;border-radius:16px;background:rgba(255,255,255,0.07)">
<div style="position:absolute;left:30px;top:30px;width:160px;height:80px;background:#FFFFFF;transform:skewX(-12deg);display:flex;align-items:center;justify-content:center"><div style="transform:skewX(12deg);{BC};font-weight:600;font-size:34px;color:#0F1B2D">{e(m['date'])}</div></div>
<div style="position:absolute;left:208px;top:28px">{rond(m.get('logo'),m['adversaire'],84)}</div>
<div style="position:absolute;left:312px;top:26px;{BC};font-weight:600;font-size:42px">{pre} {e(m['adversaire'])}</div>
<div style="position:absolute;left:313px;top:82px;font-size:26px;color:#A7B0BD">{e(sous)}</div>
<div style="position:absolute;right:30px;top:44px;{BC};font-weight:600;font-size:46px;color:{BLEU}">{e(m['heure'])}</div></div>'''
        y += 158
    return f'''<div style="width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Barlow;color:#FFFFFF">{fond(1080,1350)}{entete(1080,'CALENDRIER')}
<div style="position:absolute;left:70px;top:206px;{BC};font-weight:700;font-size:96px;line-height:1.02">Les matchs<br><span style="color:{BLEU}">{e(f['mois'])}</span></div>
{rows}
<div style="position:absolute;left:0;right:0;top:1276px;text-align:center;font-size:26px;color:#A7B0BD">{e(f.get('pied','Horaires sous réserve · angersdirect.fr'))}</div></div>'''


def pied_jdm(f):
    parts = (['Diffusion : ' + f['diffusion']] if f.get('diffusion') else []) + (['Live texte sur angersdirect.fr'] if f.get('live', True) else [])
    return ' · '.join(parts)


def jdm(f, paysage, post=False):
    if post:
        W, H, d, cy = 1080, 1350, 300, 400
        lx, rx = 110, 670
    elif paysage:
        W, H, d, cy = 1920, 1080, 380, 297
        lx, rx = 233, 1307
    else:
        W, H, d, cy = 1080, 1920, 354, 590
        lx, rx = 93, 633
    top = 70 if (paysage or post) else 230
    band_h = d + 20
    vs_w, vs_h = (180, 172) if paysage else (130, 140) if post else (150, 160)
    infos = (f'''<div style="position:absolute;left:0;right:0;top:826px;text-align:center;{BC};font-weight:700;font-size:72px">{e(f['date'])} · {e(f['heure'])}</div>
<div style="position:absolute;left:0;right:0;top:914px;text-align:center;font-size:32px;color:#D3D5D9">{e(f['stade'])}{' · Live sur angersdirect.fr' if f.get('live', True) else ''}</div>''' if paysage else
             f'''<div style="position:absolute;left:0;right:0;top:1238px;text-align:center;{BC};font-weight:700;font-size:72px">{e(f['date'])}</div>
<div style="position:absolute;left:0;right:0;top:1326px;text-align:center;{BC};font-weight:700;font-size:116px;line-height:1">{e(f['heure'])}</div>
<div style="position:absolute;left:0;right:0;top:1468px;text-align:center;font-size:34px">{e(f['stade'])}</div>
<div style="position:absolute;left:0;right:0;top:1520px;text-align:center;font-size:28px;color:#D3D5D9">{e(pied_jdm(f))}</div>''')
    if post:
        infos = f'''<div style="position:absolute;left:0;right:0;top:850px;text-align:center;{BC};font-weight:700;font-size:68px">{e(f['date'])}</div>
<div style="position:absolute;left:0;right:0;top:930px;text-align:center;{BC};font-weight:700;font-size:112px;line-height:1">{e(f['heure'])}</div>
<div style="position:absolute;left:0;right:0;top:1075px;text-align:center;font-size:34px">{e(f['stade'])}</div>
<div style="position:absolute;left:0;right:0;top:1127px;text-align:center;font-size:28px;color:#D3D5D9">{e(pied_jdm(f))}</div>'''
    ny = cy + band_h + 22
    nm = 60 if post else 0  # fil Instagram : noms longs (« Angers SCO Handball ») sur une ligne
    # Formats 1080 de large : un nom long (« Jokers de Cergy-Pontoise ») réduit sa taille pour ne pas toucher le bord.
    def tn(nom):
        return 48 if W > 1080 or len(nom) <= 20 else max(36, int(48 * 20 / len(nom)))
    return f'''<div style="width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:Barlow;color:#FFFFFF">{fond(W,H)}{entete(W,f.get('entete','JOUR DE MATCH'),False,top)}
<div style="position:absolute;left:0;right:0;top:{cy-80}px;text-align:center;font-size:34px;letter-spacing:4px;color:{BLEU}">{e(f.get('competition', 'Ligue 1')).upper()}{(' · ' + e(f['journee']).upper()) if f.get('journee') else ''}</div>
<div style="position:absolute;left:0;right:0;top:{cy-8}px;height:{band_h}px;background:rgba(255,255,255,0.10);border-top:2px solid rgba(255,255,255,0.4);border-bottom:2px solid rgba(255,255,255,0.4)"></div>
<div style="position:absolute;left:{lx}px;top:{cy}px">{rond(f['dom'].get('logo'),f['dom']['nom'],d)}</div>
<div style="position:absolute;left:{rx}px;top:{cy}px">{rond(f['ext'].get('logo'),f['ext']['nom'],d)}</div>
<div style="position:absolute;left:{W//2 - vs_w//2}px;top:{cy + d//2 - vs_h//2}px;width:{vs_w}px;height:{vs_h}px;background:#FFFFFF;transform:skewX(-12deg);display:flex;align-items:center;justify-content:center"><div style="transform:skewX(12deg);{BC};font-weight:700;font-size:{int(vs_h*0.72)}px;color:#0F1B2D">VS</div></div>
<div style="position:absolute;left:{lx-nm}px;width:{d+2*nm}px;top:{ny}px;text-align:center;{BC};font-weight:600;font-size:{tn(f['dom']['nom'])}px;white-space:nowrap">{e(f['dom']['nom'])}</div>
<div style="position:absolute;left:{rx-nm}px;width:{d+2*nm}px;top:{ny}px;text-align:center;{BC};font-weight:600;font-size:{tn(f['ext']['nom'])}px;white-space:nowrap">{e(f['ext']['nom'])}</div>
{infos}</div>'''


TYPES = {'score': (score, 1080, 1350), 'score_story': (lambda f: score(f, 1920), 1080, 1920), 'classement': (classement, 1080, 1350), 'calendrier': (calendrier, 1080, 1350),
         'jdm_story': (lambda f: jdm(f, False), 1080, 1920), 'jdm_paysage': (lambda f: jdm(f, True), 1920, 1080),
         'jdm_post': (lambda f: jdm(f, False, True), 1080, 1350)}


def main():
    fiche = json.load(open(sys.argv[1]))
    comp = fiche.get('competition', 'Ligue 1')
    CTX['foot'] = comp.lower().startswith('ligue 1')
    sport = fiche.get('sport', 'football' if CTX['foot'] else '')
    CTX['sport'] = sport
    CTX['fond'] = fiche.get('fond') or {'hockey': 'patinoire.jpg', 'basket': 'basket.jpg', 'handball': 'basket.jpg', 'roller': 'basket.jpg'}.get(sport, 'stade-tribunes.jpg')
    sortie = pathlib.Path(sys.argv[2]).resolve()
    fn, W, H = TYPES[fiche['type']]
    page = f"<!doctype html><html><head><meta charset='utf-8'><style>{polices()}body{{margin:0}}</style></head><body>{fn(fiche)}</body></html>"
    if MANQUANTS:
        sys.exit("LOGO MANQUANT : " + ", ".join(sorted(MANQUANTS)) + ". Ajouter le logo dans outils/logos/ (et l'alias dans sport.py) "
                 "ou le demander à la rédaction. Règle : jamais de score ni d'affiche de match sans logo.")
    tmp = sortie.with_suffix('.html')
    tmp.write_text(page)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.goto('file://' + str(tmp))
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(sortie), clip={'x': 0, 'y': 0, 'width': W, 'height': H})
        __import__('auteur').signer(str(sortie))
        b.close()
    tmp.unlink()
    print('ok', sortie)


if __name__ == '__main__':
    main()
