"""Comprobaciones independientes de NUEVE_UNITARIOS.md. Python 3 estándar."""

from collections import Counter
from itertools import product
from math import comb


def sombra(S):
    return S | {(x-1, y) for x, y in S if x} | {(x, y-1) for x, y in S if y}


def particiones(n, minimo=1):
    if not n:
        yield ()
    for a in range(minimo, n+1):
        for p in particiones(n-a, a):
            yield (a,) + p


def escalera(cortes, libres):
    B = max(cortes)
    W = sum(cortes)+libres
    T = W-B
    pares = [c for c in cortes if not c % 2]
    impares = [c for c in cortes if c % 2]
    t = len(impares)
    # 0 designa una posición libre de ancho uno.
    impares = [0]*libres + impares
    e = len(impares)//2
    if W % 2:
        bajos = impares[:e]
        altos = impares[e:]
        orden = [a for par in zip(altos, bajos) for a in par]+[altos[-1]]
    else:
        orden = impares
    orden = pares+orden if B % 2 else orden+pares
    assert orden[-1] == B
    E = {(x, y) for x in range(W) for y in range(W-x)}
    z = 0
    for c in orden:
        if c:
            for x in range(c):
                for y in range(c-x):
                    E.remove((z+x, W-z-c+y))
        z += max(1, c)
    assert z == W and sombra(E) == E
    assert all(x < T and y < W for x, y in E)
    assert all((x, y) in E for x in range(T) for y in range(max(B, T-x)))
    plazas = {(x-1, y-1) for x, y in E if x % 2 and y % 2}
    L = len(E)-4*len(plazas)
    assert L <= W+T
    if W % 2:
        assert L == sum(pares)+2*sum(max(1, c) for c in bajos)+e+libres-4*min(e, libres)
        limite = 2*W + (t-2*max(impares)-1 if t else 0)
    else:
        assert L <= W-e+libres
        limite = 2*W+libres
    assert 2*L <= limite
    return E, plazas, W, T, B


def zonas(E, plazas, W, T, B, libres, cuenta):
    P = 2 if T >= 17 else int(T >= 11 or min(T, B) >= 8)
    q = len(plazas)
    for D in sorted({0, q//2, q-1, *range(q, q+3*P+1)}):
        if D < 0:
            continue
        g = (2*len(E)-8*D-W-T+2)//3
        if g < libres:
            continue
        H = len(E)-3*D-g
        F = 3*H-(len(E)-D)
        assert F >= W+T-2
        p = max(0, (D-q+2)//3)
        ocupadas = set()
        if p:
            ocupadas = {(x, y) for x in range(0, 6*p+2, 2) for y in range(0, 8, 2)
                        if (x < 6*p and y < 6) or y < 4 or x < 6*p-2}
        assert ocupadas <= plazas and len(ocupadas) <= D-3*p <= q
        k = D-3*p-len(ocupadas)
        ocupadas |= set(sorted(plazas-ocupadas, key=lambda c: c[::-1])[:k])
        I = {(x+i, y+j) for x, y in ocupadas for i, j in product((0, 1), repeat=2)}
        assert sombra(I) == I
        S = {(x+1, y+1) for x, y in ocupadas if x >= 6*p or y >= 6}
        S |= {(x+e, y+e) for x in range(0, 6*p, 3) for y in range(0, 6, 3) for e in (1, 2)}
        assert len(sombra(S)) == 3*len(S)
        assert len(I-sombra(S)) == D and sombra(sombra(S)) == I
        C = E-I
        assert len(I-sombra(S | C)) == D
        opciones = []
        for i in range(3):
            color = {(x, y) for x, y in C if (x-y) % 3 == i}
            opciones.append(color | (C-sombra(color)))
        A = min(opciones, key=len)
        assert len(S)+len(A) <= H <= len(S)+len(C)
        S |= A | set(sorted(C-A)[:H-len(S)-len(A)])
        assert len(S) == H and len(sombra(S)) == len(E)-D and sombra(sombra(S)) == E
        cuenta[p] += 1


def control_tableros():
    total = 0
    cuenta = Counter()
    for W in range(7, 18):
        for l in range(W):
            for c in particiones(W-l):
                if W-max(c) < 6:
                    continue
                datos = escalera(c, l)
                total += 1
                if W <= 12:
                    zonas(*datos, l, cuenta)
    for W in range(13, 54):
        for c in [(1,)*W, (2,)*(W//2), (1,)*(W-8)+(8,), (1,)*(W-9)+(9,)]:
            l = W-sum(c)
            zonas(*escalera(c, l), l, cuenta)
    print("Tableros hasta W=17", total)
    print("Coberturas de prueba con 0, 1 y 2 zonas", [cuenta[i] for i in range(3)])
    assert all(cuenta[i] for i in range(3))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    control_tableros()
