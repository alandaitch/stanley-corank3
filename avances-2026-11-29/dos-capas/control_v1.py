# Control de la Proposición V1: si valen (V-a) y (V-b) con f <= 2, D′ sobre el perfil a medias termina.
# Revisa además las propiedades de las cadenas: etiquetas estrictas salvo empates en g, y sumas por nivel.
# Datos: catálogo de 7 a 9 puntos (5.985 perfiles) y subconjuntos al azar de PG(2,q).
import sys, json, os, random
from math import comb
from collections import Counter
from base import *
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains

def revisar(n, K, sec):
    """Devuelve una lista de resultados, uno por cada f <= 2 admisible con hipótesis."""
    H = n - K
    out = []
    for f in range(H % 2, 3, 2):
        g = (H - f)//2
        if g < 1:
            continue
        p = [w//2 for w in sec if w >= 4]
        Kf = K//2
        Jf = max([m - 2 for m in p], default=0)
        if Jf < 1:
            continue
        bv = Kf*g + comb(g, 2) - sum(comb(m, 2) - 1 for m in p)
        if not (Jf < g and bv >= g//2 + comb(Jf, 2) + Jf - 1):
            continue
        ch, why = dprime_chains(Kf + g, Kf, [m for m in p if m >= 3])
        if ch is None:
            out.append("D′ falla: " + why)
            continue
        bien = True
        for c in ch:
            for a, b in zip(c, c[1:]):
                bien = bien and (a > b or a == b == g)
        R = lambda i: sum(max(m - 1 - i, 0) for m in p)
        for i in range(1, Jf + 1):
            bien = bien and sum(c[i - 1] for c in ch if len(c) >= i) == R(i)
        out.append("ok" if bien else "cadenas mal")
    return out

C = Counter()
P = json.load(open(os.path.join(RAIZ, "avances-2026-11-28", "dprima-grueso", "perfiles_9.json")))
for o in P:
    for r in revisar(o["n"], o["K"], o["sec"]):
        C[("catálogo", r)] += 1
rng = random.Random(5)
for _ in range(1500):
    q = rng.choice([5, 7, 7, 11]); Pq, _l = pg_lines(q)
    m = rng.randint(12, min(len(Pq), 40)); pts, lines = sub_pg(q, m, rng)
    w = {pt: (2 if rng.random() < rng.choice([0.5, 0.7, 0.9]) else 1) for pt in pts}
    L0 = max(lines, key=lambda L: sum(w[x] for x in L))
    n, K, sec = perfil(lines, w, L0)
    for r in revisar(n, K, sec):
        C[("azar", r)] += 1
for k, v in sorted(C.items()):
    print(k, v)
