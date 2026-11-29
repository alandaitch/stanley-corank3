"""Subconjuntos de PG(2,q) con un punto p: controla Teorema 24, Corolario 27, Lema 21/Cor 22
y Corolarios 18/19 con código propio, verificando ideales contra h por bases.
Uso: python3 p2_test4.py q cantidad semilla maxpuntos
"""
import sys, random, itertools
from collections import Counter
from p2_core import *
from p2_test2 import control_L21, control_T24, armar_y_verificar
import p2_test2

q, cant, seed, maxp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)


def pg(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    lines = []
    for L in pts:
        lines.append(frozenset(i for i, P in enumerate(pts) if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % q == 0))
    return pts, lines


pts, lines = pg(q)


def restringir(S):
    S = sorted(S)
    idx = {x: i for i, x in enumerate(S)}
    big = []
    for L in lines:
        I = [idx[x] for x in L if x in idx]
        if len(I) >= 3:
            big.append(tuple(I))
    return len(S), completar(len(S), big)


stats = Counter()
for it in range(cant):
    p0 = 0
    # elegir un rayo que se conserva entero y otro que se vacía en parte
    ray_lines = [L for L in lines if p0 in L]
    keep = rng.choice(ray_lines)
    S = set(keep)
    otros = [x for x in range(len(pts)) if x not in keep]
    mode = rng.random()
    if mode < 0.5:
        # quitar un rayo casi entero para bajar H, y luego al azar
        kill = rng.choice([L for L in ray_lines if L != keep])
        cand = [x for x in otros if x not in kill]
        nsel = rng.randint(max(3, len(cand) // 3), len(cand))
        S |= set(rng.sample(cand, nsel))
    else:
        nsel = rng.randint(3, len(otros))
        S |= set(rng.sample(otros, nsel))
    if len(S) > maxp:
        S = set(keep) | set(rng.sample(sorted(S - set(keep)), maxp - len(keep)))
    S = sorted(S)
    m, rectas = restringir(S)
    assert es_espacio_lineal(m, rectas)
    p = S.index(p0)
    Wq, rsQ, idx = Q_rectas(m, rectas, p)
    if any(len(L) == Wq for L in rsQ):
        continue
    rayos, exts = datos(m, rectas, p)
    g = sorted((len(L) for L in rayos), reverse=True)
    H = max(len(L) for L in exts)
    stats["espacios"] += 1
    if g[0] >= H >= 4:
        stats["g1>=H>=4"] += 1
    hs = {}
    control_T24(m, rectas, p, stats, hs)
    control_T24(m, rectas, p, stats, hs, cor27=True)
    if rng.random() < 0.3:
        control_L21(m, rectas, p, stats, hs, solo_cor22=True)
print(q, dict(stats))
