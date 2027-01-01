"""Controles de TRES_GRUPOS con ideales completos y conteo por complementos.

Codex. 13 de diciembre de 2026. Ningún humano revisó este texto.
Solo biblioteca estándar. Uso: python3 segmentos/tres_grupos.py
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def vector_h(rectas, pesos):
    """Los independientes del dual son complementos de conjuntos de rango tres."""
    M = sum(pesos)
    masas = Counter(sum(pesos[p] for p in r) for r in rectas)
    grados = Counter(p for r in rectas for p in r)
    h = [0]*(M-2)
    for i in range(M-2):
        s = M-i
        # Un conjunto de rango dos se descuenta en su única recta.
        # Uno de rango uno se descuenta en todas las rectas por su punto.
        f = comb(M, s) - sum(c*comb(a, s) for a, c in masas.items())
        f += sum((grados[p]-1)*comb(w, s) for p, w in enumerate(pesos))
        for j in range(i, M-2):
            h[j] += f * (-1)**(j-i) * comb(M-3-i, j-i)
    return h


def geometria(n, w, grupos, arcoiris):
    # Q tiene seis puntos con tres ternas, o un único punto.
    pesos = [w]*n
    listas = []
    largas = []
    for i, grupo in enumerate(grupos):
        centros = list(range(len(pesos), len(pesos)+len(grupo)))
        listas.append(centros)
        pesos.extend(grupo)
        if len(centros) >= 3:
            largas.append(centros)
        if n == 6:
            # En cada grupo, un centro con pareja y otro con terna.
            largas.append([centros[-2], *((0, 5), (1, 4), (2, 3))[i]])
            largas.append([centros[-1], *((0, 1, 2), (0, 3, 4), (1, 3, 5))[i]])
    for terna in arcoiris:
        largas.append([listas[i][j] for i, j in enumerate(terna)])
    libres = set(combinations(range(len(pesos)), 2))
    for r in largas:
        for par in combinations(sorted(r), 2):
            libres.remove(par)
    return largas + sorted(libres), listas, pesos


def rebajas(listas, arcoiris, pesos, modo):
    R = {}
    if not arcoiris:
        return R
    if modo == 2:
        b = pesos[listas[0][0]]
        for i, j in combinations(range(3), 2):
            for a, p in enumerate(listas[i]):
                for c, q in enumerate(listas[j]):
                    if (a+c-len(listas[i])-len(listas[j])) % 2 and len(R) < len(arcoiris):
                        R[p, q] = b
    else:
        b = pesos[listas[1][0]]
        for a, p in enumerate(listas[0]):
            lugares = [q for grupo in listas[1:] for q in grupo[:-1:2]]
            for q in lugares[:sum(t[0] == a for t in arcoiris)]:
                R[p, q] = b
    assert Counter(tuple(sorted((pesos[p], pesos[q], d))) for (p, q), d in R.items()) == Counter(
        tuple(sorted(pesos[listas[i][a]] for i, a in enumerate(t))) for t in arcoiris)
    return R


def construye(n, w, rectas, listas, pesos, R):
    W = n*w
    A = [sum(pesos[p] for p in grupo) for grupo in listas]
    puntos = set()
    centros, g = [], []
    for i, grupo in enumerate(listas):
        centros.append([p for p in grupo for _ in range(pesos[p])])
        g.append([A[i]-1-max(j for j, q in enumerate(centros[i]) if q == p)
                  for p in centros[i]])
    puntos.update(product(*map(range, A)))
    for i, j in combinations(range(3), 2):
        k = 3-i-j
        for x, p in enumerate(centros[i]):
            for y, q in enumerate(centros[j]):
                altura = W + g[i][x] + g[j][y] - R.get((p, q), 0)
                a = [0]*3
                a[i], a[j] = x, y
                for z in range(altura):
                    a[k] = A[k]+z
                    puntos.add(tuple(a))
    for i, (j, k) in enumerate(((2, 1), (0, 2), (0, 1))):
        for x, p in enumerate(centros[i]):
            rayos = sorted((sum(q < n for q in r) for r in rectas if p in r and min(r) < n),
                           reverse=True)
            assert sum(rayos) == n
            a = [0]*3
            a[i] = x
            e = 0
            for r in rayos:
                e += w*r
                for y in range(e-w*r, e):
                    a[j] = A[j]+y
                    for z in range(W-e+g[i][x]):
                        a[k] = A[k]+z
                        puntos.add(tuple(a))
    if n == 6:
        # Tres ternas. Borrar los vértices del grado tres.
        for u in product(range(3), repeat=3):
            if sum(u) <= 3:
                puntos.update(product(*(range(a+w*c, a+w*c+w) for a, c in zip(A, u))))
    return puntos


def controla(n, w, grupos, arcoiris, modo):
    rectas, listas, pesos = geometria(n, w, grupos, arcoiris)
    R = rebajas(listas, arcoiris, pesos, modo)
    puntos = construye(n, w, rectas, listas, pesos, R)
    h = vector_h(rectas, pesos)
    assert Counter(map(sum, puntos)) == Counter(dict(enumerate(h)))
    for x, y, z in puntos:
        assert not x or (x-1, y, z) in puntos
        assert not y or (x, y-1, z) in puntos
        assert not z or (x, y, z-1) in puntos
        assert (x+y+z == len(h)-1 or (x+1, y, z) in puntos or
                (x, y+1, z) in puntos or (x, y, z+1) in puntos)
    print(f'Caso {modo}, n={n}, w={w}, grupos={grupos}, arcoíris={len(arcoiris)}, ideal={len(puntos)}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Se requiere Python sin -O.')
    latinas = [(i, j, (i+j) % 3) for i in range(3) for j in range(3)]
    otras = [(0, 0, 0), (0, 1, 1), (1, 1, 0), (2, 0, 1)]
    for n in (1, 6):
        for w in (1, 2, 4):
            controla(n, w, [[2, 5, 1], [4, 1], [3, 2, 6]], [], 1)
            for b in (1, 2):
                if b <= w:
                    controla(n, w, [[b]*3]*3, latinas, 2)
                    controla(n, w, [[3, 5, 4], [b]*2, [b]*2], otras, 3)
    controla(1, 1, [[1], [1], [1, 1]], [(0, 0, 0)], 2)
