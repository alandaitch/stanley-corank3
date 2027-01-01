"""Comprobación independiente de la base por cocientes lineales directos."""
from itertools import combinations, product
from collections import Counter
from random import Random

p = 1000003
assert all(p % d for d in range(2,1002))
T = Counter()
rng = Random(30492141)

def plano(d):
    return [(d-j-i,j,i) for j in range(d+1) for i in range(d-j+1)]

def altura(a):
    return [sum(a[r+1:]) for r,w in enumerate(a) for _ in range(w)]

def caja(a):
    if len(a) != 3:
        return set()
    return set(product(*map(range,a[::-1])))

def anade(M,j=0,i=0):
    return {(x,y+j,z+i) for x,y,z in M}

def region(A,B,c):
    return {(x,j,i) for i,a in enumerate(altura(A))
                    for j,b in enumerate(altura(B)) for x in range(c+a+b)}

def producto(idx,fs):
    R = {(0,0,0):1}
    for i in idx:
        for a,b,c in fs[i]:
            S = Counter()
            for (k,j,h),v in R.items():
                S[k+1,j,h] += v*a
                S[k,j+1,h] += v*b
                S[k,j,h+1] += v*c
            R = {x:v%p for x,v in S.items() if v%p}
    return R

def rango(filas):
    base = {}
    for r in filas:
        while r:
            i = max(r)
            if i not in base:
                v = pow(r[i],-1,p)
                base[i] = {j:v*x%p for j,x in r.items()}
                break
            m = r[i]
            for j,x in base[i].items():
                y = (r.get(j,0)-m*x)%p
                if y:
                    r[j] = y
                else:
                    r.pop(j,None)
    return len(base)

def Macaulay(G,fs,cortes,M,etiqueta,mas=None):
    # Generadores por rectas reales. En rango bajo la única recta es total.
    G = frozenset(G)
    lineas = set(frozenset(l)&G for l in cortes)
    lineas.update(frozenset(l) for l in combinations(G,min(len(G),2)))
    lineas = {l for l in lineas if not any(l<t for t in lineas)}
    if len(lineas) <= 1:
        assert not M
        T['vacíos'] += 1
        return
    g = [producto(sorted(G-l),fs) for l in lineas]
    if mas is not None:
        g.append(producto(mas,fs))
    D = sum(len(fs[h]) for h in G)-3
    for a in M:
        assert sum(a)<=D
        for i in range(3):
            if a[i]:
                assert tuple(x-(i==h) for h,x in enumerate(a)) in M
        if sum(a)<D and mas is None:
            assert any(tuple(x+(i==h) for h,x in enumerate(a)) in M
                       for i in range(3))
    for d in range(D+2):
        cols = plano(d)
        I = {m:h for h,m in enumerate(cols)}
        J = {I[m] for m in cols if m in M}
        filas = []
        for f in g:
            for a,b,c in plano(d-sum(next(iter(f)))):
                filas.append({I[(x+a,y+b,z+c)]:v for (x,y,z),v in f.items()})
        r = rango([r.copy() for r in filas])
        rc = rango([{i:v for i,v in r.items() if i not in J} for r in filas])
        assert r == rc == len(cols)-len(J), (etiqueta,d,r,rc,len(cols),J)
        T[etiqueta] += 1
        T['dim'] += len(J)

def ensayo(A,B,S,a,b,t=0,central=False,mezcla=0):
    # Los indicadores a,b valen uno si se usa una terna libre en ese grupo.
    G,H,c = map(sum,(A,B,S))
    la,lb,ls = map(len,(A,B,S))
    X,Y,R = (tuple(range(o,o+h)) for o,h in [(0,la),(la,lb),(la+lb,ls)])
    W = X+Y+R
    cortes = []
    if not a:
        cortes.append(X)
    if not b:
        cortes.append(Y)
    if t:
        assert A == B == (1,) and S == (1,1,1)
        cortes.append(X+R[:2])
        if t==2:
            cortes.append(Y+R[1:])
    ms = caja(S)
    mx = region(A,S,0)
    my = region(S,B,0)
    if a:
        mx |= anade(caja(A),j=c)
    if b:
        my |= anade({(x,z,y) for x,y,z in caja(B)},i=c)
    if t:
        mx = {(0,0,0),(1,0,0)}
    if t==2:
        my = {(0,0,0),(0,0,1)}
    if central:
        mx = {(x,y,z) for x in range(c) for z,n in enumerate(altura(A))
              for y in range(n)}
        my = {(x,y,z) for x in range(c) for y,n in enumerate(altura(B))
              for z in range(n)}
        if a:
            mx |= {(x+c,y,z) for x,y,z in caja(A)}
        if b:
            my |= {(x+c,z,y) for x,y,z in caja(B)}
    L = region(A,B,c)
    if mezcla:
        assert b and len(B)==3
        L = set()
        for m,(h,w) in enumerate(zip(X,A)):
            if m>=mezcla:
                V = B
            else:
                r = 1+(m%2)
                cortes.append((h,Y[0],Y[r]))
                V = (B[0]+B[r],B[3-r])
            if m:
                def prefijos(W):
                    return [sum(W[:j]) for j in range(len(W)+1)]
                for q in prefijos(V):
                    assert any(q<=j<=q+w for j in prefijos(vieja))
            vieja=V
            L |= {u for u in region(A,V,c) if sum(A[:m])<=u[2]<sum(A[:m+1])}
        assert all(x<c+altura(V)[y] for x,y,z in my)
    M = L | anade(mx,j=H) | anade(my,i=G) | anade(ms,j=H,i=G)
    fs = {h:[(1,rng.randrange(p),rng.randrange(p)) for _ in range(g)]
          for h,g in enumerate(A+B+S)}
    if central:
        assert ls==1
        fs[R[0]] = [(1,0,0)]*c
    Macaulay(R,fs,cortes,ms,'S')
    for Z,u,nos,extra in [(X,mx,2,'A'),(Y,my,1,'B')]:
        ff = dict(fs)
        for h in R:
            ff[h] = [tuple(v if j!=nos else 0 for j,v in enumerate(f))
                     for f in fs[h]]
        Macaulay(Z+R,ff,cortes,u,extra,Z)
    Macaulay(W,fs,cortes,M,'N')
    T['ejemplos']+=1
    T['ternas S']+=bool(t)
    T['ternas mixtas']+=bool(mezcla)
    T['común x']+=central
    T['grados altos']+=bool(ms)
    T['máximo'] = max(T['máximo'],G+H+c)

if __name__=="__main__":
    for A,a in [((1,),0),((1,2),0),((2,1,2),0),((1,1,2),1)]:
        for B,b in [((2,),0),((2,1,1),0),((2,1,1),1)]:
            for S in [(),(2,),(1,2),(1,1,1),(1,2,1)]:
                if len(A+B+S)<3:
                    continue
                ensayo(A,B,S,a,b)
                if len(S)==1:
                    ensayo(A,B,S,a,b,central=True)
    for t in (1,2):
        ensayo((1,),(1,),(1,1,1),0,0,t=t)
    for A in [(2,1),(1,2),(2,1,1)]:
        for m in (1,2):
            for S in [(),(2,),(1,1,1)]:
                ensayo(A,(2,1,1),S,0,1,mezcla=m)
                if len(S)==1:
                    ensayo(A,(2,1,1),S,0,1,central=True,mezcla=m)
    for k in sorted(T):
        print(k,T[k])
