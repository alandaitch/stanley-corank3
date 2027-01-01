"""Pasos locales contra enumeración de firmas. Python 3.12."""
from itertools import combinations, product
from collections import Counter

assert __debug__
E = frozenset(range(3))


def capa(d):
    return frozenset((x, y, d-x-y) for x in range(d+1) for y in range(d-x+1))


def partes(U):
    for k in range(len(U)+1):
        yield from map(frozenset, combinations(sorted(U), k))


def mover(t, i, h=1):
    return t[:i]+(t[i]+h,)+t[i+1:]


def abajo(V):
    return frozenset(mover(v, i, -1) for v in V for i in E if v[i])


def cono(v, t, i):
    return all(j == i or v[j] <= t[j] for j in E)


def directo(T, listas, superiores):
    """Sin usar criterios. Enumerar firmas, imágenes y agregados."""
    validos = set()
    for p in product(*(listas[t] for t in T)):
        color = dict(zip(T, p))
        if any(cono(u, t, i) and color[u] != i for t, i in color.items() for u in T):
            continue
        imagen = frozenset(mover(t, i) for t, i in color.items())
        assert len(imagen) == len(T)
        libres = [v for v in superiores-imagen
                  if all(v[i] <= t[i] or not cono(v, t, i) for t, i in color.items())]
        for extra in partes(libres):
            validos.add(imagen | extra)
    return validos


def firma(T, listas, C):
    def sirve(t, i):
        return all(i in listas[u] for u in C[t, i])

    reglas = {t: {i for i in E if sirve(t, i)} for t in T}
    if not all(reglas.values()):
        return False
    Z = set().union(*(C[t, 2] for t in T if reglas[t] == {2}))
    resto = T-Z
    forzados = [t for t in resto if 1 not in reglas[t]]
    X = {u for u in resto if any(u[0] >= t[0] and u[1] <= t[1] for t in forzados)}
    color = {t: 2 if t in Z else int(t not in X) for t in T}
    assert all(i in listas[t] and all(color[u] == i for u in C[t, i])
               for t, i in color.items())
    return True


def comparar(T, listas, C, V):
    for t in T:
        for i in listas[t]:
            if not all(i in listas[u] for u in C[t, i]):
                continue
            if all(mover(u, i) in V for u in C[t, i]) and all(
                    v[i] <= t[i] or not cono(v, t, i) or mover(v, i, -1) in T
                    for v in V):
                break
        else:
            return False
    return True


def algoritmos(T, listas, C, B):
    L = B-T
    U = {mover(t, i) for t in B for i in E if abajo({mover(t, i)}) <= B}
    U0 = {v for v in U if abajo({v}) <= T}
    W = sorted(U-U0)
    vecinos = {v: [i for i in E if v[i] and mover(v, i, -1) in T] for v in W}
    assert len(W) <= 3*len(L) and all(len(h) <= 2 for h in vecinos.values())
    general = set()
    chico = set()
    for seleccion in partes(W):
        if not (L <= abajo(seleccion)):
            continue
        candidatos = U0 | seleccion
        # El algoritmo pequeño prohíbe imágenes fuera y aplica la condición (4).
        D = {t: {i for i in listas[t] if mover(t, i) in candidatos and
                 all(mover(u, i) not in seleccion or not cono(u, t, i) for u in L)}
             for t in T}
        if len(candidatos) >= len(B) and firma(T, D, C):
            chico.update(range(len(B), len(candidatos)+1))
        # El general especifica qué candidatas son agregados y cuáles imágenes.
        opciones = [[None]+vecinos[v] for v in seleccion]
        for eleccion in product(*opciones):
            b = sum(i is not None for i in eleccion)
            a = len(seleccion)-b
            if not 0 <= len(T)-b <= len(U0):
                continue
            D = {t: {i for i in listas[t] if mover(t, i) in candidatos} for t in T}
            for w, i in zip(seleccion, eleccion):
                if i is None:
                    for t in T:
                        D[t] = {j for j in D[t] if w[j] <= t[j] or not cono(w, t, j)}
                else:
                    D[mover(w, i, -1)].intersection_update([i])
            if firma(T, D, C):
                general.update(range(len(T)+a, len(candidatos)+1))
    return general, chico


def controlar(d, restringir):
    base, siguientes = capa(d), capa(d+1)
    cuenta = Counter()
    for T in partes(base):
        listas = {t: E-{(t[0]+2*t[1]) % 3} if restringir else E for t in T}
        C = {(t, i): {u for u in T if cono(u, t, i)} for t in T for i in E}
        oracle = directo(T, listas, siguientes)
        for V in partes(siguientes):
            assert comparar(T, listas, C, V) == (V in oracle)
            cuenta['parejas'] += 1
        cuenta['compatibles'] += len(oracle)
        paredes = {(abajo(V), len(V)) for V in oracle}
        for L in partes(base-T):
            if len(L) > 2:
                continue
            B = T | L
            G, S = algoritmos(T, listas, C, B)
            posibles = {s for R, s in paredes if R == B}
            assert G == posibles
            assert S == {s for s in posibles if s >= len(B)}
            cuenta['capas'] += 1
            cuenta['tamaños generales'] += len(G)
            cuenta['tamaños pequeños'] += len(S)
    print(d, 'listas' if restringir else 'libre', dict(cuenta))


if __name__ == '__main__':
    for d in range(3):
        for restringir in (False, True):
            controlar(d, restringir)
