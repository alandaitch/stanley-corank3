"""Comprobación por inclusión y exclusión con magnitudes duplicadas."""
from collections import Counter
from itertools import combinations
from math import factorial


def pesos(C):
    escala = C**12
    x, p, u, v, *A = [2*(a*escala + (C**i if C > 1 else 0))
                       for i, a in enumerate([9, 11, 9, 9, 12, 13, 7, 5, 21, 21, 19, 1])]
    return p, x, u, v, A


def construir(p, x, u, v, A):
    B = sum(A)
    I, J = (x-p+u+v)//2, (x+p-u-v)//2
    H = p+x
    assert I+J == x and p+I == J+u+v
    b = (p, I, J, u, v)
    N = B + sum(b)
    assert min(b) > 0
    a, c, d, e, f, g, h, k = A
    filas = [
        (A, {}),
        ([p,a,c,d,e,p,f,g,h,k+p], {2:p, 7:p}),
        ([J+u,v,a+I,c+I,d+I,e+I,u,J+v,f+I,g+I,h+I,k+p+I],
         {2:I, 3:p+I, 4:I, 5:I, 6:I, 8:I, 9:p+I, 10:I, 11:I}),
        ([2*J+u,e,a,c,d,2*J+v,f,g,h,k+H], {1:J, 5:J, 7:H}),
        ([2*J+2*u,c,e,d,u,a,h,g,f,k+H+u], {1:J+u, 6:J+u, 9:u}),
    ]
    sitios = []
    prev = []
    for r, (gaps, edad) in enumerate(filas):
        M = B + sum(b[:r])
        X = 0
        sig = []
        for l, gap in enumerate(gaps, 1):
            Y = M - X - gap
            X = M - Y - edad.get(l, 0)
            assert gap > max(edad.get(l-1,0), edad.get(l,0))
            if l == len(gaps):
                assert Y == 0
                break
            sig.append((X, Y))
            if l in edad:
                assert (X,Y) in prev
            else:
                sitios.append((X,Y,N-M))
        assert all(any(t>=w and z>=y for t,z in sig) for w,y in prev)
        print('Fila', r+1, 'dominación', [next(i for i,(t,z) in enumerate(sig,1)
              if t>=w and z>=y) for w,y in prev])
        prev = sig
    assert len(sitios) == len(set(sitios)) == 28
    assert all(min(q) > 0 and sum(q) == N for q in sitios)
    return sitios


def numerador(sitios):
    tabla = Counter()
    for q in sitios:
        nuevo = Counter({q: 1})
        for p, c in tabla.items():
            inter = tuple(map(min, p, q))
            nuevo[inter] -= c
        tabla.update(nuevo)
    salida = Counter()
    for p, c in tabla.items():
        for t in range(4):
            for s in combinations(p,t):
                salida[sum(s)] += c * (-1)**t
    return {k:c for k,c in salida.items() if c}


def objetivo(p,x,u,v,A):
    pesos = A+[p,x,u,v]
    L = [set(range(8)),set(range(7,12))]
    for i,j in combinations(range(12),2):
        if all({i,j} - r for r in L):
            L.append({i,j})
    N = sum(pesos)
    resultado = Counter({0:1, N:-28})
    for r in L:
        resultado[N-sum(pesos[i] for i in r)] -= 1
    for i, a in enumerate(pesos):
        resultado[N-a] += sum(i in r for r in L) - 1
    return {k:c for k,c in resultado.items() if c}


if __name__ == '__main__':
    for C in (1, 10**30):
        w = pesos(C)
        S = construir(*w)
        H = numerador(S)
        assert H == objetivo(*w)
        impares = [sum(p[i]%2 for p in S) for i in range(3)]
        print('Base',C,'términos del numerador',len(H),'coordenadas impares por eje',impares)
        if C > 1:
            assert C > 2*factorial(12)*29**12 and C % 2 == 0
            assert min(impares)>0
    from itertools import product

    def opciones(q):
        for fila in product(*[(-1,1) if k%2 else (0,) for k in q]):
            if sum(fila) == 0:
                yield tuple(k+v for k,v in zip(q,fila))

    def mover(q, signo):
        a,b,c = q
        return a+signo*(a%2),b-signo*(b%2),c+signo*((b%2)-(a%2))

    buenos = set()
    for total,T in enumerate(product(*map(opciones,S)),1):
        if numerador(T) == H:
            buenos.add(T)
    assert total == 512
    assert buenos == {tuple(mover(q,s) for q in S) for s in (-1,1)}
    assert all(len({p[2] for p in T}) == 6 for T in buenos)
    print('Redondeos', total, 'correctos',len(buenos),'alturas',6)
