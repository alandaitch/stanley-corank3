"""Segundo programa para el Teorema U: certificados de una hoja, escrito sin reusar uniforme.py, cono.py ni dominio.py.

Diferencias con el primero:
- geometria, pisos y orden de borrado propios;
- conjuntos como mascaras de bits;
- la forma a(T) - a(S) se prueba con sumas parciales sobre los puntos ordenados por rango;
- busqueda de arriba hacia abajo: calcula los ordenes vivos de cada piso (no en profundidad).
Lee solo el catalogo de la carpeta base. Recorre un representante por orbita de automorfismos.
Uso: python3 segundo_unif.py m
"""
import itertools
import json
import os
import pickle
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))


def leer_catalogo(m):
    for K in (8, 9, 10):
        p = os.path.join(RAIZ, "catalog3_%d.pkl" % K)
        if os.path.exists(p) and K >= m:
            return pickle.load(open(p, "rb"))[m]
    raise FileNotFoundError(m)


class Geometria:
    def __init__(self, m, rectas):
        self.m = m
        self.tercero = {}
        for L in rectas:
            for x, y in itertools.permutations(L, 2):
                self.tercero[(x, y)] = [z for z in L if z != x and z != y][0]

    def colineal(self, Q):
        pts = [x for x in range(self.m) if Q >> x & 1]
        if len(pts) <= 2:
            return True
        x, y = pts[0], pts[1]
        z = self.tercero.get((x, y))
        return len(pts) == 3 and z is not None and Q >> z & 1

    def bloques(self, Q, c):
        out, vistos = [], 0
        for x in range(self.m):
            if not (Q >> x & 1) or x == c or vistos >> x & 1:
                continue
            b = 1 << x
            z = self.tercero.get((c, x))
            if z is not None and Q >> z & 1:
                b |= 1 << z
            vistos |= b
            out.append(b)
        return out


def pisos(G, rango, p1):
    m = G.m
    Q = (1 << m) - 1
    orden = [p1]
    out = []
    c = p1
    while True:
        Qn = Q & ~(1 << c)
        out.append((c, G.bloques(Q, c)))
        if G.colineal(Qn):
            return out
        Q = Qn
        c = min((x for x in range(m) if Q >> x & 1), key=lambda x: rango[x])
        orden.append(c)


def nonneg(mas, menos, extra, por_rango):
    """Sumas parciales de 1_mas - 1_menos + 1_extra en orden de rango, todas >= 0."""
    s = 0
    for x in por_rango:
        s += (mas >> x & 1) - (menos >> x & 1) + (1 if x == extra else 0)
        if s < 0:
            return False
    return True


def vivos(P, rango):
    por_rango = sorted(range(len(rango)), key=lambda x: rango[x])
    k = len(P)
    viv = set(itertools.permutations(range(len(P[k - 1][1]))))
    for s in range(k - 2, -1, -1):
        bl, bl2, q = P[s][1], P[s + 1][1], P[s + 1][0]
        nuevos = set()
        for o in itertools.permutations(range(len(bl))):
            prefs, acc = [], 0
            for i in o[:-1]:
                acc |= bl[i]
                prefs.append(acc)
            for o2 in viv:
                S, ok = 0, True
                for i in o2[:-1]:
                    S |= bl2[i]
                    if not any(nonneg(T, S, None, por_rango) and nonneg(S, T, q, por_rango) for T in prefs):
                        ok = False
                        break
                if ok:
                    nuevos.add(o)
                    break
        viv = nuevos
        if not viv:
            return False
    return True


def main():
    m = int(sys.argv[1])
    geos = [[tuple(L) for L in b] for b in leer_catalogo(m) if all(len(L) <= 3 for L in b)]
    r = {"m": m, "geometrias": 0, "orbitas": 0, "ordenes_cubiertos": 0, "sin_certificado": []}
    t0 = time.time()
    for gi, R in enumerate(geos):
        if any(len(L) == m for L in R) or m < 3:
            continue
        G = Geometria(m, R)
        todos = (1 << m) - 1
        if G.colineal(todos):
            continue
        r["geometrias"] += 1
        lineas = {frozenset(L) for L in R}
        aut = [g for g in itertools.permutations(range(m)) if all(frozenset(g[x] for x in L) in lineas for L in R)]
        visto = set()
        for perm in itertools.permutations(range(m)):
            if perm in visto:
                continue
            for g in aut:
                nuevo = [0] * m
                for x in range(m):
                    nuevo[g[x]] = perm[x]
                visto.add(tuple(nuevo))
            r["orbitas"] += 1
            rango = list(perm)
            if not any(vivos(pisos(G, rango, p1), rango) for p1 in range(m)):
                r["sin_certificado"].append({"geo": gi, "rectas": R, "rango": rango})
        r["ordenes_cubiertos"] += len(visto)
    r["seg"] = round(time.time() - t0, 1)
    json.dump(r, open(os.path.join(AQUI, "registros", "segundo_unif_%d.json" % m), "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
