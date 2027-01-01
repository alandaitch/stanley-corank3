"""Controles SPUNX1–2. Python 3.10 o posterior, aserciones activas."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from random import Random
import cilindros_por_color as c

tot = Counter()
rnd = Random(122731)


def restriccion(F,S):
    G = {(t,tuple(u[j] for j in S)) for t,u in F}
    return [(t,u) for t,u in G if min(c.anchuras((t,u),1,[1]*len(u))) > 0]


def orden(P,V):
    t,u = P
    s,v = V
    for y,x,z in permutations(range(3)):
        h = (y,x,z)
        if t[y]>=s[y] and t[z]<=s[z] and all(h.index(j)<=h.index(k) for j,k in zip(u,v)):
            return h
    raise AssertionError


def tri(F,n,m):
    assert len(F)==comb(n+m-1,2)
    tablas = {}
    for P,V in combinations(F,2):
        y,x,z = orden(P,V)
        D = tuple(i for i in range(m) if (P[1][i],V[1][i])!=(y,z))
        if D not in tablas:
            G = restriccion(F,D)
            tablas[D] = {c.anchuras(R,1,(1,)*len(D)):R for R in G}
            assert len(tablas[D])==len(G)==comb(n+len(D)-1,2)
        Y = P[0][y]-V[0][y]
        Z = V[0][z]-P[0][z]
        if Y>Z:
            P,V,y,z,Y,Z = V,P,z,y,Z,Y
        B = {k for k,i in enumerate(D) if V[1][i]==y}
        C = {k for k,i in enumerate(D) if P[1][i]==z}
        a,b,d = P[0][x],V[0][y],P[0][z]
        u = [0]*3
        u[x],u[y],u[z] = len(D)-len(B)-len(C)+a,len(B)+b,len(C)+d
        assert sum(u)+Y==n+len(D) and min(u)>0
        datos = {}
        for j in range(Y+1):
            for k in range(Y-j+1):
                v = u[:]
                v[x] += Y-j-k
                v[y] += j
                v[z] += k
                t,w = tablas[D][tuple(v)]
                H = {i for i,r in enumerate(w) if r==y}
                L = {i for i,r in enumerate(w) if r==z}
                f,g = len(H)-len(B),len(L)-len(C)
                assert (H<=B or B<=H) and (L<=C or C<=L)
                assert j or f<=0
                assert k or g<=0
                assert j+k<Y or g>=0 or f+g>=0
                assert j<Y or f>=0
                assert t[x]==a+Y-j-k+f+g
                if f==g==0:
                    assert H==B and L==C and t[x]>=a and t[y]>=b and t[z]>=d
                for vecino in ((j-1,k),(j,k-1),(j-1,k+1)):
                    if vecino in datos:
                        r,s = datos[vecino]
                        assert max(abs(r-f),abs(s-g))<=1
                datos[j,k] = (f,g)
                tot['vértices'] += 1
        assert (0,0) in datos.values()
        tot['triángulos'] += 1
        tot['lado máximo'] = max(tot['lado máximo'],Y)
        tot['triángulos positivos'] += Y>0
        tot['borrado directo'] += len(D)<m


def familias(n,m):
    V = list(c.perfiles(n,m,3))
    L = defaultdict(list)
    for i,P in enumerate(V):
        L[c.anchuras(P,1,(1,)*m)].append(i)
    G = [set() for _ in V]
    for i,j in combinations(range(len(V)),2):
        if c.compatible(V[i],V[j]):
            G[i].add(j)
            G[j].add(i)
    def rec(F,resto):
        if not resto:
            yield [V[i] for i in F]
            return
        h,*otros = sorted(resto,key=len)
        for i in sorted(h):
            yield from rec(F+[i],[s&G[i] for s in otros])
    yield from rec([],[set(h) for h in L.values()])


def criterio(F,n,m,L):
    if not all(c.compatible(P,V) for P,V in combinations(F,2)):
        return False
    for k in range(min(m,6)+1):
        for S in combinations(range(m),k):
            G = restriccion(F,S)
            if k<=3:
                R = [{i if i<n else n+S.index(i-n)
                      for i in H if i<n or i-n in S} for H in L]
                if not c.prueba_B(G,n,k,R):
                    return False
            for p in range(k):
                w = (n+1,)*p+(0,)+(n+1,)*(k-1-p)
                if not c.cruce(G,1,w,p):
                    return False
            tot['restricciones que pasan'] += 1
    return True


def peque(n,m):
    for F in combinations(c.perfiles(n,m,3),3):
        sol = c.prueba_A(F,n,m) and c.prueba_B(F,n,m,[])
        assert criterio(F,n,m,[])==sol
        tot['contraste original'] += 1
        tot['positivos originales'] += sol


def nongeneral():
    for n,m,f in [(3,4,[3]*4),(7,7,[6]*7),(7,7,[2,4,5,3,6,6,6])]:
        F,L = c.intervalo(n,m,f,True)
        assert criterio(F,n,m,L)
        tot['no uniformes'] += 1
        tot['sitios no uniformes'] += len(F)
        for i in (0,len(F)//2,len(F)-1):
            assert not criterio(F[:i]+F[i+1:],n,m,L)
            tot['omisiones detectadas'] += 1


if __name__=='__main__':
    peque(2,2)
    peque(3,1)
    nongeneral()
    for n,m in [(2,2),(3,1),(2,3),(3,2)]:
        for F in familias(n,m):
            tri(F,n,m)
            c.cruce_formal(F,m)
            tot[f'cliques n={n} m={m}'] += 1
    for n,m in [(9,4),(12,3)]:
        letras = [-1]*n+list(range(m))
        rnd.shuffle(letras)
        F = []
        for i,j in combinations(range(1,n+m),2):
            t,w = [0]*3,[None]*m
            for k,p in enumerate(letras):
                r = (k>=i)+(k>=j)
                if p<0:
                    t[r] += 1
                else:
                    w[p] = r
            F.append((tuple(t),tuple(w)))
        tri(F,n,m)
    for k in sorted(tot):
        print(k,tot[k])
