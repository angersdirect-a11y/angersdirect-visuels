NP = "https://angersdirect.fr/api/public/newsletter-photo/"
ACTU = ("#1665D8", "#3AA3F5")
B = "b2013a7c-83a3-4e5b-aad4-bbb7f74ecf26/"
A = "ad2aeb77-2661-48fe-b68a-6f8589c298ff/"
UNE = dict(rub="Actu", deg=ACTU, img=NP+A+"a6e045df-494a-493e-9d36-2bf249ce8a1c.webp?w=512&h=288&x=50&y=51",
    url=SITE+"/actu/ce-qui-nous-attend-en-2027-angers-france-monde",
    titre="Le Tour à Angers, la présidentielle, une éclipse : ce qui nous attend en 2027",
    texte="Toute la rédaction vous souhaite une belle année. Et elle est déjà bien remplie : on vote les 11 et 25 avril, le Tour de France arrive près de la place Kennedy le jeudi 8 juillet, puis la Lune cache 57&nbsp;% du Soleil angevin le lundi 2 août. Gardez l’article sous la main, toutes les dates y sont.")
ESSENTIEL = [
    ("Société", VIOLET[0], "Téléphone au volant : un mois sans permis",
     "C’est la règle depuis hier en Maine-et-Loire. Trois mois en cas de récidive, en plus des 135&nbsp;€ et des trois points.",
     NP+B+"436b6406-e69a-4335-b997-5e149c735a0a.webp?w=112&h=84&x=5&y=32", SITE+"/societe/telephone-au-volant-suspension-permis-maine-et-loire-1er-janvier-2027"),
    ("Vie pratique", LIEN, "Timbre, gaz, tabac, logement : ce qui a changé le 1er janvier",
     "La lettre verte passe à 1,67&nbsp;€. Vos anciens timbres restent valables, sans rien ajouter.",
     NP+B+"ee596c69-771e-4046-9484-3dee6304636a.webp?w=112&h=84&x=50&y=50", SITE+"/vie-pratique/ce-qui-change-1er-janvier-2027-angers-timbre-gaz-tabac-logement"),
    ("Société", VIOLET[0], "Loyers à Angers : +19&nbsp;% en trois ans",
     "La hausse mesurée entre 2021 et 2024 dépasse celle de Nice (15&nbsp;%) et de Toulouse (11&nbsp;%).",
     NP+B+"edce5450-3293-42eb-8922-8f98c9a26b9b.webp?w=112&h=84&x=50&y=50", SITE+"/societe/loyers-angers-hausse-19-pourcent-2021-2024"),
    ("Société", VIOLET[0], "Un chat tatoué « VA » dans l’oreille ? Il n’est pas perdu",
     "VA, pour Ville d’Angers : ces chats sans maître sont stérilisés et suivis par des bénévoles.",
     NP+B+"1e7b9153-24fa-4bd9-bce0-61c86ff6fbf6.webp?w=112&h=84&x=50&y=50", SITE+"/societe/angers-chats-libres-casclaa-sterilisation-chats-errants"),
    ("Sport", "#16834A", "Le SCO reprend ce soir à Toulouse, avec Belkhdim le marathonien",
     "Coup d’envoi à 21h. Le milieu angevin a déjà couru 165&nbsp;km en quatorze journées, troisième total de Ligue&nbsp;1.",
     NP+B+"7f62564e-5fac-4a75-b19a-d7116d32c0a4.webp?w=112&h=84&x=10&y=14", SITE+"/sport/angers-sco-yassin-belkhdim-troisieme-distance-parcourue-ligue-1"),
]
SPORT = dict(sport="Hockey · Ligue Magnus", club="Ducs d’Angers", logo="logo-ducs-angers.png",
    club_url=SITE+"/sport/hockey",
    dernier="Mer. 30 déc. · 26e journée", dom=("Cergy","logo-cergy-jokers.png"), score="2 - 5",
    ext=("Ducs d’Angers","logo-ducs-angers.png"),
    prochain="Dim. 3 janv. 16h30 · IceParc, 27e journée", p_dom=("Ducs d’Angers","logo-ducs-angers.png"),
    p_ext=("Gap","logo-gap-rapaces.png"),
    article=dict(url=SITE+"/sport/ducs-angers-demi-finale-coupe-france-hockey",
        titre="Mardi à Bordeaux, les Ducs jouent une place à Bercy",
        texte="Demi-finale de Coupe de France le 5 janvier à 20h15, sur la glace du champion de France en titre. Un seul match, pas de retour. Le vainqueur file en finale à Paris, le dimanche 24 janvier. Les Angevins ont déjà gagné cette coupe quatre fois, la dernière en 2025."))
SORTIR = [("3","JANV.",NP+B+"37cb44e7-cba6-4b71-b872-7c50774dd408.webp?w=512&h=288&x=86&y=55","Dernier jour pour la Grande Roue","Jardin du Mail · 7 € adulte, 5 € enfant de moins de 1,40 m",
           SITE+"/societe/grande-roue-ricordel-angers-jardin-du-mail-vue-nuit"),
          ("10","JANV.","sortir-improfolies.jpg","Théâtre d’impro aux P’tites Folies","Dimanche à 17h · participation libre",
           SITE+"/evenements/improfolies-impro-explo-ptites-folies-angers-10-janvier-2027")]
METEO = "📅&nbsp; Semaine du 27 décembre au 2 janvier"
DATE_TXT, EDITION = "Samedi 2 janvier 2027", "Édition n°&nbsp;6"
PREHEADER = "Téléphone au volant, timbres, loyers : ce qui change à Angers. Et toutes les dates à retenir pour 2027."
