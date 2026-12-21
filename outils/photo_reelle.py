"""Règle de Valentin (8 et 21 décembre 2026) : jamais de dessin sur un visuel, seulement de vraies photos.
verifier(chemin) renvoie le chemin de la photo, ou arrête la production si c'est un dessin."""
import pathlib


def verifier(chemin):
    p = pathlib.Path(chemin).resolve()
    if 'dessins-interdits' in p.parts or p.stem.lower().endswith('-illustration'):
        raise SystemExit(f"DESSIN INTERDIT : {p.name}. Aucun visuel produit. Utiliser une vraie photo "
                         "(déposée par Valentin, transmise à la rédaction, ou belle photo libre). Voir LISEZMOI.md.")
    if not p.is_file():
        raise SystemExit(f"PHOTO INTROUVABLE : {p}. Aucun visuel produit.")
    return p
