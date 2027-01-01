"""Verificación GMIX a partir de las cajas tridimensionales. Python 3.10 o posterior."""
from collections import Counter
from itertools import combinations, accumulate, product
from random import Random

R = Random(110440)
tot = Counter()


def verificar(W,c,V):
    q = len(W[0])
    w = sum(W,[])+([c] if c else [])
    N = sum(w)
    # Una recta de pares transversales para dos rayos en todo orden.
    # Para más rayos usamos el cuerpo primo o el de cuatro elementos.
    L = [list(range(i*q,(i+1)*q))+([len(w)-1] if c else []) for i in range(len(W))]
    for m,u in product(range(q),repeat=2):
        l = []
        for i in range(len(W)):
            if i == q:
                y = m
            elif q == 4:
                v = (m if i % 2 else 0) ^ (2*m if i >= 2 else 0)
                y = u ^ (v ^ 7 if v >= 4 else v)
            else:
                y = (u+i*m) % q
            l.append(q*i+y)
        L.append(l)
    assert Counter(e for l in L for e in combinations(l,2)) == Counter(combinations(range(len(w)),2))
    k = 1-len(w)+sum(len(l)-1 for l in L)
    assert len(V) == k and all(min(v)>0 and sum(v)==N for v in V)
    meta = Counter({0:1,N:-k})
    for x in w:
        meta[N-x] -= 1
    for l in L:
        meta[N-sum(w[i] for i in l)] -= 1
        for i in l:
            meta[N-w[i]] += 1
    G = Counter()
    anterior = 0
    for z in sorted({h for x,y,h in V}):
        y0 = 0
        for x,y in sorted(((x,y) for x,y,h in V if h>=z),reverse=True):
            if y <= y0:
                continue
            for t,a in ((anterior,1),(z,-1)):
                G[t+y0] += a
                G[t+y] -= a
                G[t+y0+x] -= a
                G[t+y+x] += a
            y0 = y
        anterior = z
    assert meta == G
    tot['maximales'] += k
    tot['series'] += 1


def filas(q,D,C,V):
    G = {(x,y,z+q*C) for x,y,z in V}
    for t in range(q):
        M = q*D+t*C
        B = set()
        for d in (0,1):
            r = (q+d)//2
            for i in range(1,r+1):
                h = max(0,t+i-q)
                x = i*D
                y = M-x-h*C
                B.add((y,x) if d else (x,y))
                if h:
                    z = (x-D+h*C,y+D)
                    B.add(z[::-1] if d else z)
        G.update((x,y,(q-t)*C) for x,y in B if x+y == M)
    return G


def giro(q,b,C,p,V):
    D = sum(b)
    S = D+C
    u = q-p
    L = max((z for x,y,z in V),default=0)
    assert q >= 2 and D>=C and p*C<=S and 2*p>=q and p<q
    if L+u*C <= D:
        tot['permiso 1'] += 1
    else:
        assert q>=4 and D<=u*C and L+u*C<=S
        tot['permiso 2'] += 1
        tot['permiso 2 núcleo no vacío'] += int(bool(V))
    G = filas(q,D,C,V)
    verificar([[a]*q for a in b+[C]],0,G)
    K = p*C
    pie = {(x,y) for x,y,z in G if z == K}
    assert all(any(x<=h and y<=w for h,w in pie) for x,y,z in G if z>K)
    assert all(any(x<=h and z-K<=w for h,w in pie) for x,y,z in G if z>K)
    H = {(x,y,z) for x,y,z in G if z<=K}
    H.update((x,z-K,y+K) for x,y,z in G if z>K)
    assert len(G)==len(H)
    for x,y,z in H:
        assert (y+S-1)//S+(max(x,z)+S-1)//S <= q
    verificar([[a]*q for a in b+[C]],0,H)
    return H


def variable(q,b,A,c,V):
    h0 = A.index(max(A))
    v = (h0+1)%q
    S = sum(b)
    cortes = list(accumulate(q*w for w in b))
    h = max(min(v for v in cortes if v>=j*S)-j*S for j in range(1,q))
    if c and h>A[h0]:
        return
    marcas = {(c,y) for y in cortes} if c else set()
    x = c
    for i in [h0]+[i for i in range(q) if i not in (h0,v)]:
        x += A[i]
        marcas.update((x,j*S) for j in range(1,q+1))
    assert x == c+sum(A)-A[v]
    marcas.update((x+a,y) for a,y,z in V)
    marcas.update((x+j*S,(q-j)*S) for j in range(1,q))
    N = c+sum(A)+q*S
    G = {(u,y,N-u-y) for u,y in marcas}
    verificar([[a]*q for a in b]+[A],c,G)
    tot['con cruce' if c else 'sin cruce'] += 1
    return h


if __name__ == '__main__':
    for q in range(2,11):
        for p in range((q+1)//2,q):
            for C in (1,3,5):
                for D in {max(C,(p-1)*C),p*C,(p+1)*C}:
                    V = giro(q,[D],C,p,set())
                    if q in (2,3,4,5,7):
                        A = [R.randint(1,12) for _ in range(q)]
                        variable(q,[D,C],A,0,V)
                        A[q//2] = q*(D+C)
                        variable(q,[D,C],A,3,V)
    for q in (3,4,5,7):
        for C in (4*q,5*q):
            p = (q+1)//2
            for D in ((p-1)*C,(q-p)*C,p*C):
                b = [D-1,1]
                L = filas(q,b[0],1,set())
                if max(z for x,y,z in L)+(q-p)*C > D and not (q>=4 and D<=(q-p)*C and max(z for x,y,z in L)+(q-p)*C <= D+C):
                    continue
                Z = giro(q,b,C,p,L)
                A = [q*(D+C)]+[R.randint(1,12) for _ in range(q-1)]
                variable(q,b+[C],A,5,Z)
    g = giro(5,[26,1],10,3,filas(5,26,1,set()))
    for c in (0,1,17,100):
        assert variable(5,[26,10,1],[100,16,17,18,19],c,g)==93
    for k in sorted(tot):
        print(k,tot[k])
