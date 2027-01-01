"""Control del criterio local y de las obstrucciones por estados."""
from collections import Counter
from itertools import combinations, product
from math import comb

assert __debug__


def capa(d):
    return {(x, y, d-x-y) for x in range(d+1) for y in range(d-x+1)}


def mover(t, i, paso=1):
    return t[:i]+(t[i]+paso,)+t[i+1:]


def regla(t, i, v):
    return v[i] > t[i] and all(v[j] <= t[j] for j in range(3) if j != i)


def planos(d):
    puntos = sorted(capa(d))
    vecinos = {v: {mover(v, i, -1) for i in range(3) if v[i]} for v in capa(d+1)}
    conos = {(t, i): {u for u in puntos if all(u[j] <= t[j] or i == j
                                                for j in range(3))}
             for t in puntos for i in range(3)}
    pares = [(u, v) for u, v in combinations(puntos, 2)
             if sum(abs(a-b) for a, b in zip(u, v)) == 2]
    U = [{mover(v, i) for i in range(3)} for v in capa(d-1)]
    D = [p for p in vecinos.values() if len(p) == 3]
    ok = 0
    for mascara in range(1 << len(puntos)):
        T = {t for j, t in enumerate(puntos) if mascara >> j & 1}
        F = set(puntos) - T
        B = {v for v, p in vecinos.items() if p <= T}
        assert len(vecinos)-len(B) == (3*len(F)-sum(t in F and u in F for t, u in pares)
                                       + sum(c <= F for c in D))
        inferiores = {mover(t, i, -1) for t in T for i in range(3) if t[i]}
        assert len(capa(d-1)-inferiores) == sum(c <= F for c in U)
        if not all(any(conos[t, i] <= T for i in range(3)) for t in T):
            continue
        Z = set().union(*(conos[t, 2] for t in T
                          if not (conos[t, 0] <= T or conos[t, 1] <= T)))
        firma = {t: 2 for t in Z}
        R = T - Z
        a = b = 0
        for k in reversed(range(d+1)):
            fila = [t for t in puntos if t[2] == k and t in R]
            A = sum(conos[t, 0] <= R for t in fila)
            C = sum(conos[t, 1] <= R for t in fila)
            assert A >= a and C >= b and len(fila) >= a+b and A+C >= len(fila)
            a = min(A, len(fila)-b)
            b = len(fila)-a
            firma.update({t: int(j < b) for j, t in enumerate(fila)})
        assert set(firma) == T
        assert all(all(firma[u] == i for u in conos[t, i]) for t, i in firma.items())
        imagenes = {mover(t, i) for t, i in firma.items()}
        assert len(imagenes) == len(T) and imagenes <= B
        assert all(not regla(t, i, v) for v in B-imagenes for t, i in firma.items())
        ok += 1
    print('Grado', d, 'conjuntos', 1 << len(puntos), 'con firma', ok)


def vector(grupos, prolongar=False):
    # Complementos de independientes del dual, contados por tamaño.
    n = sum(grupos)+int(prolongar)
    d = n-3
    H = [0]*(d+1)
    partes = []
    inicio = 0
    for g in grupos:
        partes.append(set(range(inicio, inicio+g)) | ({n-1} if prolongar else set()))
        inicio += g
    for t in range(3, n+1):
        k = n-t
        buenos = sum(not any(set(U) <= L for L in partes) for U in combinations(range(n), t))
        for i in range(t-2):
            H[k+i] += buenos*(-1)**i*comb(t-3, i)
    return H


def ejemplos(grupos, ausencias, ejes):
    previo = None
    for d, (g, aus) in enumerate(zip(grupos, ausencias, strict=True)):
        T = capa(d) - {tuple(map(int, h)) for h in aus.split()}
        G = set().union(*(set(product(*(range(i+1) for i in v))) for v in T))
        H = Counter(map(sum, G))
        assert vector(g) == [H[j] for j in range(d+1)]
        if previo is not None:
            i = ejes[d-1]
            imagenes = {mover(t, i) for t in previo}
            assert imagenes <= T
            assert all(not regla(t, i, v) for v in T-imagenes for t in previo)
        previo = T
    hp = vector(g, True)
    assert hp[:-1] == vector(g)
    B = {v for v in capa(d+1) if all(mover(v, i, -1) in T for i in range(3) if v[i])}
    bloqueados = [u for u in T if not any(
        all(t in T for t in capa(d) if all(i == j or t[j] <= u[j] for j in range(3)))
        for i in range(3))]
    assert bloqueados
    print('Rayos', g, 'serie siguiente', hp, 'admisibles', len(B),
          'caras sin color', len(bloqueados))


if __name__ == '__main__':
    for d in range(5):
        planos(d)
    ejemplos([(2, 1), (2, 2), (3, 2), (3, 3), (3, 3, 1), (3, 3, 2), (3, 3, 3)],
             ['', '', '200', '300 030', '400 040', '500 050', '600 060 006'], [1, 1, 0, 0, 0, 0])
    ejemplos([(2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4)],
             ['', '', '002', '102 003', '202 112 103 004', '302 212 203 122 113 005'], [1]*5)
