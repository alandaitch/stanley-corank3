"""Control propio del Lema G.

Enumera todas las PVE con espesores iguales a los pesos de un orden de los puntos fuera de una recta L.
Poda con el numerador (1-y)^3 P_Gamma, deducido aparte. Cada PVE no real que anida se verifica contra h
construyendo el ideal. Clasifica las instancias por la hipótesis de unicidad que cumplen.
Uso: python3 lema_g.py modo N semilla
"""
import itertools
import json
import random
import sys
from functools import lru_cache
from comun import Geo, h_vector, gamma, verificar_ideal, anidada, pisos, buscar_ordenes, lineas_aleatorias


@lru_cache(maxsize=None)
def particiones(W):
    out = []

    def rec(r, mx, cur):
        if r == 0:
            if len(cur) >= 2:
                out.append(tuple(cur))
            return
        for p in range(min(r, mx), 0, -1):
            cur.append(p)
            rec(r - p, p, cur)
            cur.pop()
    rec(W, W - 1, [])
    return out


def num_objetivo(h):
    d = len(h) - 1
    num = list(h) + [0, 0, 0]
    for _ in range(3):
        num = [num[0]] + [num[i] - num[i - 1] for i in range(1, len(num))]
    return num[:d + 1]


def enumerar_pve(n, h, taus, tope=3 * 10 ** 5):
    """Todas las sucesiones de multiconjuntos de partes que cumplen el numerador en grados <= d."""
    d = n - 3
    obj = num_objetivo(h)
    k = len(taus)
    cs = list(itertools.accumulate(taus))
    falta = list(obj)
    falta[0] -= 1
    if cs[-1] <= d:
        falta[cs[-1]] += 1
    sols = []
    cuenta = [0]

    def aporte(part, t):
        v = {}
        for w in part:
            e = n - t - w
            if e <= d:
                v[e] = v.get(e, 0) - 1
            e = n - w
            if e <= d:
                v[e] = v.get(e, 0) + 1
        e = n - t
        if e <= d:
            v[e] = v.get(e, 0) + len(part) - 1
        return v

    def rec(s, f, eleg):
        cuenta[0] += 1
        if cuenta[0] > tope:
            raise RuntimeError("tope")
        if s == k:
            if all(x == 0 for x in f):
                sols.append(list(eleg))
            return
        W = n - cs[s]
        for p in particiones(W):
            v = aporte(p, taus[s])
            nf = list(f)
            for e, c in v.items():
                nf[e] -= c
            lim = cs[s] if s < k - 1 else d
            if any(nf[i] for i in range(0, min(lim, d) + 1)):
                continue
            eleg.append(p)
            rec(s + 1, nf, eleg)
            eleg.pop()
    rec(0, falta, [])
    return sols


def multis_unicos(a, M):
    """Para cada masa <= M, número de multiconjuntos de puntos con esa masa."""
    c = [0] * (M + 1)
    c[0] = 1
    for w in a:
        for s in range(w, M + 1):
            c[s] += c[s - w]
    return c


def subconjuntos_distintos(a):
    vis = set()
    for r in range(len(a) + 1):
        for S in itertools.combinations(range(len(a)), r):
            x = sum(a[i] for i in S)
            if x in vis:
                return False
            vis.add(x)
    return True


def instancia(geo, a, registro):
    m = geo.m
    n = sum(a)
    h = h_vector(geo, a)
    cnt = multis_unicos(a, n)
    U = all(x <= 1 for x in cnt)
    Sd = subconjuntos_distintos(a)
    res = []
    for L in geo.rectas:
        fuera = [x for x in range(m) if x not in L]
        for orden in itertools.permutations(fuera):
            orden = list(orden)
            P = pisos(geo, orden)
            taus = [a[c] for c in orden]
            reales = [sorted(sum(a[x] for x in B) for B in Bs) for Bs in P]
            # hipótesis extraída: cada Q_(s+1) es el único multiconjunto de su masa
            Ws = [n - sum(taus[:s + 1]) for s in range(len(orden))]
            Ustar = Sd and all(cnt[W] == 1 for W in Ws)
            try:
                sols = enumerar_pve(n, h, taus)
            except RuntimeError:
                res.append(("tope", None))
                continue
            for ms in sols:
                es_real = [sorted(x) for x in ms] == reales
                comps = buscar_ordenes([list(x) for x in ms], taus)
                if comps is None:
                    continue
                if es_real:
                    res.append(("real", None))
                    continue
                ok = verificar_ideal(gamma(n, taus, comps), n, h)
                assert anidada(comps, taus)
                registro.append({"m": m, "rectas": [sorted(x) for x in geo.rectas if len(x) > 2], "a": a,
                                 "L": sorted(L), "orden": orden, "pve": [list(c) for c in comps],
                                 "reales": reales, "ideal": ok[1], "U": U, "Ustar": Ustar, "Sdist": Sd})
                res.append(("no_real", (U, Ustar, Sd)))
    return res, U, Sd


import os
NMAX = int(os.environ.get("NMAX", "24"))
MSD = int(os.environ.get("MSD", "4"))


def main(modo, N, sem):
    rng = random.Random(sem)
    registro = []
    est = {}
    for it in range(N):
        m = rng.choice([4, 4, 5, 5]) if modo != "sd" else MSD
        largas = lineas_aleatorias(m, [3, 3, 4], m, rng)
        geo = Geo(m, largas)
        if geo.colineal(range(m)):
            continue
        if modo == "chico":
            a = [rng.randint(1, 4) for _ in range(m)]
        elif modo == "sd":
            # pesos con sumas de subconjuntos distintas
            while True:
                a = [rng.randint(1, 9 if m == 4 else 16) for _ in range(m)]
                if subconjuntos_distintos(a):
                    break
        else:
            raise ValueError
        if sum(a) > NMAX:
            continue
        res, U, Sd = instancia(geo, a, registro)
        for r, info in res:
            key = f"{r}|U={U}|Sdist={Sd}"
            if info:
                key += f"|Ustar={info[1]}"
            est[key] = est.get(key, 0) + 1
    print(json.dumps(est, indent=1, sort_keys=True))
    print("PVE no reales que anidan:", len(registro))
    for r in registro[:5]:
        print(r)
    json.dump({"est": est, "no_reales": registro}, open(f"lema_g_{modo}_{MSD}_{NMAX}_{sem}.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
