NP = "https://angersdirect.fr/api/public/newsletter-photo/"
ACTU = ("#1665D8", "#3AA3F5")
A = "ad2aeb77-2661-48fe-b68a-6f8589c298ff/"
B = "b2013a7c-83a3-4e5b-aad4-bbb7f74ecf26/"
UNE = dict(rub="Économie", deg=ECO, img=NP+A+"d1a8dc61-837b-40b3-a550-3e6dfbe0a3bc.webp?w=512&h=288&x=50&y=50",
    url=SITE+"/economie/taxe-fonciere-angers-2027-hausse-bases-taux",
    titre="Taxe foncière à Angers : la facture va encore grimper en 2027",
    texte="Les bases de calcul augmentent de 3,1&nbsp;% l’an prochain, partout en France. À Angers, la note d’un logement moyen passe d’environ 1&nbsp;149&nbsp;€ à 1&nbsp;185&nbsp;€. La Ville n’a pas relevé son taux depuis 2014, mais avec la Métropole il atteint déjà 56,42&nbsp;%. Les propriétaires angevins paient presque deux fois la moyenne nationale.")
ESSENTIEL = [
    ("Actu", ACTU[0], "Quai de Ligny : deux promenades et une passerelle au pied du château",
     "Le projet Rives vivantes prévoit aussi 37 arbres et une nouvelle voie d’accès vers les berges.",
     NP+A+"950ec12f-fabb-439b-8b09-4f36aeb77184.webp?w=112&h=84&x=50&y=50", SITE+"/actu/rives-vivantes-angers-quais-ligny-roi-de-pologne"),
    ("Économie", ECO[0], "MaPrimeRénov’ 2027 : les petits travaux ne sont plus aidés",
     "Budget ramené à 2,1 milliards d’euros. Isolation, fenêtres ou pompe à chaleur seules : plus de nouveau dossier «&nbsp;par geste&nbsp;».",
     NP+B+"912325b9-9612-49fd-9450-7f2014e77380.webp?w=112&h=84&x=50&y=50", SITE+"/economie/maprimerenov-2027-fin-aides-par-geste-budget-baisse-angers"),
    ("Économie", ECO[0], "MaPrimeRénov’ : la colère des artisans du bâtiment de Maine-et-Loire",
     "Dans une lettre ouverte au préfet et aux parlementaires, la CAPEB 49 dénonce une décision prise sans préavis. Des centaines d’entreprises du département sont menacées, selon elle.",
     NP+A+"1a1d6949-adcd-4276-8c4f-8f1230f7ac5d.webp?w=112&h=84&x=50&y=50", SITE+"/economie/capeb49-lettre-ouverte-maprimerenov-artisans-maine-et-loire"),
    ("Économie", ECO[0], "Quick revient à Beaucouzé mercredi 23 décembre",
     "Après Espace Anjou, l’enseigne ouvre à L’Atoll, à la place de l’ancien Mishi Mishi.",
     NP+A+"ca1779b6-6837-4036-858a-f0f41dc8ccc1.webp?w=112&h=84&x=50&y=50", SITE+"/economie/quick-beaucouze-atoll-ouverture-23-decembre"),
    ("Société", VIOLET[0], "Cambriolage : les bons réflexes en rentrant chez soi",
     "Plainte, assurance, opposition bancaire : l’ordre compte pour être indemnisé.",
     NP+A+"438f70f8-718f-4062-854e-a7dcd544a136.webp?w=112&h=84&x=50&y=50", SITE+"/societe/cambriolage-que-faire-plainte-assurance-deux-jours"),
]
SPORT = dict(sport="Football · Coupe de France", club="Angers SCO", logo="logo-angers-sco.png",
    club_url=SITE+"/sport",
    dernier="Ven. 18 déc. · 32es de finale", dom=("Bayonne","logo-aviron-bayonnais.png"), score="3 - 0",
    ext=("Angers SCO","logo-angers-sco.png"),
    prochain="Sam. 2 janv. 21h · Ligue 1, 15e journée", p_dom=("Toulouse","logo-toulouse-fc.png"),
    p_ext=("Angers SCO","logo-angers-sco.png"),
    article=dict(url=SITE+"/sport/bayonne-angers-sco-3-0-coupe-de-france-32es-elimine",
        titre="Coupe de France : Angers SCO sorti dès son entrée par Bayonne",
        texte="Zéro partout à la pause, puis trois buts basques en seconde période, signés Fortunato, Koné et Nfati. Six jours après avoir battu Strasbourg, le SCO tombe face à un club de National&nbsp;1 et termine 2026 sur une élimination."))
SORTIR = [("20","DÉC.",NP+B+"79d80477-947a-4023-9132-139723f24874.webp?w=512&h=288&x=50&y=50","Marché de Noël de Baugé","Samedi 10h-21h, dimanche 10h-20h · concert à 17h30",
           SITE+"/culture/marche-noel-bauge-anjou-decembre-2026"),
          ("21","DÉC.",NP+A+"7590ff6d-ec84-48cc-8094-aec070f2be82.webp?w=512&h=288&x=50&y=50","Gospel à l’église Saint-Laud","Div’Addy Quartet · lundi 21 décembre à 19h",
           SITE+"/culture/div-addy-quartet-concert-gospel-soul-eglise-saint-laud-angers-21-decembre")]
METEO = "📅&nbsp; Semaine du 13 au 19 décembre"
DATE_TXT, EDITION = "Samedi 19 décembre 2026", "Édition n°&nbsp;5"
PREHEADER = "La taxe foncière grimpe encore, le SCO éliminé à Bayonne, Quick s’installe à Beaucouzé : l’essentiel de la semaine."
