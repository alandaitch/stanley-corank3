"""Control del Hecho 1.1, de la identidad de un elemento paralelo y de los Lemas 5.1 y 5.2."""
import itertools
import random
from rev_geom import pg2, geometria, fano, hvec, cl2, rango


def geos(rng, cuantas):
    out = [('fano', fano())]
    P3 = pg2(3)
    out.append(('pg23', geometria(P3, 3)))
    for _ in range(cuantas):
        q = rng.choice([3, 5])
        P = pg2(q)
        k = rng.randint(4, 7)
        while True:
            S = rng.sample(P, k)
            g = geometria(S, q)
            if rango(range(k), g[1]) == 3:
                break
        out.append(('azar%d' % q, g))
    return out


def hecho11(geo, a):
    m, rectas = geo
    dp = [sum(1 for L in rectas if p in L) for p in range(m)]
    return 1 - len(rectas) + sum(x - 1 for x in dp)


def activ(geo, a, w):
    """Monomios del Lema 5.1 para la palabra w (lista de puntos, con copias)."""
    m, rectas = geo
    n = len(w)
    mons = []
    for i, j, k in itertools.combinations(range(n), 3):
        if rango({w[i], w[j], w[k]}, rectas) < 3:
            continue
        z = n - 1 - k
        y = sum(1 for e in range(j + 1, k) if w[e] != w[k])
        L = cl2(w[j], w[k], rectas)
        x = sum(1 for e in range(i + 1, j) if w[e] not in L)
        mons.append((x, y, z))
    return mons


def es_puro(S):
    S = set(S)
    for m in S:
        for i in range(3):
            if m[i] > 0:
                q = list(m); q[i] -= 1
                if tuple(q) not in S:
                    return False
    d = max(sum(m) for m in S)
    for m in S:
        if sum(m) < d and not any(tuple(m[t] + (t == i) for t in range(3)) in S for i in range(3)):
            return False
    return True


def cond52(geo, w):
    m, rectas = geo
    n = len(w)

    def r(k, j):  # 0-indexado: #{i<j : p_i en cl(p_j p_k)}
        L = cl2(w[j], w[k], rectas)
        return sum(1 for i in range(j) if w[i] in L)
    for k in range(n):
        for j in range(k - 1):  # j+1<k
            v = r(k, j + 1)
            if j + 1 < k - 1 and j < k - 1:
                lo = min(r(k, j), r(k - 1, j)) if j < k - 1 else None
            if v != 0 and v != min(r(k, j), r(k - 1, j)) + 1:
                return False
    return True


def main():
    rng = random.Random(1)
    G = geos(rng, 12)
    # Hecho 1.1 y la identidad
    mal11 = malid = tot = 0
    for nom, g in G:
        if nom == 'pg23':
            continue
        m = g[0]
        for _ in range(3):
            a = [rng.randint(1, 3) for _ in range(m)]
            h = hvec(g, a)
            tot += 1
            if h[-1] != hecho11(g, a):
                mal11 += 1
            p = rng.randrange(m)
            difs = []
            for extra in range(3):
                b = list(a); b[p] += extra
                difs.append(hvec(g, b))
            # H_{k+1} - y H_k
            d1 = [x - y for x, y in itertools.zip_longest(difs[1], [0] + difs[0], fillvalue=0)]
            d2 = [x - y for x, y in itertools.zip_longest(difs[2], [0] + difs[1], fillvalue=0)]
            while d1 and d1[-1] == 0: d1.pop()
            while d2 and d2[-1] == 0: d2.pop()
            if d1 != d2:
                malid += 1
    print('Hecho 1.1: casos', tot, 'fallas', mal11, '| identidad paralela: fallas', malid)
    # Lema 5.1: conteo por grado y distinción, palabras al azar con pesos
    mal51 = tot51 = 0
    for nom, g in G:
        if nom == 'pg23':
            continue
        m = g[0]
        for _ in range(4):
            a = [rng.randint(1, 3) for _ in range(m)]
            w = [p for p in range(m) for _ in range(a[p])]
            rng.shuffle(w)
            mons = activ(g, a, w)
            h = hvec(g, a)
            cnt = [0] * len(h)
            for x in mons:
                cnt[sum(x)] += 1
            tot51 += 1
            if len(set(mons)) != len(mons) or cnt != h:
                mal51 += 1
    print('Lema 5.1: casos', tot51, 'fallas', mal51)
    # Lema 5.2: pesos uno, todos los órdenes (m<=6) o muestras
    mal52 = tot52 = 0
    ejemplo = None
    for nom, g in G:
        m = g[0]
        if m <= 6:
            ords = list(itertools.permutations(range(m)))
        else:
            ords = [rng.sample(range(m), m) for _ in range(300)]
        for w in ords:
            w = list(w)
            if False:
                continue
            tot52 += 1
            a = es_puro(activ(g, [1] * m, w))
            b = cond52(g, w)
            if a != b:
                mal52 += 1
                if ejemplo is None:
                    ejemplo = (nom, [sorted(L) for L in g[1] if len(L) > 2], w, a, b)
    print('Lema 5.2: órdenes', tot52, 'desacuerdos', mal52, 'ejemplo', ejemplo)


if __name__ == '__main__':
    main()
