NP = "https://angersdirect.fr/api/public/newsletter-photo/"
ACTU = ("#1665D8", "#3AA3F5"); ENV = ("#12866B", "#2FB38F")
UNE = dict(rub="Actu", deg=ACTU, img=NP+"b2013a7c-83a3-4e5b-aad4-bbb7f74ecf26/b75b0009-778b-4afe-9d74-36e34e6d5f6c.webp?w=512&h=288&x=50&y=50",
    url=SITE+"/actu/presidentielle-2027-edouard-philippe-longue-glissade-favori",
    titre="Présidentielle 2027 : Édouard Philippe, la longue glissade d’un favori",
    texte="Il y a deux ans, il menait la course au centre et à droite. À quatre mois du premier tour, le maire du Havre est retombé entre 6 et 10&nbsp;% selon les instituts, derrière David Lisnard. Le 2 décembre, Christelle Morançais, présidente de la Région, a demandé qu’un seul candidat reste en lice début janvier. À Angers, l’affaire est suivie de près : Christophe Béchu codirige sa campagne.")
ESSENTIEL = [
    ("Vie pratique", VILLE[0], "Virements bancaires : six jours sans traitement pendant les fêtes",
     "Rien ne passe d’une banque à l’autre du 25 au 27 décembre, puis du 1er au 3 janvier. Le virement instantané, lui, fonctionne tous les jours.",
     NP+"ad2aeb77-2661-48fe-b68a-6f8589c298ff/fd85b1d8-3203-499a-b16c-9118e18f9141.webp?w=112&h=84&x=50&y=50", SITE+"/vie-pratique/virements-bancaires-bloques-noel-nouvel-an-2026-2027"),
    ("Économie", ECO[0], "Euro numérique : ce que l’accord européen change pour vous",
     "Services de base gratuits, paiements jusqu’à 10&nbsp;€ sans frais pour les commerçants. Projet pilote fin 2027, lancement visé en 2029.",
     NP+"ad2aeb77-2661-48fe-b68a-6f8589c298ff/224c739d-95b7-4180-824a-7a2766577165.webp?w=112&h=84&x=50&y=50", SITE+"/economie/euro-numerique-accord-europeen-commerces-angers-2029"),
    ("Environnement", ENV[0], "Sécheresse : les nappes ne se rechargent toujours pas",
     "Six points de mesure sur dix restent sous la normale en France. Les hydrogéologues classent déjà 2026 devant 2022.",
     NP+"ad2aeb77-2661-48fe-b68a-6f8589c298ff/f152de5f-1bbe-4638-8f6c-27a561d3e136.webp?w=112&h=84&x=50&y=50", SITE+"/environnement/secheresse-nappes-decembre-2026-anjou-loire"),
    ("Société", VIOLET[0], "Caf : les dates de versement 2027, mois par mois",
     "Premier versement le mardi 5 janvier. Juin, septembre et décembre font exception.",
     NP+"ad2aeb77-2661-48fe-b68a-6f8589c298ff/0dd50c21-23b6-433b-a6b2-48a5cc9169ee.webp?w=112&h=84&x=50&y=50", SITE+"/societe/caf-dates-versement-2027-allocations-rsa-apl-prime-activite"),
]
SPORT = dict(sport="Football · Ligue 1", club="Angers SCO", logo="logo-angers-sco.png",
    club_url=SITE+"/sport",
    dernier="Sam. 12 déc. · 14e journée", dom=("Angers SCO","logo-angers-sco.png"), score="1 - 0",
    ext=("Strasbourg","logo-rc-strasbourg.png"),
    prochain="Sam. 2 janv. · 15e journée", p_dom=("Toulouse","logo-toulouse-fc.png"),
    p_ext=("Angers SCO","logo-angers-sco.png"),
    article=dict(url=SITE+"/sport/angers-sco-strasbourg-1-0-ligue-1-14e-journee",
        titre="Ligue 1 : El Ouazzani délivre Angers SCO face à Strasbourg",
        texte="Un but juste avant la pause, sur une passe d’Amine Sbaï, et la série de cinq défaites s’arrête enfin à Raymond-Kopa. Sixième but de la saison pour El Ouazzani. Le SCO, 17e avec 11 points, revient à deux longueurs de Strasbourg."))
SORTIR = [("19","DÉC.",NP+"b2013a7c-83a3-4e5b-aad4-bbb7f74ecf26/bd9c7c3c-d0ad-4992-8094-ed9852af98ce.webp?w=512&h=288&x=50&y=50","Le Père Noël au Chapeau-de-Gendarme","Manèges tous les jours de 9h à 18h, jusqu’au 23 décembre",
           SITE+"/culture/village-noel-place-chapeau-de-gendarme-angers-11-23-decembre-2"),
          ("3","JANV.",NP+"ad2aeb77-2661-48fe-b68a-6f8589c298ff/128918af-f1e5-45ea-a4ca-5a8d5e174184.webp?w=512&h=288&x=50&y=50","Soleils d’Hiver en centre-ville","Grande Roue, chalets et manèges jusqu’au 3 janvier",
           SITE+"/ville/soleils-hiver-angers-2026-programme")]
METEO = "📅&nbsp; Semaine du 7 au 13 décembre"
DATE_TXT, EDITION = "Dimanche 13 décembre 2026", "Édition n°&nbsp;4"
PREHEADER = "Édouard Philippe en perte de vitesse, le SCO renoue avec la victoire, les virements en pause à Noël : l’essentiel de la semaine."
