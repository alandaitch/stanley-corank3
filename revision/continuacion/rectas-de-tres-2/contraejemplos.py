"""Control de los contraejemplos de la sección 5: T3a, variante A, variantes A y B a la vez.

Buscador exacto propio: geo2.buscar_pila (órdenes vivos, todas las permutaciones de cada piso).
Segundo programa: buscar_ordenes de la revisión anterior (revision/continuacion/rectas-de-tres/comun.py).
Uso: python3 contraejemplos.py caso      (caso: t3a, A, AB)
"""
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "rectas-de-tres"))
import comun  # noqa: E402  (revisión anterior: h, Gamma, verificación, segundo buscador)
from geo2 import Geo, orden_r1, primer_centro_pa, pisos, buscar_pila, es_pila_anidada  # noqa: E402

FANO = [(2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)]
CASOS = {
    "t3a": (9, [(0, 1, 8)] + FANO, [114, 129, 123, 118, 124, 116, 113, 121, 126]),
    "A": (8, [(1, 4, 7), (1, 5, 6), (2, 4, 6), (2, 5, 7), (3, 4, 5), (3, 6, 7)], [50, 46, 45, 44, 49, 48, 47, 43]),
    "AB": (9, FANO, [7153, 7000, 6876, 6672, 6790, 6404, 6515, 6259, 6260]),
}


def segundo(geo, a, orden):
    P = pisos(geo, orden)
    masas = [[sum(a[x] for x in b) for b in Ps] for Ps in P]
    taus = [a[c] for c in orden]
    return comun.buscar_ordenes(masas, taus) is not None


def ideal_ok(m, ternas, b, orden, pila):
    """Verifica contra h el ideal de la pila con pesos b."""
    g = comun.Geo(m, ternas)
    n = sum(b)
    h = comun.h_vector(g, b)
    comps = [[sum(b[x] for x in blk) for blk in ob] for ob in pila]
    taus = [b[c] for c in orden]
    G = comun.gamma(n, taus, comps)
    ok, motivo = comun.verificar_ideal(G, n, h)
    return ok, motivo, len(G), sum(h)


def reducir(geo, a, orden, pila, rng, tope=20000):
    """Pesos chicos con el mismo orden de rangos estricto y la misma pila anidada."""
    m = geo.m
    rango = sorted(range(m), key=lambda x: (-a[x], x))
    mejor = None
    for _ in range(tope):
        vals = sorted(rng.sample(range(1, rng.choice([15, 20, 25, 30, 40])), m), reverse=True)
        b = [0] * m
        for r, x in enumerate(rango):
            b[x] = vals[r]
        if orden_r1(geo, b, orden[0]) != orden:
            continue
        if es_pila_anidada(geo, b, orden, pila):
            if mejor is None or sum(b) < sum(mejor):
                mejor = b
    return mejor


def main(caso):
    m, ternas, a = CASOS[caso]
    geo = Geo(m, ternas)
    D = max(a) - min(a)
    print("caso", caso, "pesos", a, "masa", sum(a), "w0", min(a), "D", D,
          "(CI):", min(a) > (m - 2) * D, "distintos:", len(set(a)) == m, flush=True)
    for var in ("A", "B"):
        p1, tipo = primer_centro_pa(geo, a, var)
        orden = orden_r1(geo, a, p1)
        t0 = time.time()
        pila, conteo = buscar_pila(a, pisos(geo, orden), orden)
        print("Pa", var, "tipo", tipo, "primer centro", p1, "orden", orden,
              "pila:", pila is not None, "vivos por piso", conteo, "%.1fs" % (time.time() - t0), flush=True)
        if caso != "AB":
            t0 = time.time()
            print("  segundo programa:", segundo(geo, a, orden), "%.1fs" % (time.time() - t0), flush=True)
        if tipo == "tercero":
            break
    rng = random.Random(1)
    con_pila = []
    for p1 in range(m):
        orden = orden_r1(geo, a, p1)
        try:
            P = pisos(geo, orden)
        except AssertionError:
            print("primer centro", p1, "no da orden válido")
            continue
        pila, conteo = buscar_pila(a, P, orden)
        ok = pila is not None and es_pila_anidada(geo, a, orden, pila)
        print("primer centro", p1, "orden", orden, "pila R1:", pila is not None, "control:", ok, flush=True)
        if pila is not None:
            con_pila.append((p1, orden, pila))
    print("primeros centros con pila R1:", [p for p, _, _ in con_pila], flush=True)
    for p1, orden, pila in con_pila[:2]:
        print("pila con primer centro", p1, ":", pila, flush=True)
        if sum(a) <= 150:
            print("  ideal con los pesos originales:", ideal_ok(m, ternas, a, orden, pila), flush=True)
            continue
        b = reducir(geo, a, orden, pila, rng)
        print("  pesos reducidos:", b, "masa", sum(b) if b else None, flush=True)
        if b:
            print("  misma pila anidada con b:", es_pila_anidada(geo, b, orden, pila), flush=True)
            print("  ideal contra h (ok, motivo, |Gamma|, suma h):", ideal_ok(m, ternas, b, orden, pila), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
