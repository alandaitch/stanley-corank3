"""Control del criterio para pilas reales (sección 4) y de los coloreos de Fano (Proposición 4.2).

Criterio (lectura del revisor): para un orden de borrado j_1..j_k, existen órdenes de bloques
anidados para todos los pesos si y sólo si en cada transición s -> s+1 toda recta con al menos
tres puntos de Q_s que pasa por j_s pasa también por j_{s+1}.
"Todos los pesos" se aproxima con {1,2}^m, pesos genéricos y vectores al azar hasta 9.
"""
import itertools
import random
from rev_geom import pg2, geometria, fano, rango


def bloques(j, Q, rectas):
    out = []
    usados = set()
    for q in Q:
        if q in usados:
            continue
        L = next(L for L in rectas if j in L and q in L)
        B = frozenset(x for x in Q if x in L)
        usados |= B
        out.append(B)
    return out


def cortes(orden, a):
    s = 0
    c = []
    for B in orden[:-1]:
        s += sum(a[p] for p in B)
        c.append(s)
    return c


def par_ok(o1, o2, aj, pesos):
    for a in pesos:
        c1 = cortes(o1, a)
        for l2 in cortes(o2, a):
            if not any(l2 <= l <= l2 + a[aj] for l in c1):
                return False
    return True


def criterio(borr, P, rectas):
    Q = set(P)
    for s in range(len(borr) - 1):
        j, j2 = borr[s], borr[s + 1]
        for L in rectas:
            if j in L and len(L & Q) >= 3 and j2 not in L:
                return False
        Q.discard(j)
    return True


def existe(borr, P, rectas, pesos):
    Q = set(P)
    floors = []
    for j in borr:
        Q.discard(j)
        floors.append((j, bloques(j, sorted(Q), rectas)))
    # programación dinámica desde el piso de arriba
    vivos = [tuple(o) for o in itertools.permutations(floors[-1][1])]
    for s in range(len(floors) - 2, -1, -1):
        aj = floors[s + 1][0]
        nuevos = []
        for o1 in itertools.permutations(floors[s][1]):
            if any(par_ok(o1, o2, aj, pesos) for o2 in vivos):
                nuevos.append(o1)
        vivos = nuevos
        if not vivos:
            return False
    return True


def ordenes_borrado(P, rectas):
    """Órdenes de borrado hasta que lo que queda es colineal."""
    def rec(Q, pref):
        if rango(Q, rectas) < 3:
            yield list(pref)
            return
        for j in sorted(Q):
            R = Q - {j}
            if len(R) >= 2:
                yield from rec(R, pref + [j])
    yield from rec(frozenset(P), [])


def main():
    rng = random.Random(3)
    geos = []
    for _ in range(30):
        q = rng.choice([3, 5])
        pts = pg2(q)
        k = rng.randint(4, 6)
        while True:
            S = rng.sample(pts, k)
            g = geometria(S, q)
            if rango(range(k), g[1]) == 3:
                break
        geos.append(g)
    tot = desac = pos = 0
    ej = None
    for m, rectas in geos:
        P = list(range(m))
        pesos = [dict(enumerate(v)) for v in itertools.product([1, 2], repeat=m)]
        pesos.append({p: 4 ** p + 1 for p in P})
        for j in P:
            pesos.append({p: (1 if p == j else 4 * 2 ** p) for p in P})
        pesos += [{p: rng.randint(1, 9) for p in P} for _ in range(20)]
        for borr in ordenes_borrado(P, rectas):
            tot += 1
            c = criterio(borr, P, rectas)
            e = existe(borr, P, rectas, pesos)
            pos += e
            if c != e:
                desac += 1
                if ej is None:
                    ej = ([sorted(L) for L in rectas if len(L) > 2], borr, c, e)
    print('criterio: órdenes de borrado', tot, 'con pila para todos los pesos', pos, 'desacuerdos', desac, ej)
    # Fano: coloreos sobreyectivos sin recta de tres colores
    m, rectas = fano()
    tam = {}
    cuenta = 0
    for col in itertools.product(range(3), repeat=7):
        if len(set(col)) < 3:
            continue
        if any(len({col[p] for p in L}) == 3 for L in rectas):
            continue
        cuenta += 1
        t = tuple(sorted(col.count(c) for c in range(3)))
        tam[t] = tam.get(t, 0) + 1
    print('Fano: coloreos', cuenta, 'tamaños', tam)


if __name__ == '__main__':
    main()
