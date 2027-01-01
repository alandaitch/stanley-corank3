"""Controles CPCOX. Python 3.10 o posterior, -B y aserciones activas."""
from collections import Counter
from itertools import combinations, product, permutations, accumulate
from math import comb, factorial
from random import Random

R = Random(201371)
tot = Counter()


def anchuras(P,a,w):
    c,u = P
    X = [a*k for k in c]
    for x,j in zip(w,u):
        X[j] += x
    return tuple(X)


def cruce(F,a,w,p):
    V = [(anchuras(P,a,w),P[1][p]) for P in F]
    for ((x,i),(y,j)) in combinations(V,2):
        if i == j:
            continue
        B = [y[k] if k == i else x[k] if k == j else min(x[k],y[k])
             for k in range(len(x))]
        for c in (i,j):
            if not any(t == c and all(u>=v for u,v in zip(z,B)) for z,t in V):
                return False
    return True


def prueba_A(F,n,m):
    d = factorial(m)
    for p in range(m):
        for a in range(1,d+1):
            for W in product(range(1,d*(n+1)+1),repeat=m-1):
                tot['vectores Cramer'] += 1
                if not cruce(F,a,W[:p]+(0,)+W[p:],p):
                    return False
    return True


def cruce_formal(F,m):
    # Suficiencia por dominación en cada coeficiente, sin enumerar razones.
    # En el tercer color pedimos dominar una de las dos anchuras completas.
    for p in range(m):
        V = []
        for c,u in F:
            Z = [(v,)+tuple(int(j==k and i!=p) for i,j in enumerate(u))
                 for k,v in enumerate(c)]
            V.append((Z,u[p]))
        for (X,i),(Y,j) in combinations(V,2):
            if i == j:
                continue
            h = 3-i-j
            def domina(r,s):
                return all(x>=y for x,y in zip(r,s))
            def testigo(Z):
                return (domina(Z[i],Y[i]) and domina(Z[j],X[j])
                        and (domina(Z[h],X[h]) or domina(Z[h],Y[h])))
            assert all(any(k == l and testigo(Z) for Z,k in V) for l in (i,j))
            tot['cruces formales'] += 1


def compatible(P,V):
    a,u = P
    b,v = V
    for s in permutations(range(len(a))):
        if not all(s.index(i)<=s.index(j) for i,j in zip(u,v)):
            continue
        d = 0
        for j in s:
            d += a[j]-b[j]
            if d < 0:
                break
        else:
            return True
    return False


def prueba_B(F,n,m,rectas,r=3):
    # Para rango >3 se usa solamente la geometría uniforme.
    for incluir in product(range(2),repeat=m):
        S = {n+j for j,v in enumerate(incluir) if v}
        V = {tuple(n+1 if any(j==i and x for j,x in zip(u,incluir)) else c[i]
                   for i in range(r)) for c,u in F}
        H = Counter()
        for X in product(range(n+1),repeat=r):
            if any(all(y>x for x,y in zip(X,Y)) for Y in V):
                d = X.count(n)
                for j in range(r-d+1):
                    H[sum(X)+j] += (-1)**j*comb(r-d,j)
        G = Counter()
        for j in range(n+1):
            for A in combinations(range(n),j):
                if j+len(S) >= r and not any(S.union(A) <= L for L in rectas):
                    for k in range(j+1):
                        G[n-j+k] += (-1)**k*comb(j,k)
        if G != H:
            return False
    return True


def perfiles(n,m,r):
    for c in product(range(n+1),repeat=r):
        if sum(c) != n:
            continue
        for u in product(range(r),repeat=m):
            if all(a or i in u for i,a in enumerate(c)):
                yield c,u


def conteo(F,n,m,r):
    for W in product(range(2),repeat=m):
        V = {anchuras(P,1,W) for P in F}
        assert sum(min(v)>0 for v in V) == comb(n+sum(W)-1,r-1)
        tot['conteos de restricciones'] += 1


