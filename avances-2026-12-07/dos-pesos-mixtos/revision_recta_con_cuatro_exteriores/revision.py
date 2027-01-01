"""Control independiente R4EX1–2. Python 3.10 y aserciones activas."""
from collections import Counter
from itertools import combinations, permutations, product, accumulate
from random import Random

R = Random(351076)
C = Counter()


def inicial(n,m,K):
    assert all(K[i,j]<=K[i,h]<=K[j,h] for i,j,h in combinations(range(m),3))
    bases = {}
    for U in combinations(range(n+m),3):
        A = [i for i in U if i<n]
        B = [i for i in U if i>=n]
        if len(B)==0:
            continue
        if len(B)==1:
            O = (A[0],B[0],A[1])
        elif len(B)==2:
            t = K[B[0]-n,B[1]-n]
            if A[0]==t:
                continue
            O = U if A[0]<t else (B[0],B[1],A[0])
        else:
            O = U
        bases[U] = O
    for U in combinations(range(n+m),4):
        V = [bases[S] for S in combinations(U,3) if S in bases]
        if not V:
            continue
        pila = [V.pop()]
        while pila:
            a = pila.pop()
            for b in V.copy():
                if sum(i==j for i,j in zip(a,b))==2:
                    V.remove(b)
                    pila.append(b)
        assert not V
        C['grafos locales'] += 1
    return bases


def cortes(n,m,K,bases):
    # Para cada longitud, intercalar los cortes de T con las marcas activas.
    F = []
    for largo in range(1,m+1):
        for h in range(n+1):
            # K usa índices desde cero para las marcas.
            izq = sum(K[a,a+largo]<h-0.5 for a in range(m-largo))
            der = sum(K[a,a+largo]<=h-0.5 for a in range(m-largo))
            for i in range(izq,der+1):
                j = i+largo
                P = (0,)*h+(2,)*(n-h)+(0,)*i+(1,)*largo+(2,)*(m-j)
                if min(P)==0 and max(P)==2:
                    F.append(P)
    e = sum(v%1!=0 for v in K.values())
    assert len(F)==len(set(F))==m*(n-1)+e
    vistas = set()
    for P in F:
        B = [{j for j,v in enumerate(P) if v==a} for a in range(3)]
        for A in product(*B):
            U = tuple(sorted(A))
            assert bases[U]==A
            vistas.add(U)
    assert vistas==set(bases)
    for P,Q in combinations(F,2):
        E = set(zip(P,Q))
        assert any(all(d[i]<=d[j] for i,j in E) for d in permutations(range(3)))
    C['tipos'] += 1
    C['coloraciones'] += len(F)
    return F


def objetivo(W,n,m,K):
    L = [set(range(n))]
    L += [{n+i,n+j,k} for (i,j),k in K.items()]
    assert all(len(U&V)<=1 for U,V in combinations(L,2))
    faltan = set(combinations(range(len(W)),2))
    for H in L:
        faltan -= set(combinations(sorted(H),2))
    L.extend(map(set,faltan))
    N = sum(W)
    H = Counter({0:1})
    grados = Counter()
    for A in L:
        H[N-sum(W[i] for i in A)] -= 1
        grados.update(A)
    for i,d in grados.items():
        H[N-W[i]] += d-1
    H[N] -= sum(H.values())
    return H


def union(W,F):
    P = [tuple(sum(w for w,k in zip(W,f) if k==v) for v in range(3)) for f in F]
    assert len(set(P))==len(P) and all(sum(U)==sum(W) and min(U)>0 for U in P)
    H = Counter()
    u = 0
    for x in sorted({a for a,b,c in P}):
        v = 0
        for y,z in sorted({(b,c) for a,b,c in P if a>=x},reverse=True):
            if z<=v:
                continue
            for b,d,f in product((0,1),repeat=3):
                e = (x if b else u)+d*y+(z if f else v)
                H[e] += (-1)**(b+d+f)
            v = z
        u = x
    return H


