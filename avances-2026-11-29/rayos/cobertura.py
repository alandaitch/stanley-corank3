"""Mide que perfiles cubren las hipotesis numericas del teorema de terminacion.

(B) presupuesto de area: e >= floor(k/2) + C(J,2) + J * g2.
(C) conteo de filas: existe lam con H_lam >= 2*floor(E_1/lam) + sum_{i>=2} floor(E_i/lam) + J + 1.
Ambas suponen L = rayo mayor. Uso: python3 cobertura.py catalogo mmax | familias
"""
import sys
from collections import Counter
from math import comb
from random import Random

import rayos as R
import grandes as G


def hipotesis(gL, otros, ext):
    k = sum(otros)
    e = len(ext)
    Hmax = max(ext)
    J = Hmax - 2
    g2 = max(otros)
    if J <= 0:
        return True, True
    B = e >= k // 2 + comb(J, 2) + J * g2
    dem = R.demandas(ext)
    js = R.torre_decreciente(otros)
    Hs = R.capacidades(gL, js)
    C = False
    for lam in range(1, k + 1):
        if Hs[lam - 1] >= 2 * (dem[0] // lam) + sum(x // lam for x in dem[1:]) + J + 1:
            C = True
            break
    return B, C


def perfiles_max(m, rectas):
    out = set()
    for p in range(m):
        rayos = [L for L in rectas if p in L]
        if len(rayos) < 2:
            continue
        L = max(rayos, key=len)
        out.add(R.perfil(rectas, p, L))
    return out


def resumen(nombre, perfiles):
    c = Counter()
    for gL, otros, ext in perfiles:
        if max(ext) < 3:
            c["sin demanda"] += 1
            continue
        B, C = hipotesis(gL, otros, ext)
        c["B" if B else "no B"] += 1
        c["C" if C else "no C"] += 1
        c["B o C" if (B or C) else "ninguna"] += 1
    print("%s | perfiles %d | %s" % (nombre, len(perfiles), dict(sorted(c.items()))), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "catalogo":
        for m in range(4, int(sys.argv[2]) + 1):
            pf = set()
            for rectas in R.catalogo(m):
                pf |= perfiles_max(m, rectas)
            resumen("catalogo m=%d" % m, pf)
    else:
        rng = Random(5)
        pf = set()
        for q in (3, 4, 5, 7, 8, 9):
            m, rectas = G.plano_proyectivo(q)
            pf |= perfiles_max(m, rectas)
            m2, r2 = G.plano_afin(q, 0)
            pf |= perfiles_max(m2, r2)
        resumen("planos", pf)
        pf = set()
        for it in range(300):
            n = rng.randint(8, 45)
            m2, r2 = G.azar_lineal(rng, n)
            if G.no_colineal(m2, r2):
                pf |= perfiles_max(m2, r2)
        resumen("azar", pf)
        pf = set()
        for it in range(100):
            q = rng.choice((4, 5, 7, 8, 9))
            m, rectas = G.plano_proyectivo(q)
            t = rng.randint(8, min(m, 60))
            m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
            if G.no_colineal(m2, r2):
                pf |= perfiles_max(m2, r2)
        resumen("subplanos", pf)
