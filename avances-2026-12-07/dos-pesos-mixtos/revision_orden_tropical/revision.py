"""Demandas y recta de un paso tropical. Python 3.12 con aserciones."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache


def prefijo(P,w):
    V = {}
    for c in P:
        u = tuple(sum(a for a,k in zip(w,c) if k==j) for j in range(3))
        if min(u)>0:
            f = tuple(k if a else -1 for a,k in zip(w,c))
            assert V.get(u,f)==f
            V[u] = f
    return V


def serie(V,w,B):
    X = set()
    for v in V:
        X.update(product(*map(range,v)))
    num = Counter(map(sum,X))
    for _ in range(3):
        for j,s in list(num.items()):
            num[j+1] -= s
    S = {i for i,x in enumerate(w) if x}
    for k in range(3,len(S)+1):
        for A in combinations(sorted(S),k):
            if not any(b<=set(A) for b in B):
                continue
            h = Counter({sum(w[i] for i in S-set(A)):1})
            for i in A:
                for j,s in list(h.items()):
                    h[j+w[i]] -= s
            num.subtract(h)
    assert not any(num.values())


def paso(U,V,p,w,d):
    K = sorted(U)
    def extensiones(u):
        return [v for v in V if all(U[u][i]==V[v][i] for i,a in enumerate(w) if a)]
    A = {u:extensiones(u) for u in K}
    L = {u:{V[v][p] for v in A[u]} for u in K}
    assert all(L.values())
    def crece(u,v,j):
        return all(x>=y for i,(x,y) in enumerate(zip(u,v)) if i!=j)

    D = {u:{j for t in K if u!=t for j in L[t] if crece(t,u,j)} for u in K}
    assert all(D[u]<=L[u] and len(D[u])<=1 for u in K)
    for sectores in product(*(sorted(L[u]) for u in K)):
        M = [tuple(x+int(i==j) for i,x in enumerate(u)) for u,j in zip(K,sectores)]
        assert all(v in A[u] for u,v in zip(K,M))
        assert len(set(M))==len(K)
        otros = set(V)-set(M)
        if w[p]:
            assert not otros and all(U[u][p]==j for u,j in zip(K,sectores))
        monotona = all(not crece(u,v,i) or i==j for u,i in zip(K,sectores)
                       for v,j in zip(K,sectores))
        recta = all(not (v[j]-1>=u[j] and crece(u,v,j))
                    for u,j in zip(K,sectores) for v in otros)
        d["selecciones"] += 1
        d["arbitrarias que fallan"] += not (monotona and recta)
        if all(not D[u] or i in D[u] for u,i in zip(K,sectores)):
            d["por regla"] += 1
            assert monotona and recta
    d["pasos"] += 1
    d["repeticiones"] += bool(w[p])
    d["demandas"] += sum(map(len,D.values()))


def probar(nombre,m,P,B,valido):
    d = Counter()
    @lru_cache(None)
    def estado(w):
        V = prefijo(P,w)
        assert V
        serie(V,w,B)
        d["estados"] += 1
        return V
    vistos = set()
    for w in sorted(product(range(3),repeat=m),key=sum):
        if not valido(w):
            continue
        if sum(w)==3 and set(i for i,a in enumerate(w) if a) in B:
            assert set(estado(w))=={(1,1,1)}
            vistos.add(w)
        if w not in vistos:
            continue
        for i,a in enumerate(w):
            if a==2:
                continue
            v = w[:i]+(a+1,)+w[i+1:]
            if valido(v):
                paso(estado(w),estado(v),i,w,d)
                vistos.add(v)
                d["entradas de 5"] += int(m==7 and i==5)
    print(nombre,sorted(d.items()))


def fano():
    lineas = {frozenset(map(int,s)) for s in "012 034 056 135 146 236 245".split()}
    B = set(map(frozenset,combinations(range(7),3)))-lineas
    P = [tuple(map(int,s)) for s in
         "0100021 0100221 0100222 0102222 0110121 0110221 0112221 0112222".split()]
    probar("Fano",7,P,B,lambda w:not w[5] or w[0]==w[1] or w[3]==w[6])


def uniforme(m):
    B = set(map(frozenset,combinations(range(m),3)))
    P = [tuple(int(i>=a)+int(i>=b) for i in range(m)) for a,b in combinations(range(1,m),2)]
    probar("Uniforme "+str(m),m,P,B,lambda w:True)


if __name__=="__main__":
    uniforme(5)
    uniforme(6)
    fano()
