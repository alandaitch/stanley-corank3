"""Teorema 26: si q1 = 0 o vale (B'), D' sobre el tablero con huecos termina y da una pila verificada.
Uso: python3 p2_test7.py mmin mmax frac semilla
"""
import sys, random
from math import comb
from collections import Counter
from p2_core import *
from p2_test2 import primera_ronda


def pared_lema4(cads, Hs_list, rng):
    k = len(Hs_list)

    def tam(ci, s):
        return 1 + sum(1 for x in cads[ci] if x >= s)

    items = [("B", ci) for ci in range(len(cads))]
    nun = Hs_list[0] - sum(tam(ci, 1) for ci in range(len(cads)))
    if nun < 0:
        return None
    items += [("U", None)] * nun
    rng.shuffle(items)
    walls = []
    for s in range(1, k + 1):
        items = [("U", None) if (it[0] == "B" and tam(it[1], s) == 1) else it for it in items]
        comp = [tam(it[1], s) if it[0] == "B" else 1 for it in items]
        if sum(comp) != Hs_list[s - 1]:
            return None
        walls.append(comp)
        if s == k:
            break
        delta = Hs_list[s - 1] - Hs_list[s]
        afect = [i for i, it in enumerate(items) if it[0] == "B" and tam(it[1], s + 1) < tam(it[1], s)]
        nuevo = []
        if delta == 1 and not afect:
            us = [i for i, it in enumerate(items) if it[0] == "U"]
            if not us:
                return None
            quita = rng.choice(us)
            nuevo = [it for i, it in enumerate(items) if i != quita]
        else:
            ult = afect[-1] if (afect and delta == 1) else None
            for i, it in enumerate(items):
                nuevo.append(it)
                if i in afect and i != ult:
                    nuevo.append(("U", None))
        items = nuevo
    return walls


def control_T26(m, rectas, p, st, rng):
    rayos, exts = datos(m, rectas, p)
    g = sorted((len(L) for L in rayos), reverse=True)
    ext = [len(L) for L in exts]
    H = max(ext)
    if H <= 2:
        return
    W = m - 1
    gL = g[0]
    gT = g[1:]
    k = W - gL
    h = max(gT) - 1
    J = H - 2
    e = len(ext)
    z = lambda u: sum(max(x - u, 0) for x in gT)
    Z = [z(u) for u in range(1, h + 1)]
    filas = [k] * gL + [l for l in range(1, k) if l not in Z]
    E = [sum(max(l - 1 - i, 0) for l in ext) for i in range(1, J + 1)]
    pr = primera_ronda(filas, k, E)
    if pr is None:
        st["sin primera ronda"] += 1
        return
    q1, W1 = pr
    Bp = q1 == 0 or e >= k // 2 + comb(q1, 2) + q1 * (h + 1 + J - q1) + W1
    B = e >= k // 2 + comb(J, 2) + J * (h + 1)
    if not Bp:
        st["sin B'"] += 1
        return
    st["B' hip" + ("" if B else " (sin B)")] += 1
    cads = dprima(filas, k, E)
    if cads is None:
        st["FALLA D'"] += 1
        print("FALLA", m, p, g, ext)
        return
    js = [sum(1 for u in range(1, h + 1) if z(u) >= s) for s in range(1, k + 1)]
    Hs = [W - s - js[s - 1] for s in range(1, k + 1)]
    if not control_cadenas(cads, E, lambda s: Hs[s - 1], k):
        st["cadenas mal"] += 1
        return
    walls = pared_lema4(cads, Hs, rng)
    if walls is None:
        st["pared mal"] += 1
        return
    for a in (1, 3):
        pisos = [walls[s] + [a + js[s]] for s in range(k)]
        pes = [1] * m
        pes[p] = a
        hN = h_dual_bases(m, rectas, pes)
        v = verificar(ideal_de_pisos(pisos), hN, W + a - 3)
        st["T26 " + v[:7]] += 1


if __name__ == "__main__":
    mmin, mmax, frac, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    st = Counter()
    for m in range(mmin, mmax + 1):
        for rectas in catalogo(m):
            for p in range(m):
                if rng.random() > frac:
                    continue
                control_T26(m, rectas, p, st, rng)
        print(m, dict(st), flush=True)
