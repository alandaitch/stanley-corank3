"""P1 por dos filas libres y una cola de fichas. Ningún humano revisó este código.

Para cada prefijo de la segunda fila se busca un prefijo de la primera
de igual longitud, con el ancho correcto. Al seguir, los lugares de la
recta conservan su posición. Se verifica aparte la pila propuesta entera.
"""
from functools import lru_cache
from itertools import permutations


def enlace(antes, despues, cadena, delta, a):
    n = len(antes)
    todo = (1 << n) - 1
    pesos = []
    for fila in (antes, despues):
        vals = [sum(a[p] for p in clase) for clase in fila]
        masas = [0] * (1 << n)
        for mask in range(1, 1 << n):
            masas[mask] = masas[mask & (mask-1)] + vals[(mask & -mask).bit_length()-1]
        pesos.append(masas)
    prioridad = [0] * n
    for i, j in zip(cadena, cadena[1:]):
        prioridad[j] = 1 << i
    # De dos filas reflejadas basta buscar la que pone la ficha antes de X.
    # Minimizar intercambios favorece regiones con menos pesos de anfitriones.
    @lru_cache(None)
    def ruta(s, t, cambios):
        if s == todo:
            return ()
        js = [j for j in range(n) if not (t >> j & 1) and prioridad[j] & ~t == 0]
        for interc in range(min(1, cambios)+1):
            for j in js:
                v = t | (1 << j)
                for i in (range(n) if interc else (j,)):
                    if s >> i & 1 or (interc and i == j):
                        continue
                    u = s | (1 << i)
                    if 0 <= pesos[0][u] - pesos[1][v] <= delta:
                        r = ruta(u, v, cambios - interc)
                        if r is not None:
                            return ((i, j),) + r
        return None
    for lim in (0, 2, 3, n):
        camino = ruta(0, 0, lim)
        if camino:
            return tuple(zip(*camino))
    return None


def propuesta(g, a):
    T = sorted(g.R[:3], key=a.get, reverse=True)
    d, e = sorted(g.R[3:], key=a.get, reverse=True)
    if a[e] > a[T[1]]:
        return None
    lugar = {}
    for h in g.L:
        for l in g.lines:
            if h in l:
                for r, s in permutations(l & set(g.R), 2):
                    lugar[r, s] = h
    def fila(p, vivos):
        return [frozenset([h] + [s for s in vivos if lugar[p, s] == h]) for h in g.L]
    ini = fila(d, T + [e])
    for c, b, f in permutations(T):
        if a[e] > a[b]:
            continue
        restante = [b, f, e] if a[e] <= a[f] else [b, e, f]
        pivotes = [c] + restante
        cuerpo = [fila(p, pivotes[i+1:]) for i, p in enumerate(pivotes)]
        cadena = [g.L.index(lugar[e, p]) for p in (c, b, f)]
        cadena.append(g.L.index(lugar[c, b]))
        resultado = enlace(ini, cuerpo[0], cadena, a[c], a)
        if resultado:
            primera, otras = resultado
            filas = [[ini[i] for i in primera]] + [[f[i] for i in otras] for f in cuerpo]
            return dict(familia='P1', orden=[d] + pivotes, filas=filas)
    return None
