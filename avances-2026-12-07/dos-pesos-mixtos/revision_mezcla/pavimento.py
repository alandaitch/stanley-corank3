# Lema 5 y Corolario 6 de MEZCLA.md.
# Uso:
#   python3 pavimento.py barrido NMAX SEMILLAS   (todo L3 hasta el empaque, todo S; K = resto)
#   python3 pavimento.py cota NMAX               (L3 hasta ceil(2|A|/3), más allá del empaque)
#   python3 pavimento.py clasicos                (Corolario 6 en cinco espacios)
#   python3 pavimento.py tabla                   (tabla de la §5)
import sys
import random
from itertools import combinations
from math import comb
from nucleo import (lema5, controlar_GQ, unidad, simplice, es_ideal, es_puro, serie_de,
                    serie_bandas, serie_un_peso)


def empaque(n):
    """Máximo de ternas con cada par en a lo sumo una (cota de Schönheim, exacta)."""
    v = n * ((n - 1) // 2) // 3
    if n % 6 == 5:
        v -= 1
    return v


def subconjuntos(cols, kmax):
    for k in range(0, min(kmax, len(cols)) + 1):
        for S in combinations(cols, k):
            yield S


def barrido(nmax, semillas):
    total = 0
    fallas = 0
    for n in range(4, nmax + 1):
        cols = list(range(n - 2))
        casos = 0
        for L3 in range(0, empaque(n) + 1):
            for S in subconjuntos(cols, L3):
                K = [c for c in cols if c not in S]
                for s in range(semillas + 1):
                    rng = random.Random(1000003 * n + 1009 * L3 + s) if s else None
                    G = lema5(n, L3, S, rng)
                    r = 'faltan puntos' if G is None else controlar_GQ(n, L3, G, S, K)
                    if r:
                        fallas += 1
                        if fallas <= 5:
                            print('FALLA n=%d L3=%d S=%s: %s' % (n, L3, S, r))
                casos += 1
        total += casos
        print('n = %2d: empaque %2d, casos (L3, S) %6d' % (n, empaque(n), casos))
    print('total de casos (L3, S): %d; construcciones por caso: %d; fallas: %d' % (total, semillas + 1, fallas))
    # cifra comparable con la nota: L3 desde 1
    for nm in (12, 13):
        c1 = sum(sum(1 for _ in subconjuntos(list(range(n - 2)), L3))
                 for n in range(4, nm + 1) for L3 in range(1, empaque(n) + 1))
        c0 = sum(sum(1 for _ in subconjuntos(list(range(n - 2)), L3))
                 for n in range(4, nm + 1) for L3 in range(0, empaque(n) + 1))
        print('casos con n <= %d: %d con L3 >= 1; %d con L3 >= 0' % (nm, c1, c0))


def cota(nmax):
    """Prueba el conteo: L3 <= ceil(2|A|/3) basta, con todo S, |S| <= L3."""
    for n in range(4, nmax + 1):
        Atam = comb(n - 2, 2)
        tope = -(-2 * Atam // 3)
        cols = list(range(n - 2))
        ok = 0
        mal = 0
        for L3 in range(0, tope + 3):
            for S in subconjuntos(cols, L3):
                G = lema5(n, L3, S)
                r = 'faltan puntos' if G is None else controlar_GQ(n, L3, G, S, [c for c in cols if c not in S])
                if L3 <= tope:
                    if r:
                        mal += 1
                    else:
                        ok += 1
        # primer L3 que falla con S vacío
        primero = None
        for L3 in range(0, Atam + 2):
            G = lema5(n, L3, ())
            if G is None or controlar_GQ(n, L3, G, (), cols):
                primero = L3
                break
        print('n = %2d: |A| = %3d, ceil(2|A|/3) = %3d, empaque %3d; casos con L3 <= ceil: %d bien, %d mal; con S vacío falla desde L3 = %s'
              % (n, Atam, tope, empaque(n), ok, mal, primero))


def recta_lista(lineas):
    return [sorted(L) for L in lineas]


def clasicos():
    esp = {}
    esp['Fano'] = (7, [[0, 1, 2], [0, 3, 4], [0, 5, 6], [1, 3, 5], [1, 4, 6], [2, 3, 6], [2, 4, 5]])
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: k for k, p in enumerate(pts)}
    rectas = set()
    for p in pts:
        for q in pts:
            if p < q:
                dx, dy = q[0] - p[0], q[1] - p[1]
                rectas.add(frozenset(idx[((p[0] + t * dx) % 3, (p[1] + t * dy) % 3)] for t in range(3)))
    ag = recta_lista(rectas)
    esp['AG(2,3)'] = (9, ag)
    # Pappus: AG(2,3) sin una clase paralela (la de dirección (0,1))
    vert = [L for L in ag if len({pts[p][0] for p in L}) == 1]
    esp['Pappus'] = (9, [L for L in ag if L not in vert])
    # Möbius-Kantor: AG(2,3) sin un punto
    mk = [[p - 1 for p in L] for L in ag if 0 not in L]
    esp['Möbius-Kantor'] = (8, mk)
    # Desargues: pares de {0..4}, rectas = ternas
    pares = list(combinations(range(5), 2))
    ip = {p: k for k, p in enumerate(pares)}
    des = [[ip[p] for p in combinations(t, 2)] for t in combinations(range(5), 3)]
    esp['Desargues'] = (10, recta_lista(des))
    for nombre, (n, lineas) in esp.items():
        # control del espacio: cada par en a lo sumo una recta
        visto = set()
        for L in lineas:
            for p, q in combinations(L, 2):
                assert (p, q) not in visto
                visto.add((p, q))
        L3 = len(lineas)
        hb = serie_bandas(n, [3] * L3)
        ht = serie_un_peso(n, lineas)
        cols = list(range(n - 2))
        G = lema5(n, L3, ())
        r = controlar_GQ(n, L3, G, (), cols)
        F = {(x, y, 0) for x in range(n - 2) for y in range(n - 2 - x)}
        Gp = {(x, y, z - 1) for (x, y, z) in G if z >= 1}
        hp = [hb[i + 1] - (i + 2) for i in range(n - 3)]
        okp = es_ideal(Gp)[0] and es_puro(Gp, n - 4)[0] and serie_de(Gp) == hp
        print('%-14s n=%2d L3=%2d serie BANDAS %s = soportes %s; G_Q^0: %s; contiene F: %s; '
              "G' puro con h' = %s: %s"
              % (nombre, n, L3, hb, hb == ht, 'correcto' if r is None else r, F <= G, hp, okp))


def tabla():
    for n in range(4, 14):
        Atam = comb(n - 2, 2)
        tope = -(-2 * Atam // 3)
        gen = n * ((n - 1) // 2) // 3
        print('n = %2d: ceil(2 C(n-2,2)/3) = %3d; n floor((n-1)/2)/3 = %3d; empaque %3d; n(n-1)/6 <= (n-2)(n-3)/3: %s'
              % (n, tope, gen, empaque(n), n * (n - 1) / 6 <= (n - 2) * (n - 3) / 3))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'barrido':
        barrido(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'cota':
        cota(int(sys.argv[2]))
    elif modo == 'clasicos':
        clasicos()
    elif modo == 'tabla':
        tabla()


def negativos(nmax):
    """Controles negativos: sin respetar la clase R, o sin respetar X, el Lema 5 falla."""
    from nucleo import simplice as simp
    import itertools
    sin_R = [0, 0]
    sin_X = [0, 0]
    for n in range(5, nmax + 1):
        d = n - 3
        cols = list(range(n - 2))
        A = [p for p in simp(d) if sum(p) == d and p[2] >= 1]
        for L3 in range(1, empaque(n) + 1):
            for S in subconjuntos(cols, L3):
                K = [c for c in cols if c not in S]
                # (1) borra todo lo que pueda de A, empezando por la clase mínima
                G = simp(d)
                for j in S:
                    G.discard(unidad(n, j))
                clases = {r: [p for p in A if (p[1] - p[2]) % 3 == r] for r in range(3)}
                R = min(range(3), key=lambda r: len(clases[r]))
                orden = sorted(clases[R]) + sorted(p for p in A if p not in clases[R])
                for p in orden[:L3 - len(S)]:
                    G.discard(p)
                sin_R[0] += 1
                if controlar_GQ(n, L3, G, S, K):
                    sin_R[1] += 1
                # (2) respeta R pero borra primero los puntos de X
                X = sorted((x, d - 1 - x, 1) for x in S if x + 1 in S)
                if not X:
                    continue
                G = simp(d)
                for j in S:
                    G.discard(unidad(n, j))
                libres = X + sorted(p for p in A if (p[1] - p[2]) % 3 != R and p not in X)
                if L3 - len(S) < len(X):
                    continue
                for p in libres[:L3 - len(S)]:
                    G.discard(p)
                sin_X[0] += 1
                if controlar_GQ(n, L3, G, S, K):
                    sin_X[1] += 1
    print('negativo 1, borra primero la clase mínima R: %d casos, %d fallan' % tuple(sin_R))
    print('negativo 2, borra primero los puntos de X: %d casos, %d fallan' % tuple(sin_X))


if __name__ == '__main__' and sys.argv[1] == 'negativos':
    negativos(int(sys.argv[2]))
