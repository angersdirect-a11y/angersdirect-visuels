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
sp = os.path.join(ici, D, "special.html")
if os.path.exists(sp):
    sep = re.search(r'<tr><td style="padding:0 20px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td height="1"[^\n]*?</table></td></tr>', s)
    bloc = open(sp).read().replace("’", "&rsquo;")
    s = s[:sep.end()] + bloc + sep.group(0) + s[sep.end():]
open(f, "w").write(s)
print(f, len(s))
