"""Tres rayos por un cruce. Control de RADIAX1–3. Python 3.12, aserciones activas."""
from itertools import accumulate
from collections import Counter
from random import Random
from asignar_tres_rayos import verificar
import json
import sys


def perfil(a):
    return list(accumulate(a, initial=0))


def construir(A, B, C, tabla, o=0, probar=True):
    """La tabla indica índices de B. El valor -1 representa una pareja ordinaria."""
    q = len(A)
    r = len(B)
    assert len(C) == q >= 2 and 1 <= r <= q and o >= 0
    w = A+B+C+([o] if o else [])
    assert all(type(z) is int and z > 0 for z in w)
    modelo = [-1]*(q-r)+list(range(r))
    assert len(tabla) == q and all(sorted(X) == modelo for X in tabla)
    assert all(sorted(X) == modelo for X in zip(*tabla))
    b = [[B[t] if t >= 0 else 0 for t in X] for X in tabla]
    V = [perfil([b[i][(i+h) % q] for h in range(q)]) for i in range(q)]
    H = [perfil([b[(i+h+1) % q][i] for h in range(q)]) for i in range(q)]
    for i in range(q):
        if i < q-1:
            assert all(0 <= V[i][k+1]-V[i+1][k] <= A[i+1] for k in range(1, q))
            assert all(0 <= H[i][k+1]-H[i+1][k] <= C[i+1] for k in range(1, q))
            assert b[i][i] <= A[i+1]+b[i+1][i] <= sum(w)
            assert b[i+1][i] <= C[i+1]+b[i+1][i+1]
        else:
            assert b[i][i] <= b[0][i]
    X, Y = perfil(A), perfil(C)
    marcas = set()
    for i in range(q):
        y = Y[i]
        x = X[i+1]
        for j in list(range(i, q))+list(range(i)):
            h = b[i][j]+(C[j] if j >= i else 0)
            y += h
            if h:
                marcas.add((X[i+1], y))
        for j in list(range(i+1, q))+list(range(i+1)):
            h = b[j][i]+(A[j] if j > i else 0)
            x += h
            if h:
                marcas.add((x, Y[i+1]))
        assert y == sum(B)+Y[q] and x == sum(B)+X[q]
    W = sum(w)-o
    assert len(marcas) == q*(q+r)
    assert len([(x,y) for x,y in marcas if x+y == W]) == 2
    G = {(x,y,W+o-x-y) for x,y in marcas if x+y < W+o}
    assert min(min(P) for P in G) >= 1
    L = []
    p = [2*q+r] if o else []
    for l, m in ((0, q), (q, q+r), (q+r, 2*q+r)):
        bloque = list(range(l, m))+p
        if len(bloque) > 1:
            L.append(bloque)
    for i in range(q):
        for j in range(q):
            t = tabla[i][j]
            if t >= 0:
                L.append([i, q+t, q+r+j])
    if probar:
        return verificar(w, L, G)
    return w, L, G


def ejemplo():
    q = 13
    B = [1,4,10,2,8,5,13,6,7,12,9,11,3]
    A = [14+2*i for i in range(q)]
    C = [15+2*i for i in range(q)]
    T = [[(j-i) % q for j in range(q)] for i in range(q)]
    return construir(A, B, C, T, 40)


def ensayos():
    rng = Random(51)
    stats = Counter()
    for q in range(2, 12):
        for _ in range(9):
            h = (q-1)//2
            delta = rng.randint(0, 3) if h else 0
            base = max(1, h*delta)
            B = [base, base+delta]+[base+rng.randint(0, delta) for _ in range(q-2)]
            u = base+(h+1)*delta
            A, C = [[1]+[u+rng.randrange(3) for k in range(q-1)] for a in range(2)]
            X, Y = [rng.sample(range(q), q) for a in range(2)]
            k = Y.index(X[-1])
            Y[k], Y[-1] = Y[-1], Y[k]
            T = [[(j-i) % q for j in Y] for i in X]
            for o in (0, 5):
                z = construir(A, B, C, T, o)
                stats["RADIAX1"] += 1
                stats["maximales"] += len(z["maximales"])
            r = rng.randint(1, q)
            B = [rng.randint(1, 10) for _ in range(r)]
            f = rng.sample(list(range(r))+[-1]*(q-r), q)
            if (B+[0])[f[0]] > (B+[0])[f[-1]]:
                f.reverse()
            T = [[f[(j-i) % q] for j in range(q)] for i in range(q)]
            A, C = [[1]+[max(B)+rng.randint(0, 3) for k in range(q-1)] for a in range(2)]
            for o in (0, 7):
                z = construir(A, B, C, T, o)
                stats["RADIAX2"] += 1
                stats["parciales"] += int(r < q)
                stats["maximales"] += len(z["maximales"])
    print(dict(sorted(stats.items())))
    z = ejemplo()
    print("Ejemplo", len(set(z["pesos"])), sum(z["pesos"]), len(z["largas"]),
          len(z["maximales"]), len(z["h"]), sum(z["h"]))


if __name__ == "__main__":
    if sys.argv[1:] == ["--ejemplo"]:
        print(json.dumps(ejemplo(), separators=(",", ":")))
    else:
        ensayos()
