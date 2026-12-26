"""Particiones por cortes y redes de tres descensos. Python 3.10 o posterior."""
from collections import Counter, defaultdict
from functools import cmp_to_key
from itertools import combinations, product
from random import Random

E = range(3)


def tri(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]


def rot(v,p,q):
    return (p[0]-v[0])*(q[1]-v[1])-(q[0]-v[0])*(p[1]-v[1])


def angular(v,p,q):
    a,b = [int((x[1],x[0]) < (v[1],v[0])) for x in (p,q)]
    return a-b if a!=b else -rot(v,p,q)


def red(S,n):
    adj = defaultdict(set)
    def edge(v,w):
        adj[v].add(w)
        adj[w].add(v)
    for v in S:
        for i in E:
            j,k = (i+1)%3,(i+2)%3
            U = [w for w in S if w[j]>=v[j] and w[k]>=v[k] and w!=v]
            if U:
                w = max(U,key=lambda x:x[i])
            else:
                w = list(v)
                w[j] += w[i]
                w[i] = 0
                w = tuple(w)
            edge(v,w)
    for i in E:
        a = sorted((v for v in tri(n) if not v[i]))
        for v,w in zip(a,a[1:]):
            edge(v,w)
    sig = {}
    for v,L in adj.items():
        orden = sorted(L,key=cmp_to_key(lambda p,q:angular(v,p,q)))
        for j,w in enumerate(orden):
            sig[w,v] = v,orden[j-1]
    caras = []
    exterior = 0
    while sig:
        p = next(iter(sig))
        ciclo = []
        q = p
        while True:
            ciclo.append(q[0])
            q = sig.pop(q)
            if p==q:
                break
        assert len(ciclo)==len(set(ciclo))
        area = sum(rot((0,0),v,w) for v,w in zip(ciclo,ciclo[1:]+ciclo[:1]))
        if area<0:
            assert area==-n*n
            exterior += 1
        else:
            caras.append(ciclo)
    assert exterior==1
    return caras


def cortes(n,azar):
    a = tri(n)
    fr = [sorted((x for x in a if min(x)==0),key=cmp_to_key(
        lambda p,q:angular((n,n),tuple(3*x for x in p),tuple(3*x for x in q))))]
    for _ in range(3*n):
        F = azar.choice(fr)
        i,j = sorted(azar.sample(range(len(F)),2))
        if not any(rot(F[i],F[j],p)>0 for p in F) or not any(rot(F[i],F[j],p)<0 for p in F):
            continue
        path = sorted((v for v in a if rot(F[i],F[j],v)==0 and
                       min(F[i],F[j])<v<max(F[i],F[j])),reverse=F[i]>F[j])
        fr.remove(F)
        fr.append(F[i:j+1]+path[::-1])
        fr.append(F[j:]+F[:i+1]+path)
    usados = {F[i-1] for F in fr for i,v in enumerate(F) if rot(F[i-2],F[i-1],v)}
    return [[v for v in F if v in usados] for F in fr]


def minimo(F):
    return tuple(map(min,zip(*F)))


def verificar(n,caras):
    aristas = Counter()
    area = 0
    for F in caras:
        for i,v in enumerate(F):
            w = F[i-1]
            assert rot(F[i-2],w,v)>=0
            aristas[tuple(sorted((v,w)))] += 1
            area += rot((0,0),w,v)
    assert area==n*n
    for e,t in aristas.items():
        assert t==(1 if any(v==w==0 for v,w in zip(*e)) else 2)
    A = [e for e,t in aristas.items() if t==2]
    V = {v for e in aristas for v in e}
    S = {v for v in V if min(v)>0}
    assert len(S)-len(A)+len(caras)==1
    inc = defaultdict(set)
    for v,w in aristas:
        inc[v].add(w)
        inc[w].add(v)
    bien = all(any(w[j]>=v[j] and w[k]>=v[k] for w in inc[v])
               for v in S for j,k in combinations(E,2))
    lados = Counter(minimo(e) for e in A)
    centros = Counter(minimo(F) for F in caras)
    coef = centros.copy()
    coef.subtract(lados)
    assert sum((n-sum(b))*c for b,c in coef.items())==n
    D = sum((n-sum(b))**2*c for b,c in coef.items())-n*n
    total = 0
    for i,j in combinations(E,2):
        for s in range(1,n):
            for t in range(1,n-s+1):
                disp = {v for v in V if v[i]>=s and v[j]>=t}
                while disp:
                    pila = [disp.pop()]
                    interior = True
                    while pila:
                        v = pila.pop()
                        interior &= min(v)>0
                        cerca = disp & inc[v]
                        pila.extend(cerca)
                        disp -= cerca
                    total += interior
    assert D==2*total and bien==(D==0)
    actual = Counter({(0,0,0):1})
    actual.subtract(coef)
    actual.subtract(S)
    H = set()
    for v in S:
        H.update(product(*(range(a) for a in v)))
    buscado = Counter()
    for m in H:
        for q in product((0,1),repeat=3):
            buscado[tuple(map(sum,zip(m,q)))] += (-1)**sum(q)
    assert bien==(actual==buscado)
    return D


if __name__=='__main__':
    azar = Random(163)
    for n in range(3,7):
        V = [v for v in tri(n) if min(v)]
        c = 0
        for k in range(len(V)+1):
            for S in combinations(V,k):
                L = list(S)
                azar.shuffle(L)
                assert verificar(n,red(L,n))==0
                c += 1
        print('Redes',n,c)
    for n in range(3,13):
        d = [verificar(n,cortes(n,azar)) for _ in range(200)]
        print('Cortes',n,len(d),d.count(0),max(d))
