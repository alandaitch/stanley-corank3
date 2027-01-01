"""Control independiente de OBCCX1–3. Python 3.12."""
from collections import deque
from itertools import combinations, permutations
from math import gcd
from random import Random


def alfa(m):
    return {tuple((u*i+t)%m for i in range(m)) for u in range(1,m)
            if gcd(m,u)==1 for t in range(m) if (3*t)%m==0}


def automorfismos(m):
    T = {frozenset(a) for a in combinations(range(m),3) if sum(a)%m==0}
    vecinos = [{j for h in T if i in h for j in h if i!=j} for i in range(m)]
    vistos = set()

    def extender(f):
        i = len(f)
        if i==m:
            vistos.add(f)
            return
        for a in sorted(set(range(m))-set(f)):
            if len(vecinos[a])!=len(vecinos[i]):
                continue
            if any((j in vecinos[i])!=(f[j] in vecinos[a]) for j in range(i)):
                continue
            if any(frozenset((u,v,i)) in T and frozenset((f[u],f[v],a)) not in T
                   for u,v in combinations(range(i),2)):
                continue
            extender(f+(a,))

    extender(())
    return vistos


def enlace(m,x,y):
    a = (x+1)%m
    b = (y+1)%m
    c = (-1-x-y)%m
    return len({a,y,c})==len({x,b,c})==3


def diferencias():
    ejemplos = {4:(1,0,2,3),5:(0,1,3,2,4),6:(0,2,1,3,5,4),
                7:(0,1,4,5,2,3,6),9:(0,1,5,6,7,2,3,4,8)}
    for m in range(4,13):
        A = automorfismos(m)
        B = alfa(m)
        assert B<=A
        if m in ejemplos:
            assert ejemplos[m] in A-B
        else:
            assert A==B
        print('Módulo',m,'automorfismos',len(A),'afines',len(B))
    tablas = {10:{0:[2,3,5,6,7],2:[9],3:[1],6:[4,8]},
              11:{0:[2,3,4,6,7,8],2:[10],3:[1,5],4:[9]},
              12:{0:[2,3,4,6,7,8,9],2:[5,11],3:[1],4:[10]}}
    for m in range(10,121):
        G = [{y for y in range(m) if enlace(m,x,y)} for x in range(m)]
        assert all(m-len(a)<=6 for a in G)
        if m in tablas:
            visto = {0}
            for x,V in tablas[m].items():
                assert x in visto and set(V)<=G[x]
                visto.update(V)
            assert len(visto)==m
        else:
            assert all(S&T for S,T in combinations(G,2))
    print('Grafos de diferencias verificados de 10 a 120')


def primer_caso():
    total = simple = 0
    for h in range(1,31):
        m = 6*h+1
        reps = [i if 2*i<m else i-m for i in range(m)]
        C = 100*m*m
        X = [0]+[(3*(m if abs(r)==1 else abs(r))+(1 if r>0 else -1))
                 for r in reps[1:]]
        assert len(set(X))==m and max(map(abs,X))<C/(4*m)
        for f in automorfismos(m) if h==1 else alfa(m):
            total += 1
            assert any(reps[f[2*j]]>reps[f[-j]] for j in (-1,1))
            if h>1:
                for signo in (-1,1):
                    assert any(X[f[signo*2*r]]>X[f[-signo*r]] for r in range(1,2*h,2))
                    simple += 1
    print('Comparaciones simultáneas',total,'y de lado único',simple)


def posiciones(w):
    """Propagar los desplazamientos entre vértices sin marcar por el punto medio."""
    m = len(w)
    n = sum(w)
    P = {(i,j,m-i-j) for i in range(m+1) for j in range(m-i+1) if (i-j)%3}
    a = w[0]
    u = (1,0,m-1)
    vistos = {u:(a,0,n-a)}
    cola = deque([u])
    while cola:
        v = cola.popleft()
        for i,j in permutations(range(3),2):
            h = 3-i-j
            r,s = (h+1)%3,(h+2)%3
            t = list(v)
            t[i] += 1
            t[j] -= 1
            t = tuple(t)
            if t not in P:
                continue
            d = v[r]+t[r]-v[s]-t[s]
            assert d%2==0 and ((h+1)*m+d//2)%3==0
            b = (((h+1)*m+d//2)//3)%m
            z = list(vistos[v])
            z[i] += w[b]
            z[j] -= w[b]
            assert min(z)>=0
            if t in vistos:
                assert vistos[t]==tuple(z)
            else:
                vistos[t] = tuple(z)
                cola.append(t)
    assert set(vistos)==P
    return vistos


def demandas(k,w):
    m = 3*k
    pref = w[k]
    cortes = [pref]
    intervalos = []
    for j in range(1,k):
        pref += w[(k-2*j+1)%m]
        b = w[(k-2*j)%m]
        c = w[k+j]
        intervalos.extend([(pref,pref+c),(pref+b,pref+b+c)])
        cortes.extend([pref,pref+b+c])
        pref += b+c
    cortes.append(pref+w[1-k])
    assert cortes[-1]+w[-k]==sum(w)
    return sorted(intervalos),cortes


def segundo_caso():
    rng = Random(348)
    pares = sitios = 0
    for k in range(5,52,2):
        m = 3*k
        V,U = 10*m,100*m
        for i in range(1,k):
            for a,b in permutations([i,i+k,i+2*k],2):
                E = {a,-2*a%m}
                F = {b,-2*b%m}
                if E&F:
                    continue
                pesos = [U if p in E else V if p in F else 1 for p in range(m)]
                demandas_ij,_ = demandas(k,pesos)
                # Relajación que permite cualquier subconjunto de las letras pequeñas.
                assert any(all(r<t or t+m-4<l for t in [0,2*U,2*V,2*U+2*V])
                           for l,r in demandas_ij)
                pares += 1
        w = [rng.randrange(1,100) for j in range(m)]
        D = posiciones(w)
        n = sum(w)
        intervalos,cortes = demandas(k,w)
        borde = sorted((p[1],n-p[0]) for v,p in D.items() if min(v)>0 and v[2]==1)
        assert intervalos==borde
        for v,p in D.items():
            if min(v):
                assert any(p[1]<=s<=n-p[0] for s in cortes)
                sitios += 1
    print('Parejas especiales ordenadas',pares,'sitios para la construcción positiva',sitios)


def dilatar():
    rng = Random(804)
    total = 0
    for m in range(10,36):
        w = [rng.randint(1,19) for _ in range(m)]
        S = {v for v in posiciones(w).values() if min(v)>0}
        for d in range(2,7):
            V = [w[i//d] if i%d==0 else 0 for i in range(m*d)]
            R = {v for v in posiciones(V).values() if min(v)>0}
            assert S==R
            total += 1
    print('Dilataciones con anulación de pesos ajenos',total)


if __name__=='__main__':
    diferencias()
    primer_caso()
    segundo_caso()
    dilatar()
