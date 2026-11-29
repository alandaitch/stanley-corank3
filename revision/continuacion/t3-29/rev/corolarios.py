"""Corolarios 1 y 3 con busqueda propia sobre restricciones de AG(2,3) y STS(13).

Uso: python3 corolarios.py casos semilla segundos
"""
import random
import sys
import time
import rgeo
from vivo import Buscador


def restringir(g, S):
    S = sorted(S)
    idx = {x: i for i, x in enumerate(S)}
    R = [tuple(idx[x] for x in L) for L in g.rectas if all(x in idx for x in L)]
    return rgeo.Geo(len(S), R)


def main():
    n, seed, lim = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    base = [rgeo.ag23(), rgeo.sts13(), rgeo.fano()]
    st = dict(c1=0, c1_hip=0, c1_falla=0, c3=0, c3_hip=0, c3_falla=0)
    t0 = time.time()
    for _ in range(n):
        if time.time() - t0 > lim:
            break
        g0 = rng.choice(base)
        k = rng.randint(6, min(9, g0.m))
        g = restringir(g0, rng.sample(range(g0.m), k))
        if not g.rango3(range(g.m)):
            continue
        a = [rng.randint(1, 40) for _ in range(g.m)]
        for p in range(g.m):
            L = [r for r in g.rectas if p in r]
            if not g.rango3(set(range(g.m)) - {p}):
                continue
            sub = [x for x in range(g.m) if x != p]
            h = restringir(g, sub)
            idx = {x: i for i, x in enumerate(sub)}
            ah = [a[x] for x in sub]
            if len(L) == 1:
                q = rng.choice([x for x in L[0] if x != p])
                st["c1"] += 1
                if Buscador(h, ah).pila_con_primer_centro(idx[q]) is not None:
                    st["c1_hip"] += 1
                    if Buscador(g, a).pila_con_primer_centro(p) is None:
                        st["c1_falla"] += 1
                        print("C1", g.rectas, a, p, q)
            if len(L) == 2:
                st["c3"] += 1
                P = [[x for x in r if x != p] for r in L]
                for (A, B) in ((P[0], P[1]), (P[1], P[0])):
                    for x1, y1 in ((A[0], A[1]), (A[1], A[0])):
                        if a[x1] >= max(a[B[0]], a[B[1]]) and a[y1] <= max(a[B[0]], a[B[1]]):
                            if Buscador(h, ah).pila_con_primer_centro(idx[x1]) is not None:
                                st["c3_hip"] += 1
                                if Buscador(g, a).pila_con_primer_centro(p) is None:
                                    st["c3_falla"] += 1
                                    print("C3", g.rectas, a, p, x1)
    print(st)


if __name__ == "__main__":
    main()
