"""Busqueda dirigida (recocido) de un arreglo que realice una geometria dada.

Uso: python3 buscar.py m segundos_por_geometria semilla modo gi [gi ...]
modo = pg : apices en posicion general; costo = triples mal (colineales no concurrentes + concurrentes no colineales)
modo = phi: sin posicion general; costo = distancia L1 entre Phi_A y Phi_N.
Cada hallazgo se vuelve a controlar con el criterio completo (Phi_A = Phi_N) y con pesos al azar.
"""
import itertools
import math
import random
import sys
import time
from arreglo import celdas, suma_formal, matroide_de, generico, analizar, geom

E = ((1, 0), (0, 1), (-1, -1))


def corte(cp, cq):
    u = (cq[0] - cp[0], cq[1] - cp[1], 0)
    idx = sorted(range(3), key=lambda l: u[l])
    k, j = idx[0], idx[1]
    d = u[j] - u[k]
    return (cp[0] - d * E[k][0], cp[1] - d * E[k][1])


def costo_pg(ap, triples_obj, m):
    V = {}
    for p in range(m):
        for q in range(p + 1, m):
            V[p, q] = corte(ap[p], ap[q])
    c = 0
    for T in itertools.combinations(range(m), 3):
        conc = V[T[0], T[1]] == V[T[0], T[2]]
        if conc != (T in triples_obj):
            c += 1
    return c


def phi_obj(m, big):
    g = geom.Geo(m, big, [1] * m)
    phi = {}
    for L in g.lines:
        phi[frozenset(L)] = 1
    for p in range(m):
        dp = sum(1 for L in g.lines if p in L)
        if dp != 1:
            phi[frozenset([p])] = -(dp - 1)
    return phi


def costo_phi(ap, obj):
    if len(set(ap)) < len(ap):
        return 10 ** 6
    phi, _ = suma_formal(celdas(ap))
    c = 0
    for k in set(phi) | set(obj):
        c += abs(phi.get(k, 0) - obj.get(k, 0))
    return c


def buscar(m, big, seg, rng, modo):
    triples = set()
    for L in big:
        triples.update(itertools.combinations(sorted(L), 3))
    obj = phi_obj(m, big)
    t0 = time.time()
    mejor = (10 ** 9, None)
    while time.time() - t0 < seg:
        B = rng.randint(m, 3 * m)
        while True:
            ap = [(rng.randrange(B + 1), rng.randrange(B + 1)) for _ in range(m)]
            if (modo == "phi" and len(set(ap)) == m) or (modo == "pg" and generico(ap)):
                break
        c = costo_pg(ap, triples, m) if modo == "pg" else costo_phi(ap, obj)
        T = 1.5
        pasos = 4000 if modo == "pg" else 700
        for it in range(pasos):
            if c == 0:
                break
            p = rng.randrange(m)
            if rng.random() < 0.7:
                nq = (ap[p][0] + rng.randint(-2, 2), ap[p][1] + rng.randint(-2, 2))
            else:
                nq = (rng.randrange(-2, B + 3), rng.randrange(-2, B + 3))
            ap2 = ap[:p] + [nq] + ap[p + 1:]
            if modo == "pg":
                if not generico(ap2):
                    continue
                c2 = costo_pg(ap2, triples, m)
            else:
                c2 = costo_phi(ap2, obj)
            if c2 <= c or rng.random() < math.exp((c - c2) / T):
                ap, c = ap2, c2
            T = max(0.15, T * 0.999)
        if c < mejor[0]:
            mejor = (c, ap)
        if c == 0:
            break
    return mejor, time.time() - t0


if __name__ == "__main__":
    m = int(sys.argv[1])
    seg = float(sys.argv[2])
    rng = random.Random(int(sys.argv[3]))
    modo = sys.argv[4]
    cat = geom.catalogo(m)
    for gi in map(int, sys.argv[5:]):
        big = cat[gi]
        (c, ap), dt = buscar(m, big, seg, rng, modo)
        if c == 0:
            phi, _ = suma_formal(celdas(ap))
            ok = matroide_de(phi, m) == sorted(tuple(sorted(L)) for L in big)
            okw = True
            for _ in range(3):
                a = [rng.randint(1, 3) for _ in range(m)]
                r = analizar(ap, a)
                okw = okw and r["ok_h"] and r["puro"] and r["artiniano"]
            print(m, gi, modo, "HALLADO", ap, "generico", generico(ap), "criterio", ok, "pesos", okw,
                  "seg %.1f" % dt, flush=True)
        else:
            print(m, gi, modo, "no hallado; mejor costo", c, ap, "seg %.1f" % dt, flush=True)
