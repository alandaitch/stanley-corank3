"""Tiras de cuatro filas. Control auxiliar. Ejecutar con aserciones."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

def techo(a,b):
    return -(-a//b)

def margenes():
    for z,m in enumerate((2,2,3,3,3,4,4,4),3):
        def h(j):
            return j+z+(z-1)//2
        def u(j):
            return j*z+comb(z,2)
        a = techo(h(m)+3*u(m),z-2)
        b = techo(h(m+1)+u(m+1),m-1)
        y = techo(85-z,2)
        assert max(a,b)<=y
        print("fila",z,m,a,b,y)

def polinomio(t):
    # Coeficientes a partir del numerador de CT (1).
    p = Counter()
    p[0] += len(t)-1
    p[sum(t)] += 1
    p.subtract(t)
    return [sum((i+1-j)*p[j] for j in range(i+1)) for i in range(7)]

def objetivo(rayos,largas):
    pares = {(x,y) for i,r in enumerate(rayos) for j in range(i+1,len(rayos))
             for x in ((i,h) for h in range(len(r))) for y in ((j,h) for h in range(len(rayos[j])))}
    def tipo(t):
        return tuple(sorted(rayos[i][j] for i,j in t))
    cantidad = Counter()
    for t in largas:
        assert len(set(i for i,_ in t))==len(t) and len(t)>=3
        assert sum(tipo(t))<=6
        for e in combinations(sorted(t),2):
            pares.remove(e)
        cantidad[tipo(t)]+=1
    cantidad.update(tipo(t) for t in pares)
    counts = Counter()
    hist = Counter()
    S = 0
    for t,n in cantidad.items():
        counts[sum(t)] += n
        S += n*(t.count(1)//2)
        for i,v in enumerate(polinomio(t)):
            hist[i] += n*v
    assert not hist[5] and not hist[6]
    return (counts[6],counts[5],counts[4],counts[3],S),hist

def orden(g,prescrito):
    impares = sorted(j for j,r in enumerate(g) if r%2)
    pares = [i for i in range(len(g)) if i not in impares]
    if prescrito in pares:
        pares.remove(prescrito)
        pares.insert(0,prescrito)
    k = len(impares)
    if k==1:
        return pares+impares,prescrito in impares
    impares.sort(key=g.__getitem__)
    a = []
    if prescrito in impares:
        impares.remove(prescrito)
        a.append(prescrito)
    while impares:
        a.append(impares.pop(0 if len(a)%2 else -1))
    return (a+pares if prescrito in a else pares+a),False

def tablero(rayos,largas,prescrito):
    g = [sum(r) for r in rayos]
    G = sum(g)
    assert G-max(g)>=85
    (al,be,ga,M,S),objetivo_hist = objetivo(rayos,largas)
    ind,trasponer = orden(g,prescrito)
    assert sorted(ind)==list(range(len(g)))
    assert (ind[-1] if trasponer else ind[0])==prescrito
    alturas = []
    z = G
    for i in ind:
        z-=g[i]
        alturas.extend([z]*g[i])
    area = sum(alturas)
    if G%2:
        alturas.append(0)
    a,b = alturas[::2],alturas[1::2]
    filas = range(len(a))
    q = sum(v//2 for v in b)
    L = area-4*q
    k = sum(x%2 for x in g)
    assert L<=G+max(0,(k-2)//2)
    assert area==12*al+8*be+4*ga+2*M+S
    assert S>=k//2 and (S-k//2)%2==0
    f = []
    faltan = al
    for j in filas:
        r = max(0,(b[j+2]-3)//4) if j+2<len(b) else 0
        w = min(faltan,r,al//2 if al>=2 else 1)
        f.append(w)
        faltan-=w
    assert not faltan
    ell = [4*f[0]]+[4*i for i in f[:-1]]
    if al==1:
        ell[1]=2
    F = sum(ell)//2-2*al
    assert 0<=F<=al
    W = [max(0,(y-l)//3) for y,l in zip(b[1:]+[0],ell)]
    for j in range(len(b)-1):
        if b[j]>=3 and b[j+1]==1:
            assert ell[j]==0 and W[j]==0
            W[j]=1
    assert sum(W)>=max(be,G)
    O = sum(int(b[j]%2 and W[j]>0) for j in filas)
    if k==1:
        lim = L//2-(1 if g[ind[-1]]>=3 else g[ind[-2]]//2)
        assert O>=lim>=42
    C = 3*al+2*be+ga
    x = max(0,C-q)
    assert x<=min(be,(be+O)//2)
    n = [0]*len(a)
    faltan = be
    for j in filas:
        if b[j]%2 and W[j] and faltan:
            n[j]+=1
            faltan-=1
    for j in filas:
        i = min(faltan//2,(W[j]-n[j])//2)
        n[j]+=2*i
        faltan-=2*i
    for j in filas:
        i = min(faltan,W[j]-n[j])
        n[j]+=i
        faltan-=i
    assert not faltan
    assert sum((n[j]+b[j]%2)//2 for j in filas)>=x
    previstas = {}
    domino = []
    guarda = set()
    def pieza(i,j,w,h):
        for y in range(h):
            for x in range(w):
                p = i+x,j+y
                assert p not in previstas
                previstas[p]=w+h-2-x-y
    cuadrados = ga+al-F
    for j in filas:
        i = 2*j
        for y in range(0,4*f[j],4):
            pieza(i,y,2,4)
        for y in range(4*f[j],ell[j],2):
            pieza(i,y,2,2)
        for y in range(ell[j],ell[j]+3*n[j],3):
            pieza(i,y,2,3)
            guarda.add((i+2,y))
        y = ell[j]+3*n[j]
        while y+1<b[j] and cuadrados:
            pieza(i,y,2,2)
            cuadrados-=1
            y+=2
        while y<b[j]:
            domino.append((i,y,2,1))
            y+=1
        if (a[j]-y)%2:
            pieza(i,y,1,1)
            y+=1
        while y<a[j]:
            domino.append((i,y,1,2))
            y+=2
        assert y==a[j]
    assert not cuadrados
    assert len(domino)==M+be+(S-k//2)//2
    domino.sort(key=lambda dat:dat[:2] not in guarda)
    for j,(x0,y0,w,h) in enumerate(domino):
        if j<M+be:
            pieza(x0,y0,w,h)
        else:
            pieza(x0,y0,1,1)
            pieza(x0+w-1,y0+h-1,1,1)
    assert guarda.issubset(previstas) and all(previstas[v] for v in guarda)
    assert len(previstas)==area
    edades = {}
    for i in reversed(range(G)):
        for j in reversed(range(alturas[i])):
            v = previstas[i,j]
            w = min(edades.get((i+1,j),8),edades.get((i,j+1),8))+1 if v else 0
            assert w==v
            if (i+1,j) not in edades or (i,j+1) not in edades:
                assert w<=1
            edades[i,j]=w
    assert Counter(edades.values())==objetivo_hist
    return G,area,al,be,ga,M,S,x

def grupos(t,p):
    rayos = [[a]*p for a in t]
    largas = [[(i,(x+i*y)%p) for i in range(len(t))] for x in range(p) for y in range(p)]
    return rayos,largas

def un_unitario():
    rayos = [[1]]+[[2] for i in range(64)]
    largas = [[(0,0),(i,0),(i+32,0)] for i in range(1,33)]
    for desplazamiento in (0,32):
        for i in range(1,32):
            for j in range(i+1,32):
                if j<i^j:
                    largas.append([(a+desplazamiento,0) for a in (i,j,i^j)])
    return rayos,largas

def tres_unitarios():
    # Dos pares 11, cada uno sobre una transversal 1122.
    rayos = [[1,1]+[2]*44,[1]]+[[2]]*44
    a,b,c = (0,0),(0,1),(1,0)
    e = [(i+2,0) for i in range(44)]
    largas = [[a,c,*e[:2]],[b,c,*e[2:4]]]
    largas.extend([[c,(0,i+2),t] for i,t in enumerate(e[4:])])
    largas.extend([[a,e[i+2],e[i+23]] for i in range(21)])
    f = e[:2]+e[4:]
    largas.extend([[b,f[i],f[21+(i+4)%21]] for i in range(21)])
    return rayos,largas

def muestras():
    yield un_unitario()
    yield tres_unitarios()
    for t in ("111","112","1111","122","1112","11111",
              "222","1122","11112","111111"):
        yield grupos(tuple(map(int,t)),17 if t=="111111" else 47)
    for al in range(4):
        r,t = grupos((1,1,2,2),29)
        yield r,t[:al]
    yield [[2]*43,[2]*500,[1]],[[(0,j),(1,j),(2,0)] for j in range(43)]
    rng = Random(47)
    for _ in range(24):
        rayos = [[rng.randint(1,2) for _ in range(rng.randint(6,12))] for _ in range(16)]
        pares = set()
        largas = []
        for j in range(400):
            lista = rng.sample(range(16),rng.randint(3,6))
            t = [(i,rng.randrange(len(rayos[i]))) for i in lista]
            p = set(combinations(sorted(t),2))
            if not (p & pares) and sum(rayos[i][x] for i,x in t)<=6:
                pares.update(p)
                largas.append(t)
        yield rayos,largas

if __name__=="__main__":
    margenes()
    casos = celdas = 0
    print("muestra G área alfa beta gamma M S x")
    for numero,(r,t) in enumerate(muestras()):
        for i in sorted({0,len(r)//2,len(r)-1}):
            v = tablero(r,t,i)
            casos+=1
            celdas+=v[1]
            if not i and numero<17:
                print(numero,*v)
    print("tableros",casos,"celdas",celdas)