def todos(n,m):
    E = list(combinations(range(m),2))
    for t in product(range(n),repeat=len(E)):
        K = dict(zip(E,t))
        if not all(K[i,j]<K[i,h]<K[j,h] for i,j,h in combinations(range(m),3)):
            continue
        F = cortes(n,m,K,inicial(n,m,K))
        W = R.sample(range(1,1000),n+m)
        assert union(W,F)==objetivo(W,n,m,K)
        C['tablas pequeñas'] += 1


def parciales(n,m):
    E = list(combinations(range(m),2))
    for t in product(range(-1,n),repeat=len(E)):
        K = {p:i for i,p in zip(t,E) if i>=0}
        def lt(p,q):
            return p[0]<=q[0] and p[1]<=q[1] and p!=q
        if len(K)==len(E) or any(lt(p,q) and K[p]>=K[q] for p in K for q in K):
            continue
        T = {q:K.get(q,max([K[p] for p in K if lt(p,q)]+[-1])+0.5) for q in E}
        F = cortes(n,m,T,inicial(n,m,T))
        W = R.sample(range(1,1000),n+m)
        assert union(W,F)==objetivo(W,n,m,K)
        C['tablas parciales'] += 1


def formal():
    # Índices 0..4 para marcas, 5..8 para exteriores.
    V = [(1,1,1,1),(2,0,1,1),(0,0,0,1),(1,1,0,1),(1,0,1,1),
         (1,0,0,0),(0,1,0,0),(1,1,0,0),(0,0,1,0)]
    H = Counter()
    for signos,K in [(1,(0,1,2,2,3,4)),(-1,(2,1,4,4,1,2))]:
        for (i,j),k in zip(combinations(range(5,9),2),K):
            for b in product((0,1),repeat=3):
                H[tuple(sum(u*v for u,v in zip(b,R)) for R in zip(V[i],V[j],V[k]))] += signos*(-1)**(3-sum(b))
                C['sumandos formales'] += 1
    assert all(not z for z in H.values())


def familia(s):
    n,m = 12*s-7,4*s
    U = [6*g+i for g in range(s) for i in range(1,5)]
    K = {(i,j):U[i]+U[j]-3 for i,j in combinations(range(m),2)}
    T = K.copy()
    for g in range(s):
        Q = range(4*g,4*g+4)
        for e,r in zip(combinations(Q,2),(2,1,4,4,1,2)):
            T[e] = 12*g+r
        A = {T[e] for e in combinations(Q,2)}
        assert len(A)==3
        L = [A]+[{i+n,j+n,T[i,j]} for i,j in combinations(Q,2)]
        assert len(set.union(*L))==7
        assert len({p for H in L for p in combinations(sorted(H),2)})==21
        C['planos interiores'] += 1
    assert len(T)==8*s*s-2*s and n+m==16*s-7
    F = cortes(n,m,K,inicial(n,m,K))
    for caso in range(5):
        W = [None]*(n+m)
        for g in range(s):
            if caso==0:
                a=b=M=1
            elif caso==1:
                a,b,M = 2+100*g,5+200*g,1
            elif caso==2:
                a,b,M = [R.randint(1,40) for _ in range(3)]
            else:
                a,b,M = 1000**g,3*1000**g,20*1000**g
            d = (7+caso)*1000**g if caso>=3 else R.randint(1,50)
            W[12*g:12*g+5] = [M+a+b+d,M+2*a+d,M,M+a+b,M+a+d]
            W[n+4*g:n+4*g+4] = [a,b,a+b,d]
        for i in range(n):
            if W[i] is None:
                W[i] = 1000**s+101*caso+i
        if caso>=3:
            assert len(set(W))==n+m
        assert union(W,F)==objetivo(W,n,m,K)==objetivo(W,n,m,T)
        C['series con cambios'] += 1


if __name__=='__main__':
    formal()
    for n in (3,4,5):
        for m in (1,2,3,4):
            todos(n,m)
    parciales(3,4)
    parciales(5,3)
    for s in (1,2,3):
        familia(s)
    for k in sorted(C):
        print(k,C[k])
