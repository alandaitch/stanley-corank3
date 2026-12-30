"""Inserción de pesos tres. Comprobaciones auxiliares."""
from collections import Counter
from random import Random
from control_tiras_de_cuatro_filas import objetivo, tres_unitarios

recuento = Counter()

def celdas(g):
    x,y = 0,sum(g)
    for a in g:
        y-=a
        for i in range(x,x+a):
            for j in range(y):
                yield i,j
        x+=a

def verificar(g,marcas,libre=False):
    A = {}
    for x,y in reversed(list(celdas(g))):
        A[x,y] = 0 if (x,y) in marcas else min(A.get((x+1,y),10),A.get((x,y+1),10))+1
        assert A[x,y]<=4
    assert marcas<=A.keys()
    x,y=0,sum(g)
    for j,a in enumerate(g):
        y-=a
        for r in range(a):
            for p in ((x-1,y+r),(x+r,y-1)):
                if min(p)<0:
                    continue
                assert A[p]<=2
                if A[p]==2 and not (libre and j==0):
                    assert (a-r)%3==0
        x+=a
    return A

def agregar(g,A,i,listas,libre=False):
    assert not libre or (g[0]>=3 and i>0)
    marcas = {p for p,a in A.items() if not a}
    suma = Counter(A.values())
    for j,w in enumerate(g):
        if j==i or not w:
            continue
        partes = listas[j]
        assert sum(partes)==w and min(partes)>0 and max(partes)<=3
        for c in partes:
            for a in range(3):
                for b in range(c):
                    suma[a+b]+=1
        x,y=sum(g[:j]),sum(g[j+1:])
        def local(a,b):
            return (x+a,y+b) if j<i else (x+b,y+a)
        partes = sorted(partes,key=[2,1,3].index)
        k = 0
        if partes[0]==1 and (w==2 or A.get(local(-1,2))==2):
            recuento["dos unos" if w==2 else "cambio largo"]+=1
            assert partes[:2]==[1,1]
            marcas.update({local(0,0),local(1,2)})
            k=2
            partes=partes[2:]
        for c in partes:
            k+=c
            marcas.add(local(k-1,2))
        assert k==w
    g[i]+=3
    B = verificar(g,marcas,libre)
    assert all(B[q]==e for q,e in A.items())
    assert Counter(B.values())==suma
    recuento["inserciones"]+=1
    return B

def ensayar_inserciones():
    rng = Random(1702)
    def partes(w):
        p=[]
        while w:
            a=rng.randint(1,min(w,3))
            p.append(a)
            w-=a
        return p
    for _ in range(230):
        g = [rng.randrange(1,9) for _ in range(rng.randrange(2,7))]
        A = verificar(g,set(celdas(g)))
        for j in range(9):
            i=rng.randrange(len(g))
            if j==3:
                g.insert(i,0)
            A = agregar(g,A,i,[partes(w) for w in g])

def particiones(n,m):
    if not n:
        yield []
    for a in range(1,min(n,m)+1):
        for p in particiones(n-a,a):
            yield [a]+p

