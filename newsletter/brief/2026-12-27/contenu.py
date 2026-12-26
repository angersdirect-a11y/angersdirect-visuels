NP = "https://angersdirect.fr/api/public/newsletter-photo/"
ACTU = ("#1665D8", "#3AA3F5")
B = "b2013a7c-83a3-4e5b-aad4-bbb7f74ecf26/"
UNE = dict(rub="Actu", deg=ACTU, img=NP+B+"eca52cb9-8401-4c23-a548-3ae7e6b299d2.webp?w=512&h=288&x=69&y=48",
    url=SITE+"/actu/fetes-fin-annee-2026-maine-et-loire-alcool-petards-carburant-interdictions",
    titre="Réveillon : ce qui est interdit en Maine-et-Loire dès jeudi 8h",
    texte="Le champagne s’achète avant jeudi matin. Du 31 décembre à 8h au 1er janvier à 8h, aucun commerce du département ne vend d’alcool à emporter, et on ne boit pas dans la rue non plus. Pétards des catégories F2 à F4 et bidons d’essence sont interdits, eux, jusqu’au dimanche 3 janvier à 8h.")
ESSENTIEL = [
    ("Actu", ACTU[0], "Bus et tram : derniers passages vers 19h30 le 31 décembre",
     "Les trams reviennent vers 12h30 le 1er janvier, les bus des lignes 1 à 4 vers 13h.",
     NP+B+"7887fbf2-a7c4-4010-80b3-e7c21d1987fb.webp?w=112&h=84&x=93&y=65", SITE+"/actu/bus-tram-angers-reveillon-31-decembre-2026-1er-janvier-horaires-irigo"),
    ("Actu", ACTU[0], "Présidentielle avancée : on votera les 11 et 25 avril",
     "À Angers, le second tour tombe en pleines vacances de printemps. Pensez à la procuration.",
     NP+B+"6ec1f38d-e8fc-4c66-93a4-f569712ec6a0.webp?w=112&h=84&x=50&y=50", SITE+"/actu/presidentielle-2027-avancee-11-et-25-avril-angers"),
    ("Vie pratique", LIEN, "Cadeau raté : ce que le magasin doit accepter",
     "En boutique, l’échange n’est pas un droit. Sur internet, l’acheteur a 14 jours après la livraison.",
     NP+B+"a8751b34-3231-4fed-8784-ed7c3832596b.webp?w=112&h=84&x=50&y=50", SITE+"/vie-pratique/echanger-cadeau-noel-magasin-en-ligne-revendre-donner-angers"),
    ("Société", VIOLET[0], "Grande Roue : chez les Ricordel, on est forains de père en fils",
     "Wilson, 16 ans, nous a raconté la vie autour des 35 mètres de la roue du jardin du Mail.",
     NP+B+"37cb44e7-cba6-4b71-b872-7c50774dd408.webp?w=112&h=84&x=86&y=55", SITE+"/societe/grande-roue-ricordel-angers-jardin-du-mail-vue-nuit"),
    ("Société", VIOLET[0], "Evad’Pédiatrie transforme des maillots en blouses pour enfants",
     "L’association angevine aide les enfants du CHU à partir au bloc avec les couleurs d’un club pro.",
     NP+B+"42bae8e8-496b-40ec-a6d0-c7699e37a95d.webp?w=112&h=84&x=50&y=50", SITE+"/societe/angers-evad-pediatrie-maillots-blouses-enfants-chu"),
]
SPORT = dict(sport="Hockey · Ligue Magnus", club="Ducs d’Angers", logo="logo-ducs-angers.png",
    club_url=SITE+"/sport/hockey",
    dernier="Mar. 22 déc. · 24e journée", dom=("Amiens","logo-amiens-gothiques.png"), score="1 - 4",
    ext=("Ducs d’Angers","logo-ducs-angers.png"),
    prochain="Lun. 28 déc. 20h30 · IceParc, 25e journée", p_dom=("Ducs d’Angers","logo-ducs-angers.png"),
    p_ext=("Marseille","logo-marseille-spartiates.png"),
    article=dict(url=SITE+"/sport/ducs-angers-briancon-7-3-ligue-magnus",
        titre="Deux victoires en trois jours pour les Ducs",
        texte="Avant de gagner à Amiens, les Angevins avaient battu Briançon 7-3 dans un IceParc plein, dimanche 20 décembre. Menés de trois buts, les Diables Rouges étaient revenus à 4-3. Gutierrez, Llorca et Hervé ont réglé l’affaire au dernier tiers."))
SORTIR = [("30","DÉC.",NP+B+"6941301d-c510-4574-810c-f4a10f4cc2bb.webp?w=512&h=288&x=53&y=59","Dernier jour des chalets du centre-ville","Ralliement, Lenepveu, Pilori · le Mail continue jusqu’au 3 janvier",
           SITE+"/culture/que-faire-angers-week-end-26-27-decembre-2026"),
          ("31","DÉC.",NP+B+"c1af8479-5709-402c-9c30-131e87a53e51.webp?w=512&h=288&x=74&y=56","Réveillon de l’amitié à l’Amphitéa","De 9 à 75 € selon les revenus · billets jusqu’au mardi 29",
           SITE+"/societe/reveillon-amitie-angevin-31-decembre-2026-amphitea-angers")]
METEO = "📅&nbsp; Semaine du 20 au 26 décembre"
DATE_TXT, EDITION = "Dimanche 27 décembre 2026", "Édition n°&nbsp;6"
PREHEADER = "Alcool, pétards, derniers trams : le réveillon mode d’emploi. Et la présidentielle avancée aux 11 et 25 avril."
