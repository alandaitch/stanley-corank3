"""Seis libres, cruce y casos uniformes. Python 3.12 con aserciones activas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, prod

COLORES = range(3)


def cajas(F,a,w):
    for T,Q in F:
        yield tuple(T.count(i)*a+sum(b for b,j in zip(w,Q) if j==i) for i in COLORES)


@lru_cache(None)
def compatible(P,Q):
    for t in permutations(Q[0]):
        for r in permutations(COLORES):
            if all(r[i]<=r[j] for i,j in zip(P[0]+P[1],t+Q[1])):
                return True
    return False


def perfiles(n,m):
    return [(T,Q) for T in combinations_with_replacement(COLORES,n)
            for Q in product(COLORES,repeat=m) if len(set(T+Q))==3]


def cliques(L,k,p=()):
    if k==0:
        yield p
    for h in range(len(L)-k+1 if k else 0):
        u = L[h]
        yield from cliques([v for v in L[h+1:] if compatible(u,v)],k-1,p+(u,))


def esperado(w,L):
    n = sum(w)
    K = Counter({0:1})
    usos = Counter()
    R = L+[set(t) for t in combinations(range(len(w)),2) if not any(set(t)<=X for X in L)]
    for X in R:
        K[n-sum(w[i] for i in X)] -= 1
        usos.update(X)
    for i,f in usos.items():
        K[n-w[i]] += f-1
    K[n] = -sum(K.values())
    return K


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


def cruce(F,a,w):
    for j in range(len(w)):
        v = list(w)
        v[j] = 0
        A = list(cajas(F,a,v))
        for i,k in combinations(range(len(F)),2):
            x,y = F[i][1][j],F[k][1][j]
            if x==y:
                continue
            R = tuple(A[k][c] if c==x else A[i][c] if c==y
                      else min(A[i][c],A[k][c]) for c in COLORES)
            assert min(R)>0
            Z = {Q[j] for h,(T,Q) in enumerate(F) if all(a<=b for a,b in zip(R,A[h]))}
            if not {x,y}<=Z:
                return False
    return True


def clausuras(F,n,m,L):
    # Recorte en [0,n]^3 y prolongación geométrica de las colas del ortante.
    for B in product((0,1),repeat=m):
        S = {n+i for i,b in enumerate(B) if b}
        W = list(cajas(F,1,[b*(n+1) for b in B]))
        K = Counter()
        for u in product(range(n+1),repeat=3):
            if any(all(x<y for x,y in zip(u,w)) for w in W):
                v = 3-u.count(n)
                for j in range(v+1):
                    K[sum(u)+j] += (-1)**j*comb(v,j)
        for j in range(n+1):
            for A in combinations(range(n),j):
                D = S|set(A)
                if len(D)<3 or any(D<=l for l in L):
                    continue
                for k in range(j+1):
                    K[n-j+k] -= (-1)**k*comb(j,k)
        if any(K.values()):
            return False
    return True


def uniformes(n,m):
    d = Counter()
    for F in cliques(perfiles(n,m),comb(n+m-1,2)):
        d["familias"] += 1
        for a in [1,4]:
            for w in product(*([(1,2),(1,7),(1,29),(1,71)][:m])):
                assert cruce(F,a,w)
                assert por_barrido(list(cajas(F,a,w)))==esperado([a]*n+list(w),[])
                d["series"] += 1
    print("Uniforme",n,m,sorted(d.items()))


def no_uniformes():
    n,m = 2,2
    d = Counter()
    for l in combinations(range(n+m),3):
        L = [set(l)]
        for F in combinations(perfiles(n,m),2):
            d["familias"] += 1
            criterio = (compatible(*F) and cruce(F,1,[n+1]*m) and clausuras(F,n,m,L))
            series = all(por_barrido(list(cajas(F,a,[b,c])))==esperado([a,a,b,c],L)
                         for a,b,c in product((1,2,4),(1,3,9),(2,3,17)))
            assert criterio==series
            d["aceptadas"] += int(criterio)
    print("Terna en cuatro puntos",sorted(d.items()))


def rotaciones():
    for a,b in combinations(range(1,13),2):
        v = (b,a,a+b)
        C = set()
        for h in range(3):
            C.update(product(*map(range,v[h:]+v[:h])))
        assert len(C)-2*a*b*(a+b)==a*(b-a)**2
    print("Dos clases de dos",66)


def cinco():
    # Se numera desde cero. Se asignan identidades probando todas las permutaciones.
    F = [((2,3,4,4),(0,1)),((0,1,3,4),(0,2)),((0,1,2,4),(3,1)),
         ((0,1,2,4),(3,2)),((0,1,3,4),(3,2))]
    ordenes = ['45231','35142','51423','52314','14325','12435']+['12345']*4
    for ((t,q),(s,p)),o in zip(combinations(F,2),ordenes):
        pos = [o.index(str(i)) for i in range(1,6)]
        assert any(all(pos[x]<=pos[y] for x,y in zip(t+q,r+p)) for r in permutations(s))
    C = set()
    for t,q in F:
        v = [2*t.count(i)+q.count(i) for i in range(5)]
        C.update(product(*map(range,v)))
    esperado5 = sum(prod(B) for B in combinations([2]*4+[1]*2,5))
    assert len(C)==66 and esperado5==64
    print("Rango cinco",len(C),esperado5)


if __name__=="__main__":
    no_uniformes()
    for n,m in [(3,2),(2,3),(1,4)]:
        uniformes(n,m)
    rotaciones()
    cinco()