def llenar():
    casos=0
    for n in range(1,22):
        for g in particiones(n,n):
            pares = {(0,0)}
            for w in g:
                pares={(a+x,b+y) for a,b in pares for x in range(w//2+1) for y in range((w-2*x)//3+1)}
            o=sum(w%2 for w in g)
            f=[w//3 for w in g]
            delta=[int(w%2 and w>=3) for w in g]
            p=sum(delta)
            T=sum(d+2*((r-d)//2) for d,r in zip(delta,f))
            for t in range(n//3+1):
                for b in range((n-3*t)//2+1):
                    m=n-3*t-2*b
                    prueba=t<=sum(f) and m>=max(o-t,o-p+(t-p)%2,o-p+t-T)
                    assert prueba==((b,t) in pares)
                    casos+=1
    print("repartos",casos)

def base(rayos,largas,t,trasponer,vacio=False):
    g = [sum(r) for r in rayos]
    G = sum(g)
    assert G-max(g)>=85
    (al,be,ga,M,S),objetivo_hist = objetivo(rayos,largas)
    ind = list(range(len(g)))
    if trasponer:
        ind.reverse()
    prescrito=0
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
    if k==1 and trasponer:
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
    objetivos = [(0,y) for y in range(G-3*t if vacio else 0,G if vacio else 3*t,3) if y<alturas[0] or trasponer]
    guarda = set() if trasponer else set(objetivos)
    extra=0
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
        sueltas = 0
        while y<a[j]:
            if y+1==a[j] or (i,y+1) in guarda:
                pieza(i,y,1,1)
                sueltas+=1
                y+=1
            else:
                domino.append((i,y,1,2))
                y+=2
        extra+=sueltas-sueltas%2
        assert y==a[j]
    assert not cuadrados
    assert len(domino)==M+be+(S-k//2-extra)//2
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
    if trasponer:
        edades={(j,i):a for (i,j),a in edades.items()}
    assert all(edades[p]>0 for p in objetivos)
    return edades,extra


def casos():
    for a,b in ((29,29),(29,30),(30,30),(31,33),(31,34),(34,34)):
        rayos=[[1],[1]*a+[2]*a,[1]*b+[2]*b]
        enlaces=[((1,i),(2,b+i)) for i in range(a)]
        enlaces.extend(((1,a+i),(2,i)) for i in range(a))
        yield rayos,[],enlaces,False
    for a in (85,86):
        yield [[1],[1]+[2]*a,[1]*86],[],[((1,i+1),(2,i)) for i in range(a)],False
    r,t=tres_unitarios()
    r=[list(row) for row in r]
    r[0],r[1]=r[1],r[0]
    t=[[(1-j if j<2 else j,p) for j,p in c] for c in t]
    l=t.pop(42)
    yield r,t,[(l[0],l[1])],True

def ensayar_geometrias():
    for r,t,e,traspuesta in casos():
        g=list(map(sum,r))
        A,extra = base(r,t,len(e),traspuesta)
        assert g[0]==1
        marca={(x+3,y) for (x,y),v in A.items() if not v}
        usados=set()
        for x,y in e:
            assert x not in usados and y not in usados
            usados.update([x,y])
            t.append([(0,1),x,y])
        partes=[3]*len(e)+[v for j in range(1,len(r)) for l,v in enumerate(r[j]) if (j,l) not in usados]
        z=0
        for w in partes:
            z+=w
            marca.add((2,z-1))
        g[0]+=3
        r[0].append(3)
        B=verificar(g,marca,True)
        assert all(B[x+3,y]==a for (x,y),a in A.items())
        assert Counter(B.values())==objetivo(r,t)[1]
        # Dos triples ordinarios en rayos diferentes tras el primero.
        for i in (2,1):
            B=agregar(g,B,i,r,True)
            r[i].append(3)
            assert Counter(B.values())==objetivo(r,t)[1]
        print("orden",int(traspuesta),"alturas tres",len(e),"sueltas extra",extra,"celdas",len(B))


def vacios():
    for r in ([[1] for _ in range(86)], [[1]*89,[2]*45]):
        if len(r)>2:
            grupos = [[(3*k+i,0) for i in range(3)] for k in range(28)]
            inicial=grupos
        else:
            grupos = [[(0,k),(1,k)] for k in range(45)]
            inicial=[]
        g=list(map(sum,r))
        H=sum(g)
        t=len(grupos)
        A,_=base(r,inicial,t,False,True)
        usados=set(sum(grupos,[]))
        alturas=[a for i,w in enumerate(r) for j,a in enumerate(w) if (i,j) not in usados]+[3]*t
        marcas={(x+3,y) for (x,y),a in A.items() if not a}
        z=0
        for a in alturas:
            z+=a
            marcas.add((2,z-1))
        assert z==H and H%3
        g.insert(0,3)
        r.insert(0,[3])
        largas=[[(0,0)]+[(i+1,j) for i,j in c] for c in grupos]
        B=verificar(g,marcas,True)
        assert all(B[x+3,y]==a for (x,y),a in A.items())
        assert Counter(B.values())==objetivo(r,largas)[1]
        B=agregar(g,B,1,r,True)
        r[1].append(3)
        assert Counter(B.values())==objetivo(r,largas)[1]
        print("primer rayo nuevo",H,"treses arriba",t,"celdas",len(B))

if __name__=="__main__":
    llenar()
    ensayar_inserciones()
    ensayar_geometrias()
    vacios()
    print(sorted(recuento.items()))
