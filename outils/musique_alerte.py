"""Compose une musique originale « alerte info » (générique de journal, libre de droits, générée ici).

Usage : python3 outils/musique_alerte.py duree_secondes sortie.wav

120 BPM, ré mineur : impact et cuivres en ouverture, ostinato de cordes en doubles croches,
timbales, tic-tac et signal de télétype, relance toutes les 4 mesures, accord final tenu.
Tout est synthétisé, aucun échantillon externe : aucune question de droits.
"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; T = 0.5
rng = np.random.default_rng(4)
f = lambda n: 440 * 2 ** ((n - 69) / 12)
def lp(x, c): return sosfilt(butter(2, c, 'low', fs=SR, output='sos'), x)
def hp(x, c): return sosfilt(butter(2, c, 'high', fs=SR, output='sos'), x)
def scie(n, d, det=(0,)):
    t = np.arange(int(d * SR)) / SR
    return sum(2 * ((t * f(n) * (1 + x) + .37 * i) % 1) - 1 for i, x in enumerate(det)) / len(det)
def env(n, a, r):
    e = np.ones(n); A, R = min(n, int(a * SR)), min(n, int(r * SR))
    e[:A] = np.linspace(0, 1, A); e[n - R:] *= np.linspace(1, 0, R) ** 2; return e
def corde(n):
    x = lp(scie(n, .13, (-.003, .003)), 2600); return x * env(len(x), .006, .09)
def cuivre(ns, d):
    x = sum(scie(n, d, (-.004, 0, .004)) for n in ns) / len(ns)
    x = lp(x, 1900) * env(len(x), .02, d * .6); return np.tanh(x * 1.8)
def timbale(n=38, d=.9):
    t = np.arange(int(d * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(f(n) * (1 + .5 * np.exp(-t * 35))) / SR) * np.exp(-t * 5) + lp(rng.standard_normal(len(t)), 500) * np.exp(-t * 40)
def impact():
    t = np.arange(int(2.2 * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(32 + 70 * np.exp(-t * 9)) / SR) * np.exp(-t * 2.2) + .5 * lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 6)
def tic():
    t = np.arange(int(.035 * SR)) / SR; return hp(rng.standard_normal(len(t)), 5000) * np.exp(-t * 160)
def bip(d=.07):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 1174.7 * t) * env(len(t), .004, .03)
def montee(d):
    t = np.arange(int(d * SR)) / SR; return hp(rng.standard_normal(len(t)), 1500) * (t / d) ** 2.5
def main():
    D = float(sys.argv[1]); N = int(D * SR); m = np.zeros((N + SR * 3, 2))
    def p(x, t, g, pan=0):
        i = int(t * SR)
        if 0 <= i < N: 
            e = min(len(x), len(m) - i); m[i:i+e, 0] += x[:e] * g * (1 - pan) ; m[i:i+e, 1] += x[:e] * g * (1 + pan)
    fin = np.floor((D - 2.5) / T) * T
    accords = [(50, 57, 62, 65), (46, 58, 62, 65), (43, 55, 62, 70), (45, 57, 61, 64)]   # ré m, si b, sol m, la
    mes = 0; t = 0.0
    while t < fin:
        a = accords[(mes // 1) % 4]; r = a[0]
        motif = [r + 12, r + 12, a[1] + 12, r + 12, a[2] + 12, r + 12, a[1] + 12, r + 12] * 2
        for k, n in enumerate(motif):
            u = t + k * T / 4
            if u < fin: p(corde(n), u, .23 if k % 4 == 0 else .15, -.25); p(corde(n - 12), u, .13, .25)
        for k in range(4):
            if t + k * T < fin: p(tic(), t + k * T, .25, .4); p(tic(), t + k * T + T / 2, .12, -.4)
        for q in (0, 1.5, 2, 3, 3.5):
            if t + q * T < fin: p(timbale(38 if q < 3 else 33), t + q * T, .42 if q in (0, 2) else .26)
        bas = lp(scie(r - 12, 2, (0, .004)), 260); p(bas * env(len(bas), .02, .3), t, .33) if t + 2 <= fin else None
        p(cuivre(a, .9), t, .30); 
        if t + 1.5 * T < fin: p(cuivre(a, .35), t + 1.5 * T, .22)
        if mes % 2 == 1:
            for k in range(3): p(bip(), t + 3 * T + k * .11, .10, .3) if t + 3 * T < fin else None
        if mes % 4 == 0: p(impact(), t, .55)
        t += 4 * T; mes += 1
    p(montee(1.0), fin - 1.0, .16); p(impact(), fin, .8); p(timbale(38, 1.6), fin, .5); p(cuivre((38, 50, 57, 62, 65, 69), 2.4), fin, .5)
    m = m[:N]; e = .11 * SR; w = m.copy()          # réverbération courte
    for d_, g in ((.031, .22), (.053, .17), (.089, .12), (.137, .08)): 
        k = int(d_ * SR); w[k:] += m[:-k, ::-1] * g
    w = np.tanh(w / np.abs(w).max() * 1.7); w *= .85 / np.abs(w).max()
    n = int(.35 * SR); w[-n:] *= np.linspace(1, 0, n)[:, None]
    with wave.open(sys.argv[2], 'wb') as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((w * 32767).astype('<i2').tobytes())
    print('ok', sys.argv[2], D, 's')
main()
