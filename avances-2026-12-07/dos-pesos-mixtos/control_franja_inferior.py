"""Comprobación por conjuntos de divisores, sin recurrir a las pruebas locales."""
from collections import Counter
from functools import cache
from itertools import combinations, product


@cache
def capa(d):
    return frozenset((x,y,d-x-y) for x in range(d+1) for y in range(d-x+1))


@cache
def caja(p):
    return frozenset(product(*(range(i+1) for i in p)))


def divisores(T):
    return frozenset().union(*(caja(p) for p in T))


def sucesor(p,i):
    return tuple(x+int(j==i) for j,x in enumerate(p))


def serie(G):
    return Counter(map(sum,G))


def paso(G,D,alpha,segundo):
    a,b,c = alpha
    r = D - sum(alpha)
    if segundo:
        assert min(a,b) > 0
        pasos = [0]*(a-1) + [1]*b + [0]
    else:
        pasos = [0]*a
    pasos += [1]*D
    P = [(0,0)]
    for i in pasos[:D]:
        P.append(sucesor(P[-1],i))
    A = set()
    for l in range(D):
        alto = c if a+b <= l < a+b+r else D-l-1
        A.update(P[l]+(z,) for z in range(alto))
    assert serie(A) == Counter({j:min(j+1,D-r) for j in range(D-1)})
    signo = {p:int(p[0] < P[p[0]+p[1]+1][0]) for p in G}
    J = A | {sucesor(p,i) for p,i in signo.items()}
    assert serie(J) == Counter({j+1:n for j,n in serie(G).items()}) + serie(A)
    U = J & capa(D-2)
    if divisores(U) != J:
        return False
    T = G & capa(D-3)
    nuevos = U - {sucesor(t,signo[t]) for t in T}
    for t in T:
        i = signo[t]
        for u in T:
            if all(u[k] <= t[k] for k in range(3) if k != i):
                assert signo[u] == i
        for v in nuevos:
            assert v[i] <= t[i] or any(v[k]>t[k] for k in range(3) if k != i)
    return True


def prueba(G,D,alpha):
    if paso(G,D,alpha,False):
        return 1
    assert paso(G,D,alpha,True)
    return 2


def control(D):
    M = sorted(capa(D-3))
    cuenta = Counter()
    for n in range(1,len(M)+1):
        for T in combinations(M,n):
            G = divisores(T)
            faltan = capa(D-4) - G
            if not faltan:
                continue
            a = min(p[0] for p in faltan)
            for r in range(4,D):
                for alpha in capa(D-r)-G:
                    if alpha[0] == a:
                        cuenta[r,prueba(G,D,alpha)] += 1
    for r in range(4,D):
        print(D, r, cuenta[r,1], cuenta[r,2])


def ejemplo():
    alpha = (1,1,1)
    huecos = {sucesor(alpha,i) for i in range(3)} | {(0,1,3),(0,0,4)}
    G = divisores(capa(4)-huecos)
    assert serie(G) == Counter([j for j,n in enumerate([1,3,6,9,10]) for _ in range(n)])
    assert capa(3)-G == {alpha}
    assert prueba(G,7,alpha) == 2
    print("Ejemplo de siete puntos. Funciona el segundo, falla el primero.")


if __name__ == "__main__":
    print("D r primero segundo")
    for D in (5,6,7):
        control(D)
    ejemplo()
