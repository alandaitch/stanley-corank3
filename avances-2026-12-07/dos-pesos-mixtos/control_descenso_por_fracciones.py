"""Control de los caminos extraídos de una lista de sitios. Python 3.12."""
from collections import Counter, defaultdict
from math import factorial, gcd
from itertools import combinations, accumulate


def geometria(m, K, fusion):
    lineas = [tuple(range(K))]
    if fusion:
        assert m>=K+2 and K>=3
        lineas.append(tuple(range(m-3,m)))
    for a,b in combinations(range(m),2):
        if not any(a in L and b in L for L in lineas):
            lineas.append((a,b))
    return lineas


def ejemplo(m,K,fusion,orden):
    L = geometria(m,K,fusion)
    h = 1-m+sum(len(t)-1 for t in L)
    base = 4*m*factorial(m)*(h+1)**m+2
    a = [2*base**i+(j<2) for j,i in enumerate(orden)]
    n = sum(a)
    P = []
    for j in range(K,m):
        prev = a[:j]
        if fusion and j==m-1:
            prev = prev[:-2]+[sum(prev[-2:])]
        M = sum(prev)
        P.extend((x,M-x,n-M) for x in accumulate(prev[:-1]))
    assert len(P)==h
    return L,a,P


def examinar(L,a,P,eje,stats):
    m,n,h = len(a),sum(a),len(P)
    K = max(map(len,L))
    f = [sum(i in t for t in L) for i in range(m)]
    P = [p[eje:]+p[:eje] for p in P]
    alturas = sorted({p[2] for p in P},reverse=True)+[0]
    d = len(alturas)-1
    assert d>=m-K
    B = n-alturas[0]
    aristas = defaultdict(list)
    origenes,destinos = defaultdict(list),defaultdict(list)
    for t in L:
        origenes[sum(a[i] for i in t)].append(('L',t))
    destinos[B].append(('B',))
    for i in range(m):
        destinos[a[i]].extend([('p',i)]*(f[i]-1))
    esquinas = defaultdict(list)
    b,filas = [],[]
    for j,(u,v) in enumerate(zip(alturas,alturas[1:])):
        b.append(u-v)
        candidatos = sorted((x,y) for x,y,z in P if z>=u)
        F = [(x,y) for x,y in candidatos
             if not any(X>=x and Y>=y and (X,Y)!=(x,y) for X,Y in candidatos)]
        for xy in F:
            esquinas[xy].append(j)
        gaps = []
        for (x,_),(_,y) in zip([(0,0)]+F,F+[(0,0)]):
            w = n-u-x-y
            assert w>0
            aristas[w+b[j]].append((w,j))
            gaps.append(w)
        filas.append((F,gaps))
    assert len(esquinas)==h
    for xy,J in esquinas.items():
        assert J==list(range(min(J),max(J)+1))
        g = sum(b[j] for j in J)
        origenes[g].append(('D',xy))
    # Recorre las flechas en orden de masa y conserva la lista de pasos.
    salidas = defaultdict(list)
    for t,V in origenes.items():
        for nombre in V:
            salidas[t].append((nombre,t,[]))
    caminos = []
    for v in sorted(set(origenes)|set(aristas)|set(destinos)|
                    {t for F in aristas.values() for t,_ in F},reverse=True):
        assert len(salidas[v])==len(aristas[v])+len(destinos[v])
        for w,j in aristas[v]:
            nom,valor,pasos = salidas[v].pop()
            salidas[w].append((nom,valor,pasos+[j]))
        for fin in destinos[v]:
            nom,valor,pasos = salidas[v].pop()
            assert valor == v+sum(b[j] for j in pasos)
            caminos.append((nom,fin,pasos))
    assert len(caminos)==h+len(L)
    stats['caminos'] += len(caminos)
    stats['pasos'] += sum(len(J) for _,_,J in caminos)
    stats['ejes'] += 1
    g = gcd(n,*alturas)
    fuera = {i for i,x in enumerate(a) if x%g}
    assert any(fuera.issubset(t) for t in L)
    if fuera:
        stats['fuera'] += 1
    if d==m-K:
        stats['minimos'] += 1
        resto = [a.index(x) for x in b]
        S = set(range(m))-set(resto)
        assert len(S)==K and tuple(sorted(S)) in L and sum(a[i] for i in S)==B
        for j,(F,G) in enumerate(filas):
            extra = [n-alturas[j]-x-y for x,y in F if n-alturas[j]>x+y]
            v = resto[j]
            rayos = [sum(a[i] for i in t if i in S) for t in L if v in t and S.intersection(t)]
            assert sorted(G)==sorted(extra+rayos)
            S.add(v)


def divisibilidad():
    # Numerador completo por inclusión y exclusión, sin descomponer en capas.
    ncasos = 0
    for n in range(5,11):
        Z = [(x,y,n-x-y) for x in range(1,n-1) for y in range(1,n-x)]
        for P in combinations(Z,3):
            U = Counter()
            for l in range(1,4):
                for I in combinations(P,l):
                    widths = list(map(min,zip(*I)))
                    for r in range(4):
                        for w in combinations(widths,r):
                            U[sum(w)] += (-1)**(l+r+1)
            g = gcd(n,*(x for p in P for x in p))
            for axis in zip(*P):
                for s in (-1,1):
                    assert gcd(n,*axis,*(x for x,v in U.items() if s*v>0))==g
                    ncasos += 1
    print('pruebas por signo y eje',ncasos)


if __name__=='__main__':
    assert __debug__
    divisibilidad()
    stats = Counter()
    for m in range(3,10):
        for K in range(2,m):
            for fusion in range(1+(K>=3 and m>=K+2)):
                for inicio in range(m):
                    for paso in (1,-1):
                        orden = [(inicio+paso*i)%m for i in range(m)]
                        L,a,P = ejemplo(m,K,fusion,orden)
                        stats['ejemplos'] += 1
                        for eje in range(3):
                            examinar(L,a,P,eje,stats)
    for k,v in sorted(stats.items()):
        print(k,v)
