# Le Brief de la semaine : règles de fabrication

Newsletter hebdomadaire d'Angers Direct, envoyée le samedi matin aux inscrits de angersdirect.fr, après validation de Valentin.

## Fabriquer une édition

1. Créer le dossier `newsletter/brief/AAAA-MM-JJ/` avec :
   - `contenu.py` : une, l'essentiel (4 articles), sport, sortir (2 cartes), date, numéro d'édition, texte d'aperçu. Partir de l'édition précédente.
   - `special.html` (facultatif) : bloc spécial inséré juste après la une (ex. « Week-end spécial Téléthon » du 5 déc. 2026).
   - les images propres à l'édition (logos des clubs, photos fournies par la rédaction).
2. Générer puis finaliser :
   ```
   python3 generer_brief.py AAAA-MM-JJ
   python3 finaliser.py AAAA-MM-JJ
   ```
3. Pousser sur `main`, puis créer ou mettre à jour le brouillon Brevo avec `htmlUrl` = l'adresse brute GitHub **avec l'identifiant du commit** (pas `main`, qui reste en cache plusieurs minutes).
4. Envoyer un test, montrer un aperçu, attendre la validation avant toute programmation.

## Règles permanentes

### Design
- Toujours le modèle Brief existant : logo, bandeau château avec étiquette inclinée, À la une, L'essentiel numéroté avec vignettes, carte Sport, Sortir sur fond beige, bloc bleu « Votre info compte », pied avec réseaux.
- Logo **détouré** en en-tête ET en pied de page : `newsletter/logos/logo-bleu-transparent-email.png`. Jamais de cadre ou de fond blanc autour (30 nov. 2026). `finaliser.py` s'en charge.
- Fond blanc, mode clair forcé. Pas de mention « Sent with Brevo ».
- Pas d'effet de halo sur les blocs (refusé le 5 déc. 2026).
- Toujours une vraie photo plutôt qu'une illustration ; aucun mot en anglais visible sur une image.

### Poids et Outlook (règle du 5 déc. 2026)
Chaque newsletter doit être **légère** et toutes ses images **visibles partout, Outlook compris**.
- Jamais de photo WebP du site en pleine taille (Outlook ne l'affiche pas, et elles pèsent jusqu'à 400 Ko).
- Les photos d'articles passent par le service du site qui renvoie un JPEG recadré :
  - grandes images (une, sortir) : `https://angersdirect.fr/api/public/newsletter-photo/<chemin>.webp?w=512&h=288&x=50&y=50`
  - vignettes : `...?w=112&h=84&x=50&y=50`
  `finaliser.py` fait la conversion automatiquement et **s'arrête** si une photo brute du site reste dans le mail.
- Images hébergées dans ce dépôt : JPEG ou PNG redimensionnés à la taille d'affichage (×2 au plus), **150 Ko maximum** chacune. `finaliser.py` signale les fichiers trop lourds.
- Objectif : environ 500 Ko d'images au total (édition du 5 déc. 2026 : environ 500 Ko, contre plus de 2 Mo avant la règle).
- Toute image créée est signée `angersdirect.fr` dans ses métadonnées : `python3 outils/auteur.py fichier.jpg`.

### Textes
- Textes qui sonnent humains, sans formules toutes faites ; informations sûres uniquement ; jamais de ligne « Source : » ; jamais « minute par minute ».
- Signature : « La rédaction d'Angers Direct ».

### Envoi
- Brevo : liste « Newsletter consentie » (n° 3), expéditeur redaction@angersdirect.fr (id 2), réponse à redaction@angersdirect.fr.
- Tests : valentin.rambault@icloud.com (et valentin.rambault@lexway.fr, redaction@angersdirect.fr si demandé).
- Rien n'est envoyé ni programmé sans la validation de Valentin.
