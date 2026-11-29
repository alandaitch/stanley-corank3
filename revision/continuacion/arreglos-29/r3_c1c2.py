"""Revisor 3: controles C1 (coordenadas) y C2 (bosques de ternas)."""
import random
from fractions import Fraction as Fr
from itertools import combinations, permutations
from r3_comun import bloques, es_pg, chequeo_teorema, h_dual

random.seed(3)


def criterio(P):
    """Terna de apices -> True si cumple C1 con alguna asignacion de roles (E, N, SO)."""
    for E, N, SO in permutations(P):
        if SO[0] < N[0] < E[0] and SO[1] < E[1] < N[1] and SO[0] - SO[1] == N[0] - E[1]:
            return True
    return False


def c1(nrep=1500):
    malos = 0; nbl = 0; pares_mal = 0
    for _ in range(nrep):
        m = random.randint(3, 7)
        while True:
            aps = [(random.randint(0, 25), random.randint(0, 25)) for _ in range(m)]
            if es_pg(aps):
                break
        B = bloques(aps)
        tri = {b for b in B if len(b) == 3}
        if any(len(b) > 3 for b in B):
            malos += 1
        for t in combinations(range(m), 3):
            P = [aps[i] for i in t]
            if criterio(P) != (frozenset(t) in tri):
                malos += 1
        for b in tri:
            nbl += 1
            P = [aps[i] for i in b]
            opp = [(u, v) for u, v in combinations(P, 2) if (u[0] - v[0]) * (u[1] - v[1]) < 0]
            if len(opp) != 1:
                pares_mal += 1
    return malos, nbl, pares_mal


def rpos():
    return Fr(random.randint(1, 10**6), random.randint(1, 10**3))


def construir():
    """Bosque al azar con la receta de C2. Devuelve apices, ternas."""
    tot = random.randint(3, 9)
    aps = []
    triples = []
    en_terna = []
    while True:
        libres = tot - len(aps)
        if libres < 2 or random.random() < 0.15:
            break
        if en_terna and random.random() < 0.75 and libres >= 2:
            ci = random.choice(en_terna)
            c = aps[ci]
            rol = random.choice('ENS')
            t, t1, t2 = rpos(), rpos(), rpos()
            if rol == 'E':
                v = (c[0] - t, c[1]); nuevos = [(v[0], v[1] + t1), (v[0] - t2, v[1] - t2)]
            elif rol == 'N':
                v = (c[0], c[1] - t1); nuevos = [(v[0] + t, v[1]), (v[0] - t2, v[1] - t2)]
            else:
                v = (c[0] + t2, c[1] + t2); nuevos = [(v[0] + t, v[1]), (v[0], v[1] + t1)]
            idx = [ci, len(aps), len(aps) + 1]
        elif libres >= 3:
            v = (Fr(random.randint(-10**6, 10**6), 997), Fr(random.randint(-10**6, 10**6), 991))
            t, t1, t2 = rpos(), rpos(), rpos()
            nuevos = [(v[0] + t, v[1]), (v[0], v[1] + t1), (v[0] - t2, v[1] - t2)]
            idx = [len(aps), len(aps) + 1, len(aps) + 2]
        else:
            break
        aps += nuevos
        triples.append(frozenset(idx))
        en_terna += [i for i in idx if i not in en_terna]
    while len(aps) < tot:
        aps.append((Fr(random.randint(-10**6, 10**6), 983), Fr(random.randint(-10**6, 10**6), 977)))
    return aps, triples


def c2(nrep=500):
    stats = dict(casos=0, pg=0, bloques_ok=0, teorema_ok=0, h_ok=0, ternas=0, salteados=0)
    fallas = []
    for _ in range(nrep):
        while True:
            aps, triples = construir()
            m = len(aps)
            # excluir el caso de una sola terna con todos los puntos (rango 2)
            if not (len(triples) == 1 and m == 3):
                break
            stats['salteados'] += 1
        stats['casos'] += 1
        stats['ternas'] += len(triples)
        if es_pg(aps):
            stats['pg'] += 1
        B = bloques(aps)
        B3 = {b for b in B if len(b) >= 3}
        ok_b = B3 == set(triples) and all(len(b) == 2 for b in B if b not in B3)
        stats['bloques_ok'] += ok_b
        w = [random.randint(1, 2) for _ in range(m)]
        while sum(w) > 13:
            w[random.randrange(m)] = 1
        res, beta = chequeo_teorema(aps, w)
        th = all(res.get(k) for k in ['arista_lcm', 'artiniano', 'hilbert', 'puro', 'nmax_beta'])
        stats['teorema_ok'] += th
        h = h_dual(m, w, triples)
        n = sum(w)
        hok = th and res['hil'][:n - 2] == h and all(x == 0 for x in res['hil'][n - 2:])
        stats['h_ok'] += hok
        if not (ok_b and th and hok):
            fallas.append((aps, triples, w, res))
    return stats, fallas


if __name__ == '__main__':
    print('C1 (malos, bloques, pares_mal):', c1())
    st, fa = c2()
    print('C2:', st)
    for f in fa[:3]:
        print('FALLA', f)
