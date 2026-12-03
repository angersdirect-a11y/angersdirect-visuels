"""Compose une musique originale « sport », énergique (libre de droits, générée ici) pour les vidéos de match.

Usage : python3 outils/musique_sport.py duree_secondes sortie.wav [graine]

Électro sportive à 140 BPM, en la mineur (la - fa - do - sol) : grosse caisse sur chaque temps,
clap sur 2 et 4, charleston en doubles croches, basse roulante en contretemps, accords « stab »
en scie, montée de caisse claire et bruit blanc avant chaque relance, crash sur la relance.
Tout est synthétisé, aucun échantillon externe : aucune question de droits.
"""
import sys, wave
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from musique import SR, note, env, ajoute, clap, hat  # noqa: E402

BPM = 140
TEMPS = 60 / BPM


def kick():
    n = int(0.28 * SR); t = np.arange(n) / SR
    f = 45 + 160 * np.exp(-t * 40)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    clic = np.random.default_rng(1).standard_normal(n) * np.exp(-t * 400) * 0.3
    return np.tanh((s + clic) * 1.8)


def scie(f, n, det=(-0.1, 0.1)):
    t = np.arange(n) / SR
    return sum(2 * ((note(f + d) * t) % 1) - 1 for d in det) / len(det)


def passe_bas(s, k):
    return np.convolve(s, np.ones(k) / k, mode='same')


def basse(m, duree):
    n = int(duree * SR)
    s = passe_bas(scie(m, n, (0,)), 10) + 0.6 * np.sin(2 * np.pi * note(m) * np.arange(n) / SR)
    return np.tanh(s * 1.5) * env(n, 0.003, 0.12, 0.3, 0.02) * 0.45


def stab(notes, duree):
    n = int(duree * SR)
    s = sum(scie(m, n) for m in notes)
    return passe_bas(s, 6) * env(n, 0.002, 0.09, 0.0, 0.02) * 0.09


def caisse(rng):
    n = int(0.16 * SR); t = np.arange(n) / SR
    b = rng.standard_normal(n); b = b - passe_bas(b, 20)
    return (b * 0.5 + np.sin(2 * np.pi * 190 * t) * 0.6) * np.exp(-t * 22) * 0.4


def montee(rng, duree):
    n = int(duree * SR); t = np.arange(n) / SR
    b = rng.standard_normal(n)
    b = b - passe_bas(b, 6)
    return b * (t / duree) ** 2 * 0.25


def crash(rng):
    n = int(1.4 * SR); t = np.arange(n) / SR
    b = rng.standard_normal(n); b = b - passe_bas(b, 4)
    return b * np.exp(-t * 2.5) * 0.18


def compose(duree, graine=7):
    rng = np.random.default_rng(graine)
    L = int((duree + 2) * SR)
    batt, mel = np.zeros(L), np.zeros(L)
    grille = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
    mesure = 4 * TEMPS
    nb = int(np.ceil(duree / mesure)) + 1
    for m in range(nb):
        t0 = m * mesure
        racine, acc = grille[m % 4]
        intro = m == 0
        relance = m % 4 == 0 and m > 0
        if relance:
            ajoute(batt, t0, crash(rng))
        for b in range(4):
            tb = t0 + b * TEMPS
            ajoute(batt, tb, kick() * (0.7 if intro else 1))
            if b in (1, 3) and not intro:
                ajoute(batt, tb, clap(rng) * 1.3)
            for d in range(4):
                ajoute(batt, tb + d * TEMPS / 4, hat(rng, ouvert=(d == 2)) * (0.9 if d == 2 else 0.6))
            if not intro:
                for d in (1, 2, 3):   # basse roulante : contretemps en doubles croches
                    ajoute(mel, tb + d * TEMPS / 4, basse(racine - 12 + (12 if d == 2 else 0), TEMPS / 4 * 0.9))
            if b in (0, 2) or (b == 3 and m % 2):
                ajoute(mel, tb + TEMPS / 2, stab([x + 12 for x in acc], TEMPS * 0.4))
        if m % 4 == 3:   # roulement + montée sur la dernière mesure de chaque bloc
            for k in range(8):
                ajoute(batt, t0 + 2 * TEMPS + k * TEMPS / 4, caisse(rng) * (0.4 + k * 0.08))
            ajoute(batt, t0, montee(rng, mesure))
    t = np.arange(L) / SR
    phase = (t % TEMPS) / TEMPS
    pompe = 1 - 0.45 * np.exp(-phase * 9) * (t > mesure)
    mix = batt * 0.85 + mel * pompe
    mix = mix[:int(duree * SR)]
    fin = int(1.2 * SR)
    mix[-fin:] *= np.linspace(1, 0, fin) ** 1.5
    mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    mix /= np.max(np.abs(mix)) + 1e-9
    return np.tanh(mix * 1.6) / np.tanh(1.6) * 0.9


def main():
    duree = float(sys.argv[1]); sortie = sys.argv[2]
    graine = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    m = compose(duree, graine)
    st = np.stack([m, np.roll(m, 110) * 0.97], axis=1)
    with wave.open(sortie, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
    print('ok', sortie, duree, 's')


if __name__ == '__main__':
    main()
