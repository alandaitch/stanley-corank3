"""Control independiente ODMX con distancias de herencia. Python 3.10 o posterior."""
from collections import Counter
from itertools import product
from math import gcd

tot = Counter()


def pasos(D, C):
    # Se usan coordenadas en longitud original. El gran hueco queda fuera.
    return [(p, b) for p in list(range(C,D,C))+[D] for b in range(0,p,C)]


def posibles(D, C, anterior=None):
    # Todas las distancias L hasta 2D entre esquinas arbitrarias de una fila previa.
    # Si se aporta un conjunto anterior, se ensayan los pares adyacentes heredados.
    A = set()
    P = pasos(D, C)
    for a in range(0, D, C):
        pendientes = [(a, a)]
        while pendientes:
            d, b = pendientes.pop()
            for p, c in P:
                if p <= b or d+p-b > 2*D:
                    continue
                if anterior is not None and b and c and (b-C, c-C, p-C) not in anterior:
                    continue
                nuevo = d+p-b
                if (a,c,nuevo) not in A:
                    A.add((a,c,nuevo))
                    pendientes.append((nuevo,c))
    return A


def lados(q, D, C):
    # Explorar ambos lados por reflexión. Solo se verifica la última positiva recordada.
    assert q-3 > 2*D/C
    S = D+C
    M = q*S-C
    P = pasos(D,C)
    anterior = posibles(D,C,posibles(D,C))
    pendientes = [(0,0,0,0,0)]
    vistos = set()
    finales = set()
    while pendientes:
        estado = pendientes.pop()
        if estado in vistos:
            continue
        vistos.add(estado)
        x, a, m, previa, xa = estado
        finales.add((m, x))
        for p, b in P:
            if p <= a:
                continue
            v = x+p-b
            k = m+(p == D)
            y = M-v-b
            if k > q or y <= 0 or (v+S-1)//S+(y+S-1)//S > q:
                continue
            ultimo, xultimo = previa, xa
            if b:
                d = v-xa+b
                if previa and d <= 2*D and (previa-C, b-C, d-C) not in anterior:
                    continue
                ultimo, xultimo = b, v
            elif v-xa >= 2*D:
                ultimo, xultimo = 0, 0
            pendientes.append((v,b,k,ultimo,xultimo))
    tot['estados laterales'] += len(vistos)
    return finales


def obstruccion(q, D, C):
    F = lados(q,D,C)
    h = max((m*(D+C)-x)//C for m,x in F)
    assert all((m*(D+C)-x) % C == 0 for m,x in F)
    assert h <= D//C+2
    assert all((q-m,q*D-x) not in F for m,x in F)
    tot['exclusiones'] += 1


def entero(q, d):
    # Normalizar C a uno. En cada nivel se reconstruye la sección desde los
    # generadores puros, en vez de usar el balance local de huecos y edades.
    S = d+1
    n = q*S
    G = set()
    H = Counter()
    for t in range(q):
        M = q*d+t
        V = set()
        for j in range(1,q):
            edad = max(0, t-q+(j % S))
            x = j*d
            y = M-x-edad
            V.add((x,y))
            if edad:
                V.add((x-d+edad,y+d))
        if t:
            V.add((M-d,d))
        assert all((x+S-1)//S+(y+S-1)//S <= q for x,y in V)
        G.update((x,y,q-t) for x,y in V if x+y == M)
        altura = 0
        frontera = set()
        for x,y,z in sorted(G,reverse=True):
            if y <= altura:
                continue
            frontera.add((x,y))
            for i,s in ((q-t-1,1),(q-t,-1)):
                H[i+altura] += s
                H[i+y] -= s
                H[i+altura+x] -= s
                H[i+y+x] += s
            altura = y
        assert frontera == V
    # Líneas de dos rayos de q puntos cada uno y q^2 rectas de dos puntos.
    W = [d]*q+[1]*q
    L = [range(q), range(q, 2*q)]+list(product(range(q), range(q,2*q)))
    N = Counter({0:1,n:-len(G)})
    assert len(G) == 1-len(W)+sum(len(l)-1 for l in L)
    for w in W:
        N[n-w] -= 1
    for l in L:
        N[n-sum(W[i] for i in l)] -= 1
        for i in l:
            N[n-W[i]] += 1
    assert H == N
    tot['series enteras'] += 1
    tot['maximales'] += len(G)
    tot['fuera de DMREX1'] += d < (q+1)//2-2


if __name__ == '__main__':
    for f,C in product(range(2,8),range(3,8)):
        for e in range(1,C):
            if gcd(e,C) == 1:
                for q in (2*f+5,2*f+10):
                    obstruccion(q, f*C+e, C)
    for q,d in product(range(2,26),range(1,11)):
        entero(q,d)
    for k in sorted(tot):
        print(k,tot[k])
