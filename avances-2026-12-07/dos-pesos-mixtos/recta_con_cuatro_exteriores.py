"""Cortes y cambios de marcas. Python 3.12, con aserciones activas."""
from collections import Counter
from itertools import combinations, product
from random import Random


def creciente(tabla):
    return all(k<l for (i,j),k in tabla.items() for (p,q),l in tabla.items()
               if (i,j)!=(p,q) and i<=p and j<=q)


def perfiles(n,m,tabla):
    """Se numeran desde uno las marcas en T y los exteriores en Q."""
    t = {}
    for i,j in combinations(range(1,m+1),2):
        if (i,j) in tabla:
            t[i,j] = 2*tabla[i,j]
        else:
            t[i,j] = 1+2*max([0]+[k for (p,q),k in tabla.items() if p<=i and q<=j])
    F = []
    for i,j in combinations(range(m+1),2):
        bajo = t.get((i,j),0)//2
        alto = (t.get((i+1,j+1),2*n+2)+1)//2
        for k in range(bajo,alto):
            if (i==k==0) or (j==m and k==n):
                continue
            F.append((i,j,k))
    assert len(set(F))==len(F)==m*(n-1)+m*(m-1)//2-len(tabla)
    return F


def comprobar(n,m,tabla,F):
    P = [(0,)*k+(2,)*(n-k)+(0,)*i+(1,)*(j-i)+(2,)*(m-j) for i,j,k in F]
    for p in P:
        assert set(p)=={0,1,2}
        assert len(set(p[:n]))<3
        assert all(len({p[n+i-1],p[n+j-1],p[k-1]})<3 for (i,j),k in tabla.items())
    for p,q in combinations(P,2):
        A = {(i,j) for i,j in zip(p,q) if i!=j}
        while A:
            fuentes = {i for i,j in A}-{j for i,j in A}
            assert fuentes
            A = {(i,j) for i,j in A if i not in fuentes}


def cajas(T,Q,F):
    P = [(sum(T[:k])+sum(Q[:i]),sum(Q[i:j]),sum(T[k:])+sum(Q[j:])) for i,j,k in F]
    assert all(min(s)>0 and sum(s)==sum(T)+sum(Q) for s in P)
    assert len(P)==len(set(P))
    return P


def por_barrido(P):
    K = Counter()
    t = 0
    for z in sorted({c for _,_,c in P}):
        h = 0
        for x,y in sorted(((a,b) for a,b,c in P if c>=z),reverse=True):
            if y>h:
                for b,signo in ((t,1),(z,-1)):
                    K[b+h] += signo
                    K[b+h+x] -= signo
                    K[b+y] -= signo
                    K[b+y+x] += signo
                h = y
        t = z
    return K


def esperado(T,Q,tabla):
    """Numerador por la masa de cada punto y de cada recta."""
    n = len(T)
    w = T+Q
    W = sum(w)
    R = [set(range(n))]+[{n+i-1,n+j-1,k-1} for (i,j),k in tabla.items()]
    U = set()
    for L in R:
        for pareja in combinations(sorted(L),2):
            assert pareja not in U
            U.add(pareja)
    R.extend(set(b) for b in combinations(range(len(w)),2) if b not in U)
    K = Counter({0:1})
    for L in R:
        K[W-sum(w[i] for i in L)] -= 1
        for i in L:
            K[W-w[i]] += 1
    for u in w:
        K[W-u] -= 1
    K[W] = -sum(K.values())
    return K


def parciales():
    d = Counter()
    rng = Random(2027)
    for n in (3,4,5):
        for m in range(1,5):
            posiciones = list(combinations(range(1,m+1),2))
            for valores in product(range(n+1),repeat=len(posiciones)):
                tabla = {p:v for p,v in zip(posiciones,valores) if v}
                if not creciente(tabla):
                    continue
                F = perfiles(n,m,tabla)
                comprobar(n,m,tabla,F)
                T = rng.sample(range(1,30),n)
                Q = rng.sample(range(1,30),m)
                assert esperado(T,Q,tabla)==por_barrido(cajas(T,Q,F))
                d["tablas"] += 1
                d["perfiles"] += len(F)
                d["parejas"] += len(F)*(len(F)-1)//2
    print("Marcas parciales",sorted(d.items()))


def identidad():
    """Los exponentes registran los coeficientes de a,b,d,K, en ese orden."""
    puntos = [(1,0,0,0),(0,1,0,0),(1,1,0,0),(0,0,1,0)]
    marcas = [(1,1,1,1),(2,0,1,1),(0,0,0,1),(1,1,0,1),(1,0,1,1)]
    def polinomio(h):
        K = Counter()
        for (a,b),k in zip(combinations(puntos,2),h):
            for u,v,w in product((0,1),repeat=3):
                exponente = tuple(u*x+v*y+w*z for x,y,z in zip(a,b,marcas[k-1]))
                K[exponente] += (-1)**(3-u-v-w)
        return K
    A = polinomio((1,2,3,3,4,5))
    B = polinomio((3,2,5,5,2,3))
    assert A==B
    print("Identidad simbólica, términos no nulos",sum(bool(x) for x in A.values()))


def familias():
    for s in range(1,7):
        n,m = 12*s-7,4*s
        u = {i:i+2*((i-1)//4) for i in range(1,m+1)}
        inicial = {(i,j):u[i]+u[j]-2 for i,j in combinations(u,2)}
        assert creciente(inicial)
        final = inicial.copy()
        T,Q = [None]*n,[]
        tope = 0
        for g in range(s):
            a,b = tope+1,tope+3
            d = a+b+5
            K = d+4
            Q.extend([a,b,a+b,d])
            T[12*g:12*g+5] = [K+a+b+d,K+2*a+d,K,K+a+b,K+a+d]
            tope = T[12*g]
            for (i,j),h in zip(combinations(range(1,5),2),(3,2,5,5,2,3)):
                final[4*g+i,4*g+j] = 12*g+h
        for i in range(n):
            if T[i] is None:
                tope += 1
                T[i] = tope
        assert len(set(T+Q))==n+m
        F = perfiles(n,m,inicial)
        C = cajas(T,Q,F)
        assert por_barrido(C)==esperado(T,Q,inicial)==esperado(T,Q,final)
        print("Grupos",s,"puntos",m+n,"ternas",len(final),"sitios",len(F))


if __name__=="__main__":
    parciales()
    identidad()
    familias()
