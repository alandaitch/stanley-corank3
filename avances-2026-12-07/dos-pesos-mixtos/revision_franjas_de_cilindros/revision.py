"""Control independiente de FRCIX1–2. Python 3.10 con aserciones."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb

C = Counter()


def bases(n,i=0,tope=None):
    if i==n-1:
        yield ()
    else:
        for h in range(min(n-1-i,tope if tope is not None else n)+1):
            for F in bases(n,i+1,h):
                yield (h,)+F


def metas(n):
    # R directamente por todos los cortes sucesivos de una escalera.
    for t in product((0,1),repeat=n-1):
        B = [0]+[j+1 for j,b in enumerate(t) if b]+[n]
        g = tuple(b-a for a,b in zip(B,B[1:]))
        if len(g)<2 or g!=tuple(sorted(g)):
            continue
        M = {(x,y) for b in B[1:-1] for x in range(b) for y in range(n-b)}
        H = Counter(map(sum,M))
        yield tuple(H[k] for k in range(n-1)),g


def antiguos(n):
    capa = [p for p in product(range(n-2),repeat=3) if sum(p)==n-3]
    for marcas in product((0,1),repeat=len(capa)):
        if not any(marcas):
            continue
        G = set()
        for p,m in zip(capa,marcas):
            if m:
                G.update(product(*(range(x+1) for x in p)))
        yield G


def insertar(q,i,l):
    return q[:i]+(l,)+q[i:]


def directo(n,Gs,metasR):
    # Bases independientes en cada eje. C se representa por un cubo y tres colas.
    V = tuple(product(range(n-1),repeat=3))
    D = [sum(1<<r for r,v in enumerate(V) if sum(v)==k) for k in range(3*n-5)]
    def bits(G):
        return sum(1<<r for r,v in enumerate(V) if v in G)
    def opciones(i):
        for B in bases(n):
            Q = [(x,y) for x,h in enumerate(B) for y in range(h)]
            U = {insertar(q,i,l) for q in Q for l in range(n-1)}
            Qs = [(i,q) for q in Q]
            yield bits(U),Qs
    def incremento(G,L,f):
        A = G.copy()
        for i,q in L:
            k = 0
            while insertar(q,i,k) in G:
                k += 1
            A.update(insertar(q,i,l) for l in range(k,k+f))
        return A
    def grado(A,d):
        return all(sum(p)==d or any(insertar(p[:i]+p[i+1:],i,p[i]+1) in A
                                    for i in range(3)) for p in A)
    Gbits = [bits(G) for G in Gs]
    vale = set()
    for (a,X),(b,Y),(c,Z) in product(*(opciones(i) for i in range(3))):
        C['ternas directas'] += 1
        M = a&b | b&c | c&a
        if M & ~((1<<len(V))-1):
            raise AssertionError
        if M & ~sum(D[:n-2]):
            continue
        T = a|b|c
        O = [r for r,K in enumerate(Gbits) if not K&~T and not M&~K]
        if not O:
            continue
        L = X+Y+Z
        # Coeficientes de (1-t)H_C, incluidas las colas fuera del cubo.
        h = [(T&d).bit_count() for d in D]+[0]
        R = [b-a for a,b in zip([0]+h,h)]
        for i,q in L:
            R[n-1+sum(q)] += 1
        if any(R[n-1:]) or tuple(R[:n-1]) not in metasR:
            continue
        g = metasR[tuple(R[:n-1])]
        for r in O:
            C['cruces y series'] += 1
            G = Gs[r]
            puro = []
            for f in (1,3):
                A = incremento(G,L,f)
                H = Counter(sum(p)+f for p in G)
                for k,u in enumerate(R):
                    for d in range(f):
                        H[k+d] += u
                assert H==Counter(map(sum,A))
                puro.append(grado(A,n-3+f))
            assert puro[0]==puro[1]
            if puro[0]:
                vale.add((r,g))
    return vale


def estados(n,G,g):
    b = tuple(sum(h>=n-l for h in g) for l in range(n))
    a = n-max(g)
    H = Counter()
    for p in G:
        for i in range(3):
            H[i,p[:i]+p[i+1:]] += 1
    def ok(i,r,s,I,J):
        h = H[i,(r,s)]
        return (h==0 and r+s==n-2 or h+r+s==n-2 or I or J)
    def lateral(i,r,d,e):
        if not r:
            return True
        for s in range(d):
            h = H[i,(r-1,s)]
            if not ok(i,r-1,s,s<e and H[i,(r,s)]==h,s+1<d and H[i,(r-1,s+1)]==h):
                return False
        return True
    registros = Counter()
    @lru_cache(None)
    def rec(xy,pq,hi,lo,used):
        k = sum(xy)
        if used[:k]!=b[:k]:
            return False
        assert sum(used[k:])==k-sum(b[:k])<=a
        registros[k,used] = 1
        C['estados'] += 1
        if k==n:
            return (lo==xy and not H[2,xy] and
                    all(lateral(i,xy[1-i],pq[i],0) for i in (0,1)))
        for i in (0,1):
            j = 1-i
            x,y = xy[i],xy[j]
            def orden(s,t):
                return (s,t) if not i else (t,s)
            def z(u,v):
                return H[2,orden(u,v)] if u>=0 else n
            for m in range(k,n):
                if used[m]>=b[m]:
                    continue
                V = list(used)
                V[m] += 1
                for h in range(min(min(pq),m-k)+1):
                    fin = x+m-k-h
                    if not lo[i]<=fin<=hi[i]:
                        continue
                    if lo[j]>y and fin==x or fin>x and y>=hi[j]:
                        continue
                    if not z(fin,y)<=h<=z(fin-1,y) or not lateral(i,y,pq[i],h):
                        continue
                    req = x
                    for u in range(x,fin):
                        v = z(u,y)
                        if v+u+y==n-2 or u+1<fin and z(u+1,y)==v:
                            continue
                        if z(u,y+1)!=v:
                            break
                        req = u+1
                    else:
                        H1 = max(hi[j],y+1)
                        L1 = max(lo[j],y+1)
                        if (not (fin>x and H1>y+1)) and (req>x or L1>y+1):
                            continue
                        if rec(orden(x,y+1),orden(h,pq[j]),orden(fin,H1),
                               orden(req,L1),tuple(V)):
                            return True
        return False
    r = rec((0,0),(n,n),(n,n),(0,0),(0,)*n)
    for k in range(n+1):
        assert sum(1 for j,U in registros if j==k)<=comb(n,a)
    return r


if __name__=='__main__':
    for n in range(3,6):
        G = list(antiguos(n))
        R = dict(metas(n))
        A = directo(n,G,R)
        B = {(r,g) for r,H in enumerate(G) for g in R.values() if estados(n,H,g)}
        assert A==B,(n,A-B,B-A)
        print('Masa',n,'instancias',len(G)*len(R),'sí',len(A))
    for k in sorted(C):
        print(k,C[k])
