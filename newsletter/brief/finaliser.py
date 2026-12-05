"""Finalise le HTML d'un Brief généré : logo détouré (haut et bas), fond blanc, mode clair forcé,
photos du site laissées en URL directe, et bloc spécial optionnel ({DATE}/special.html) inséré après la une.
Usage : python3 generer_brief.py AAAA-MM-JJ && python3 finaliser.py AAAA-MM-JJ"""
import os, re, sys
D = sys.argv[1]
ici = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(ici, D, f"brief-{D}.html")
s = open(f).read()
RAW = f"https://raw.githubusercontent.com/angersdirect-a11y/angersdirect-visuels/main/newsletter/brief/{D}/"
s = s.replace(RAW + "https://", "https://")
T = "https://raw.githubusercontent.com/angersdirect-a11y/angersdirect-visuels/main/newsletter/logos/logo-bleu-transparent-email.png"
s = re.sub(r'src="[^"]*logo-email-lisible\.png" width="110" height="46"', f'src="{T}" width="110" height="37"', s)
s = re.sub(r'src="[^"]*logo-email-pied\.png" width="110" height="\d+"', f'src="{T}" width="110" height="37"', s)
s = s.replace('content="light dark"', 'content="light only"')
s = s.replace('<style>@media (min-width:600px)', '<style>:root{color-scheme:light only;supported-color-schemes:light only}body,.ad-bg{background:#ffffff!important}@media (min-width:600px)', 1)
s = s.replace('@media (prefers-color-scheme:dark){.ad-c{', '@media (prefers-color-scheme:dark){body,.ad-bg,.ad-c{')
s = s.replace('[data-ogsc] .ad-c{background:#ffffff!important;color:#0F1B2D!important}', '[data-ogsc] .ad-c,[data-ogsb] .ad-bg{background:#ffffff!important;color:#0F1B2D!important}')
s = s.replace('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#EEF2F6" style="background:#EEF2F6">', '<table role="presentation" class="ad-bg" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="background:#ffffff">')
# Règle (5 déc. 2026) : newsletter légère et lisible partout, Outlook compris.
# Les photos du site (WebP pleine taille) passent par /api/public/newsletter-photo, qui renvoie un JPEG recadré :
# 512x288 pour les grandes images (une, sortir), 112x84 pour les vignettes.
def _photo(m):
    chemin, largeur = m.group(1), int(m.group(2))
    w, h = (512, 288) if largeur >= 200 else (112, 84)
    return f'src="https://angersdirect.fr/api/public/newsletter-photo/{chemin}.webp?w={w}&amp;h={h}&amp;x=50&amp;y=50" width="{largeur}"'
s = re.sub(r'src="https://angersdirect\.fr/api/public/medias/article-photos/([0-9a-f\-]+/[0-9a-f\-]+)\.webp" width="(\d+)"', _photo, s)
sp = os.path.join(ici, D, "special.html")
if os.path.exists(sp):
    sep = re.search(r'<tr><td style="padding:0 20px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td height="1"[^\n]*?</table></td></tr>', s)
    bloc = open(sp).read().replace("’", "&rsquo;")
    s = s[:sep.end()] + bloc + sep.group(0) + s[sep.end():]
open(f, "w").write(s)
# Contrôles : aucune photo WebP brute, aucune image du dossier de plus de 150 Ko.
assert "/api/public/medias/" not in s, "photo du site non convertie"
lourdes = [n for n in os.listdir(os.path.join(ici, D)) if n.lower().endswith((".jpg", ".jpeg", ".png")) and n in s and os.path.getsize(os.path.join(ici, D, n)) > 150_000]
if lourdes: print("ATTENTION, images trop lourdes (> 150 Ko) :", lourdes)
print(f, len(s))
