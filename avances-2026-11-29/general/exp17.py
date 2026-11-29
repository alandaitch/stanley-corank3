"""Experimento 17: la recta tropical Y, con el orden por coordenadas, es como N^2?

Para apices rectos al azar calcula Y hasta grado D y revisa:
  (1) Y tiene delta + 1 elementos de grado delta;
  (2) cada elemento de Y tiene exactamente dos sucesores m + e_i dentro de Y;
  (3) el orden inducido en Y coincide con el generado por esos sucesores;
  (4) el grafo de sucesores es el de N^2: existe una biyeccion graduada que respeta sucesores.
"""
import random
import sys
from tropical import sector

def revisar(al, be, D):
    def s(m):
        return sector(m, al, be)
    def enY(m):
        for i in range(3):
            if m[i] >= 1:
                q = list(m); q[i] -= 1
                if s(tuple(q)) == i:
                    return False
        return True
    Y = [[(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x) if enY((x, y, d - x - y))] for d in range(D + 1)]
    for d in range(D + 1):
        if len(Y[d]) != d + 1:
            return "conteo"
    setY = [set(l) for l in Y]
    suc = {}
    for d in range(D):
        for m in Y[d]:
            ss = []
            for i in range(3):
                q = list(m); q[i] += 1
                if tuple(q) in setY[d + 1]:
                    ss.append(tuple(q))
            if len(ss) != 2:
                return "sucesores %d" % len(ss)
            suc[m] = ss
    # (4) biyeccion con N^2 por induccion en el grado
    theta = {(0, 0): (0, 0, 0)}
    inv = {(0, 0, 0): (0, 0)}
    for d in range(D):
        # los elementos de grado d+1: cada uno es sucesor de uno o dos de grado d
        pred = {}
        for m in Y[d]:
            for q in suc[m]:
                pred.setdefault(q, []).append(m)
        if d == 0:
            a, b = suc[(0, 0, 0)]
            theta[(1, 0)], theta[(0, 1)] = a, b
            inv[a], inv[b] = (1, 0), (0, 1)
            continue
        for q, ps in pred.items():
            if len(ps) == 2:
                (a1, b1), (a2, b2) = inv[ps[0]], inv[ps[1]]
                if abs(a1 - a2) != 1:
                    return "no es rejilla"
                c = (max(a1, a2), max(b1, b2))
                theta[c] = q
                inv[q] = c
        for q, ps in pred.items():
            if len(ps) == 1:
                a1, b1 = inv[ps[0]]
                c = (a1 + 1, 0) if b1 == 0 else (0, b1 + 1)
                if c in theta:
                    return "extremo"
                theta[c] = q
                inv[q] = c
        if len([1 for q in Y[d + 1] if q in inv]) != d + 2:
            return "incompleto"
    # (3) orden inducido = orden de N^2
    todos = [m for l in Y for m in l]
    for m1 in todos:
        for m2 in todos:
            le3 = all(m1[i] <= m2[i] for i in range(3))
            a1, a2 = inv[m1], inv[m2]
            le2 = a1[0] <= a2[0] and a1[1] <= a2[1]
            if le3 != le2:
                return "orden"
    return "ok"

if __name__ == "__main__":
    rng = random.Random(1)
    res = {}
    for _ in range(300):
        al = rng.randint(-6, 6) + 0.5
        be = rng.randint(-6, 6) + 0.5
        r = revisar(al, be, 9)
        res[r] = res.get(r, 0) + 1
    print(res)
