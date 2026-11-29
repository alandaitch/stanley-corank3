"""Segundo evaluador, independiente de rapido.py. Python puro, sin numpy.

Geometria propia: rayos como segmentos largos; puntos candidatos = apices + cruces de rayos
+ extremos de solapes. Ideal: x^tipo(v) en cada candidato. Hilbert por tabla cmin(a,b).
Numerador: (1-y)^3 * Hilbert. K_N: formula directa sobre la matroide (sin hvec_num).
Uso: python3 evaluador2.py ARCHIVO.jsonl [FANO|NOFANO]   (lee el campo "hallado")
"""
import itertools
import json
import os
import sys
from fractions import Fraction as F

L = 10 ** 5
FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def rayos(x, y):
    return [((x, y), (x + L, y + L)), ((x, y), (x, y - L)), ((x, y), (x - L, y))]


def cruce(s, t):
    (p, q), (r, u) = s, t
    d1 = (q[0] - p[0], q[1] - p[1])
    d2 = (u[0] - r[0], u[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    out = []
    if den != 0:
        a = F((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0], den)
        b = F((r[0] - p[0]) * d1[1] - (r[1] - p[1]) * d1[0], den)
        if 0 <= a <= 1 and 0 <= b <= 1:
            out.append((p[0] + a * d1[0], p[1] + a * d1[1]))
    else:  # paralelos: si son colineales, extremos dentro del otro
        if (r[0] - p[0]) * d1[1] - (r[1] - p[1]) * d1[0] == 0:
            for z, (e, f) in ((p, t), (r, s)):
                lo = [min(e[k], f[k]) for k in range(2)]
                hi = [max(e[k], f[k]) for k in range(2)]
                if all(lo[k] <= z[k] <= hi[k] for k in range(2)):
                    out.append(z)
    return out


def tipo(v, arr):
    t = [0, 0, 0]
    for x, y, w in arr:
        f = (v[0] - x, v[1] - y, 0)
        m = max(f)
        if sum(1 for c in f if c == m) == 1:
            t[f.index(m)] += w
    return tuple(t)


def hilbert(arr):
    n = sum(a[2] for a in arr)
    pts = set((F(x), F(y)) for x, y, _ in arr)
    R = [s for x, y, _ in arr for s in rayos(x, y)]
    for i, j in itertools.combinations(range(len(arr)), 2):
        for s in rayos(arr[i][0], arr[i][1]):
            for t in rayos(arr[j][0], arr[j][1]):
                pts.update(cruce(s, t))
    gens = set(tipo(v, arr) for v in pts)
    hil = [0] * (3 * n + 3)
    for a in range(n + 1):
        for b in range(n + 1 - a):
            cm = min((g[2] for g in gens if g[0] <= a and g[1] <= b), default=None)
            if cm is None or a + b + cm > n + 1:
                return None  # no artiniano en grado n+1
            for c in range(cm):
                hil[a + b + c] += 1
    return hil


def numerador(hil, n):
    c = hil + [0] * 4
    return [c[i] - 3 * (c[i - 1] if i >= 1 else 0) + 3 * (c[i - 2] if i >= 2 else 0) - (c[i - 3] if i >= 3 else 0)
            for i in range(len(hil))]


def KN(w, big):
    n = sum(w)
    lines = [set(Lb) for Lb in big]
    for i, j in itertools.combinations(range(7), 2):
        if not any(i in Lb and j in Lb for Lb in lines):
            lines.append({i, j})
    k = [0] * (3 * n + 3)
    k[0] += 1
    for Lb in lines:
        k[n - sum(w[p] for p in Lb)] -= 1
    for p in range(7):
        k[n - w[p]] += sum(1 for Lb in lines if p in Lb) - 1
    k[n] -= sum(k)
    return k


if __name__ == "__main__":
    obj = sys.argv[2] if len(sys.argv) > 2 else "FANO"
    big = FANO if obj == "FANO" else FANO[:-1]
    for line in open(sys.argv[1]):
        r = json.loads(line)
        if not r.get("hallado"):
            continue
        arr, w = r["hallado"], r["pesos"]
        n = sum(w)
        hil = hilbert(arr)
        ok = hil is not None and numerador(hil, n) == KN(w, big)
        print(obj, "pesos", w, "semilla", r["semilla"], "rectas", sorted(a[2] for a in arr),
              "evaluador2 K_A == K_N:", ok, flush=True)
