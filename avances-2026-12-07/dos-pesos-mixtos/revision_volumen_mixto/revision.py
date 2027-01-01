"""Comparación directa de cruces y volúmenes. Python 3.12 con aserciones."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import factorial


def perfiles(r,n,m):
    for T in combinations_with_replacement(range(r),n):
        for Q in product(range(r),repeat=m):
            if len(set(T+Q))==r:
                yield tuple(T.count(i) for i in range(r)),Q


def extremos(P,a,w):
    T,Q = P
    return tuple(t*a+sum(b for b,c in zip(w,Q) if i==c) for i,t in enumerate(T))


def producto(P):
    T,Q = P
    listas = [list(range(-t,0))+[p for p,c in enumerate(Q) if i==c] for i,t in enumerate(T)]
    return set(product(*listas))


def caja(P,a,w):
    return set(product(*map(range,extremos(P,a,w))))


def ensayo_A(F,n,m):
    # Cota finita de CPCOX1, incluyendo todos los pesos y todos los ejes que cambian.
    t = factorial(m)
    for p in range(m):
        pares = [(j,k,U[1][p],V[1][p]) for j,U in enumerate(F)
                 for k,V in enumerate(F) if j<k and U[1][p]!=V[1][p]]
        if not pares:
            continue
        for a in range(1,t+1):
            for s in product(range(1,t*(n+1)+1),repeat=m-1):
                w = s[:p]+(0,)+s[p:]
                L = [extremos(P,a,w) for P in F]
                for j,k,x,y in pares:
                    cruce = tuple(b if i==x else c if i==y else min(b,c)
                                  for i,(c,b) in enumerate(zip(L[j],L[k])))
                    if 0 in cruce:
                        continue
                    for h in (x,y):
                        if not any(Q[p]==h and all(u<=v for u,v in zip(cruce,d))
                                   for (_,Q),d in zip(F,L)):
                            return False
    return True


def verificar(F,n,m,d):
    X = set.union(*(producto(P) for P in F))
    Y = set.union(*(caja(P,1,(1,)*m) for P in F))
    assert len(X)>=len(Y)
    assert (len(X)==len(Y))==ensayo_A(F,n,m)
    d["familias"] += 1
    if len(X)!=len(Y):
        return
    d["aceptadas"] += 1
    # Calculamos los coeficientes por diferencias finitas en el cubo booleano.
    A = Counter(frozenset(i for i in x if i>=0) for x in X)
    B = Counter()
    for w in product((0,1),repeat=m):
        U = frozenset(j for j,t in enumerate(w) if t)
        b = len(set.union(*(caja(P,1,w) for P in F)))
        resto = set(range(m))-U
        for k in range(len(resto)+1):
            for S in combinations(resto,k):
                B[U|frozenset(S)] += (-1)**k*b
    assert A==B
    d["coeficientes"] += 1<<m


def tablas(r,n,m,maximo):
    d = Counter()
    P = list(perfiles(r,n,m))
    for k in range(1,maximo+1):
        for F in combinations(P,k):
            verificar(F,n,m,d)
    print("r,n,m,máximo",r,n,m,maximo,sorted(d.items()))


def cerrados():
    # Fano, todas las particiones de sus puntos en dos partes no vacías.
    E = set(range(1,8))
    L = {frozenset((i,j,i^j)) for i,j in combinations(E,2)}
    flats = [set()]+[{i} for i in E]+list(L)+[E]
    d = 0
    for n in range(1,7):
        for t in combinations(E,n):
            T = set(t)
            Q = E-T
            for k in range(len(Q)+1):
                for s in combinations(Q,k):
                    S = set(s)
                    H = []
                    for F in flats:
                        p = Counter({len(T-F):1}) if S<=F else Counter()
                        for A,q in H:
                            if A<F:
                                p.subtract(q)
                        H.append((F,p))
                    directo = Counter()
                    for U in product((0,1),repeat=n):
                        D = {x for b,x in zip(U,t) if b}
                        if not any(D|S<=l for l in L):
                            for B in product((0,1),repeat=len(D)):
                                directo[n-len(D)+sum(B)] += (-1)**sum(B)
                    assert directo==H[-1][1]
                    d += 1
    print("Clausuras de Fano",d)


if __name__=="__main__":
    tablas(2,2,2,3)
    tablas(3,2,2,3)
    tablas(4,3,2,2)
    cerrados()
