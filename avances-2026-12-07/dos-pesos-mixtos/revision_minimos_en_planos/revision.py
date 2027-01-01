"""Comprobación independiente MIPLX1–2. Python 3.10, aserciones activas."""
from itertools import combinations, permutations, product
from collections import Counter
from math import comb
from random import Random

tot = Counter()
rng = Random(364017)


def menor(p,q):
    return p[0]<=q[0] and p[1]<=q[1]


def maximos(P):
    return sorted(p for p in P if not any(p!=q and menor(p,q) for q in P))


def verificar(P,n,bruto):
    assert all((min(x,y),min(z,w)) in P for (x,z),(y,w) in combinations(P,2))
    neg,pos = Counter(),Counter()
    for p in P:
        x,z = p
        I = maximos({q for q in P if q!=p and menor(q,p)})
        J = [(0,z)]+I+[(x,0)]
        C = Counter({0:1})
        v,u = Counter(),Counter([x,z])
        for s,r in I:
            u[x+z-s-r] += 1
        for a,b in zip(J,J[1:]):
            v[x+z-a[0]-b[1]] += 1
        if I and I[0][1]==z:
            u[x] -= 1
            v[x] -= 1
            tot['borde horizontal'] += 1
        if I and I[-1][0]==x:
            u[z] -= 1
            v[z] -= 1
            tot['borde vertical'] += 1
        assert min(u.values())>=0 and min(v.values())>=0
        C.update(v)
        C.subtract(u)
        pos.update(v)
        neg.update(u)
        if bruto:
            L = Counter()
            for a,b in product(range(1,x+1),range(1,z+1)):
                if not any(menor((a,b),q) for q in I):
                    d = x+z-a-b
                    for j,t in enumerate((1,-2,1)):
                        L[d+j] += t
            assert C==L
            tot['regiones'] += 1
    D = maximos(P)
    for x,z in D:
        neg[n-x-z] += 1
    for a,b in zip([(0,0)]+D,D+[(0,0)]):
        pos[n-a[0]-b[1]] += 1
    H = Counter({0:len(P),n:-1})
    H.update(pos)
    H.subtract(neg)
    if bruto:
        L = Counter()
        for a,b in product(range(1,n),repeat=2):
            h = max((n-x-z for x,z in P if a<=x and b<=z),default=0)
            for y in range(1,h+1):
                d = n-a-b-y
                for j,t in enumerate((1,-3,3,-1)):
                    L[d+j] += t
        assert H==L
        for m in +pos:
            V = {k for k in +neg if k<m}
            A = V.copy()
            for j in range(1,len(P)+1):
                A = {a+b for a in A for b in V if a+b<=m}
                if m in A:
                    break
            assert m in A
            tot['descensos'] += 1
        tot['proyecciones'] += 1
    return H, +neg, +pos


def reticula(n):
    V = [(x,z) for x in range(1,n) for z in range(1,n-x)]
    for k in range(1,len(V)+1):
        for F in combinations(V,k):
            P = set(F)
            if all((min(x,y),min(z,w)) in P for (x,z),(y,w) in combinations(P,2)):
                verificar(P,n,True)


def caso(m,i,j):
    E = set(range(m))
    R = set(range(i,j))
    L = [R] if R else []
    L += [set(U) for U in combinations(E,2) if not set(U)<=R]
    h = 1-m+sum(len(H)-1 for H in L)
    B = 4*(h+1)
    K = B**((h+2)**2)
    p = list(range(m))
    rng.shuffle(p)
    w = [(K+1)**k for k in p]
    n = sum(w)
    P = {(sum(w[:a]),sum(w[b:])) for a,b in combinations(range(1,m),2)
         if not (i<a and b<j)}
    assert len(P)==h
    H,neg,pos = verificar(P,n,False)
    T = Counter({0:h,n:-1})
    for X in L:
        T[sum(w[e] for e in X)] += 1
    for e in E:
        T[w[e]] -= sum(e in X for X in L)-1
    assert T==H
    def conjunto(z):
        U = {e for e in E if (z//w[e])%(K+1)}
        assert sum(w[e] for e in U)==z
        return U
    for k in (*neg,*pos):
        if k in neg and k not in w:
            assert pos[k]>=neg[k]
        assert sum((k//a)%(K+1) for a in w)<=K
    M = {u:(conjunto(u[0]),conjunto(n-sum(u)),conjunto(u[1])) for u in P}
    for u in P:
        X,Y,Z = M[u]
        assert X|Y|Z==E and len(X)+len(Y)+len(Z)==m
        for v in P:
            if menor(u,v):
                assert Y>=M[v][1]
                if u[1]==v[1]:
                    assert X<=M[v][0] and Z==M[v][2]
                if u[0]==v[0]:
                    assert Z<=M[v][2] and X==M[v][0]
    U = Counter()
    for e in E:
        D = maximos({u for u in P if e in M[u][1]})
        V = {tuple(sorted((a,e,b))) for u in D for a in M[u][0] for b in M[u][2]}
        U.update(V)
    assert U==Counter(t for t in combinations(sorted(E),3) if not set(t)<=R)
    tot['pesos genéricos'] += 1
    tot['bases'] += len(U)


def plano(q):
    orient = {(1,x,y) for x,y in product(range(q),repeat=2)}
    orient |= {(0,1,x) for x in range(q)}|{(0,0,1)}
    V = sorted(orient)
    E = set(range(len(V)))
    L = [{i for i,y in enumerate(V) if sum(a*b for a,b in zip(x,y))%q==0} for x in V]
    assert len(E)==q*q+q+1 and all(len(H)==q+1 for H in L)
    if q==2:
        M = []
        for c in product(range(3),repeat=len(E)):
            if len(set(c))<3 or any(len({c[i] for i in H})==3 for H in L):
                continue
            X,Y,Z = [{i for i,v in enumerate(c) if v==j} for j in range(3)]
            assert all(any(not A&H for H in L) for A in (X,Y,Z))
            M.append((X,Y,Z))
        for (X,Y,Z),(A,B,C) in product(M,repeat=2):
            if X<=A and Z>=C:
                assert (E-A)&(E-Z)==Y&B and Y&B
                tot['pares de extremos'] += 1
        tot['coloraciones de Fano'] = len(M)
    for e in E:
        R = [H-{e} for H in L if e in H]
        listas = permutations(R) if q<5 else [rng.sample(R,len(R)) for _ in range(8)]
        for T in listas:
            for i in range(1,len(T)-1):
                X,Z = set.union(*T[:i]),set.union(*T[i+1:])
                assert X and Z and not X&Z and E-X-Z==T[i]|{e}
                for f in T[i]:
                    A = [H for H in L if f in H and e not in H]
                    assert len(A)==q and all(H&X and H&Z for H in A)
                    tot['rectas contradictorias'] += q
            tot[f'órdenes q={q}'] += 1


if __name__=='__main__':
    for n in range(3,7):
        reticula(n)
    for m in range(3,8):
        for i,j in [(0,0)]+[(i,j) for i,j in combinations(range(m+1),2) if 3<=j-i<m]:
            caso(m,i,j)
    for q in (2,3,5):
        plano(q)
    for k in sorted(tot):
        print(k,tot[k])