def pequeno(n,m,r):
    k = comb(n+m-1,r-1)
    lista = list(perfiles(n,m,r))
    grupos = combinations(lista,k)
    grupos = list(grupos) if r == 3 else [R.sample(lista,k) for _ in range(80)]
    if r != 3:
        U = []
        for J in combinations(range(1,n+m),r-1):
            u = sum(([i]*(b-a) for i,(a,b) in enumerate(zip((0,)+J,J+(n+m,)))),[])
            U.append((tuple(u[:n].count(i) for i in range(r)),tuple(u[n:])))
        grupos.append(U)
    for F in grupos:
        A = prueba_A(F,n,m)
        B = prueba_B(F,n,m,[],r)
        tot[f'rango {r}, pasa {int(A)}{int(B)}'] += 1
        if A and r==3:
            assert all(compatible(P,V) for P,V in combinations(F,2))
        if A:
            conteo(F,n,m,r)
            assert B
        if A and B:
            for a,w in [(1,(1,)*m),(3,tuple(range(4,4+m)))]:
                V = {anchuras(P,a,w) for P in F}
                assert len(V) == k
                # Unión frente a las cajas de tramos consecutivos del uniforme.
                T = (a,)*n+w
                X = tuple(accumulate(T))
                W = {tuple(y-x for x,y in zip((0,)+C,C+(X[-1],)))
                     for C in combinations(X[:-1],r-1)}
                assert numerador(V) == numerador(W)


def numerador(V):
    # Solo para pocas cajas y como comprobación externa de las dos pruebas.
    H = Counter()
    for j in range(1,len(V)+1):
        for I in combinations(V,j):
            X = list(map(min,zip(*I)))
            for k in range(len(X)+1):
                for L in combinations(X,k):
                    H[sum(L)] += (-1)**(j+k+1)
    return H


def intervalo(n,m,fin,colineal=False):
    # Asignar ternas reales mediante una factorización en rondas.
    largas = [set(range(n))] if colineal else []
    s = m if m%2 else m-1
    for h in range(s):
        U = [((h-i)%s,(h+i)%s) for i in range(1,(s+1)//2)]
        if s<m:
            U.append((h,s))
        for x,y in U:
            i,j = sorted((x,y))
            if j<=fin[i]:
                assert h<n
                largas.append({h,n+i,n+j})
    F = []
    if not colineal:
        F += [((i,j-i,n-j),(2,)*m) for i,j in combinations(range(1,n),2)]
    # Token -1 para una letra de T. Cada tupla es un bloque efectivo.
    B = [(-1,) for _ in range(n)]
    for j in range(m):
        for k in range(1,len(B)):
            U = sum(B[:k],())
            c = U.count(-1)
            F.append(((c,n-c,0),tuple(0 if i in U else 1 if i<j else 2 for i in range(m))))
        if j+1 == m:
            break
        A = []
        for v in B:
            if len(v)==2 and fin[v[0]] == j:
                A += [(v[0],),(-1,)]
            else:
                A.append(v)
        if fin[j] > j:
            libres = [i for i,v in enumerate(A) if v==(-1,)]
            A[R.choice(libres)] = (j,-1)
        else:
            A.append((j,))
        B = A
    assert all(compatible(P,V) for P,V in combinations(F,2))
    cruce_formal(F,m)
    assert prueba_B(F,n,m,largas)
    tot['intervalos'] += 1
    tot['perfiles de intervalos'] += len(F)
    return F,largas


if __name__ == '__main__':
    pequeno(2,2,3)
    pequeno(3,1,3)
    pequeno(3,2,4)
    F,L = intervalo(3,4,[3]*4,True)
    assert len(F)==8 and len(L)==7
    assert len({e for v in L for e in combinations(sorted(v),2)}) == 21
    for m in range(2,7):
        n = max(2,m if m%2 else m-1)
        for j in range(3):
            intervalo(n,m,[R.randrange(i,m) for i in range(m)],j==2)
    for k in sorted(tot):
        print(k,tot[k])
