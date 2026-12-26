"""Control por inclusión y exclusión de las cajas y por órdenes de rayos."""

from itertools import accumulate, combinations, permutations, product
from math import prod


def mover(b, i, d):
    v = list(b)
    v[i] += d
    return tuple(v)


def abanicos(rayos, P, b=(0, 0, 0)):
    if len(rayos) == 1:
        yield ()
        return
    for r in range(1, len(rayos)):
        for izq in combinations(rayos, r):
            der = tuple(d for d in rayos if d not in izq)
            A, B = sum(izq), sum(der)
            # Los dos grupos van en orden creciente de sus ejes.
            for h in ((0,) if not any(b) else (0, 1, 2)):
                i, j = [l for l in range(3) if l != h]
                s = mover(mover(mover(b, i, A), j, B), h, P)
                I = abanicos(izq, P, mover(b, j, B))
                D = abanicos(der, P, mover(b, i, A))
                for u, v in product(I, D):
                    yield ((b, s, h),) + u + v


def ideal_disjunto(cajas):
    for (b, s), (a, t) in combinations(cajas, 2):
        if all(max(b[i], a[i]) < min(s[i], t[i]) for i in range(3)):
            return False
    volumen = sum(prod(r - l for l, r in zip(b, s)) for b, s in cajas)
    # Compare con el volumen de la unión de todas las cajas desde cero.
    sitios = [s for b, s in cajas]
    cierre = 0
    for r in range(1, len(sitios) + 1):
        for G in combinations(sitios, r):
            cierre += (-1)**(r - 1) * prod(map(min, zip(*G)))
    return cierre == volumen


def escaleras(rayos):
    M = sum(rayos)
    for orden in permutations(rayos):
        yield tuple((c, M - c) for c in accumulate(orden) if c < M)


def cabe(corte, L):
    return all(any(y <= a and z <= b for a, b in L) for y, z in corte)


def control(k):
    pesos = tuple(2**(k + 1) - 2**i for i in range(k + 1))
    assert len({sum(c) for r in range(k + 2)
                for c in combinations(pesos, r)}) == 2**(k + 1)
    total = buenos = giros = auxiliares = estrictas = 0
    for P in pesos:
        rayos = tuple(d for d in pesos if d != P)
        listas = list(escaleras(rayos))
        casos = 0
        for arbol in abanicos(rayos, P):
            casos += 1
            cajas = [(b, (min(x, P), y, z))
                     for b, (x, y, z), h in arbol if b[0] < P]
            if not ideal_disjunto(cajas):
                continue
            buenos += 1
            giros += any(h != 0 and b[0] < P for b, s, h in arbol)
            corte = [(y, z) for b, (x, y, z) in cajas if x == P]
            auxiliares += any(b[0] > 0 and s[0] == P for b, s in cajas)
            L = next((l for l in listas if cabe(corte, l)), None)
            assert L is not None
            # Todas las escaleras reales tienen la misma área.
            area = sum((s[1]-b[1]) * (s[2]-b[2]) for b, s in cajas if s[0] == P)
            area_real = sum(a*b for a, b in combinations(rayos, 2))
            assert area <= area_real
            assert (area < area_real) == any(h != 0 for b, s, h in arbol)
            estrictas += area < area_real
        assert casos == prod(range(1, 2*k-2, 2)) * 2 * 6**(k-2)
        total += casos
    print(k, total, buenos, giros, auxiliares, estrictas)


if __name__ == "__main__":
    print("rayos árboles válidos con_giro con_auxiliar estrictas")
    for k in range(2, 6):
        control(k)
