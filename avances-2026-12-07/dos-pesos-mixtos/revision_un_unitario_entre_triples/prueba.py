"""Control independiente por rectángulos y numeradores. Python 3."""
from collections import Counter
from itertools import combinations,product
from random import Random

tot=Counter()
rng=Random(62029)

def verificar(z):
    a={}
    for x,y,w,h in z:
        assert w*h>0
        for i,j in product(range(w),range(h)):
            assert (x+i,y+j) not in a
            a[x+i,y+j]=w-1-i+h-1-j
    for (x,y),v in a.items():
        if v:
            assert v==1+min(a.get((x+1,y),99),a.get((x,y+1),99))
    tot["pasos"]+=1
    tot["celdas"]+=len(a)
    return a

def ensayar(datos,aristas):
    R=range(len(datos))
    P=[(i,v,j) for i in R for v,n in enumerate(datos[i],1) for j in range(n)]
    def puntos(i,w):return [p for p in P if p[0]==i and p[1]==w]
    parejas={tuple(sorted(pair)) for pair in combinations(P,2) if pair[0][0]!=pair[1][0]}
    for g in aristas:
        for q in combinations(sorted(g),2): parejas.remove(q)
    lineas=[*aristas,*sorted(parejas)]
    num=Counter()
    for l in lineas:
        v=sum(p[1] for p in l)
        assert v<=6
        num[v]+=1
        num[0]+=len(l)-1
        for p in l:num[p[1]]-=1
    U=next((i for i in R if puntos(i,1)),None)
    H=next((i for i in R if puntos(i,4) or puntos(i,5)),None)
    orden=[i for i in R if puntos(i,2) and i!=U]
    long={i:len(puntos(i,2))*2+int(i==U) for i in R}
    def tipo(e):return tuple(sorted(p[1] for p in e))
    triples={p for l in aristas if tipo(l)==(1,2,3) for p in l if p[1]==3}
    dobles={p for l in aristas if tipo(l)==(1,2,2) for p in l if p[1]==2}
    t={i:sum(p in triples for p in puntos(i,3)) for i in R}
    disp={i:sum(p not in dobles for p in puntos(i,2)) for i in R}
    assert sum(t[i] for i in orden)<=sum(disp[i] for i in orden)
    if H in orden:orden.remove(H);orden.insert(0,H)
    if U!=None and long[U]==1 and any(t[i] for i in orden):
        assert len(orden)>=2
        if H==None:
            pos=next(n for n,i in enumerate(orden) if t[i]<=disp[orden[n-1]])
            orden=orden[pos+1:]+orden[:pos+1]
        assert t[orden[-1]]<=disp[orden[-2]]
    if U!=None:orden.append(U)
    z=[]
    altas=Counter();medias=Counter()
    for l in aristas:
        conf=tipo(l)
        if conf in [(1,2,2),(2,2,2)]:
            p=min((p for p in l if p[1]==2),key=lambda p:orden.index(p[0]))
            (altas if conf[0]==2 else medias)[p]+=1
    x=0
    base={}
    for n,i in enumerate(orden):
        m=sum(long[j] for j in orden[n+1:])
        for p in puntos(i,2):
            y=0
            a,b=altas[p],medias[p]
            assert b<=m%2 and 2*a+b<=m//2
            if m%2:
                if not b:base.setdefault(i,[]).append(len(z))
                z.append((x,0,2,2*b+1))
                y=2*b+1
            for h in [4]*a+[2]*(m//2-2*a-b):
                z.append((x,y,2,h))
                y+=h
            assert y==m
            x+=2
    verificar(z)
    X=0
    P0=0
    for n,i in enumerate(orden):
        Y=sum(long[j] for j in orden[n+1:])
        x=X+3*P0
        for r,p in enumerate(puntos(i,3)):
            a=[3]*P0+[2]*(X//2)
            b=[2]*(Y//2)+[1]*(Y%2)
            if Y>=3 and Y%2 and p in triples:b=[3]+[2]*((Y-3)//2)
            if i==U and not r and P0:
                if any((w+j-1)%3==0 and y+h-1==0 and w+j-1<3*P0 for w,y,j,h in z):
                    a=[2]+a[:-1]
                    tot["antepuesto"]+=1
            assert all(w+j<=x or w>=x for w,y,j,h in z)
            z=[(w,y+3,j,h) if w<x else (w+3,y,j,h) for w,y,j,h in z]
            unir={}
            if Y==1 and not r and t[i]:
                for indice in base[orden[n-1]][:t[i]]:
                    s,yy,jj,hh=z[indice]
                    assert (yy,jj,hh)==(3,2,1)
                    unir[s]=indice
                assert len(unir)==t[i]
                tot["alargados"]+=len(unir)
                if p not in triples:tot["anticipados"]+=len(unir)
            w=0
            for j in a:
                if w in unir:
                    assert j==2
                    z[unir.pop(w)]=(w,0,2,4)
                else:z.append((w,0,j,3))
                w+=j
            assert w==x and not unir
            y=0
            for j in b:
                z.append((x,y,3,j))
                y+=j
            assert y==Y
            verificar(z)
        P0+=len(puntos(i,3))
        X+=long[i]
    for i in R:
        if i in orden or not puntos(i,3):continue
        for p in puntos(i,3):
            z=[(w+3,y,j,h) for w,y,j,h in z]
            lista=[q[1] for q in P if q[0] in orden and q[1]<=3]
            if p in triples:
                lista.remove(1);lista.remove(2);lista.append(3)
            y=0
            for j in sorted(lista,reverse=True):z.append((0,y,3,j));y+=j
            verificar(z)
        orden.insert(0,i)
    if H!=None:
        if H not in orden:orden.insert(0,H)
        if orden[0]!=H:
            assert orden[-1]==H
            orden.reverse()
            z=[(y,x,h,w) for x,y,w,h in z]
            tot["traspuestas"]+=1
        for p in puntos(H,4)+puntos(H,5):
            z=[(w+p[1],y,j,h) for w,y,j,h in z]
            y=0
            for q in P:
                if q[0]==H:continue
                assert q[1]<=2
                z.append((0,y,p[1],q[1]));y+=q[1]
            verificar(z)
    a=verificar(z)
    masas=[sum(q[1] for q in P if q[0]==i) for i in orden]
    alturas=[]
    for i,m in enumerate(masas):alturas.extend([sum(masas[i+1:])]*m)
    assert sum(alturas)==len(a) and all(y<alturas[x] for x,y in a)
    for v,n in Counter(a.values()).items():
        num[v]-=n;num[v+1]+=2*n;num[v+2]-=n
    assert not any(num.values())
    tot["finales"]+=len(a)
    tot["ejemplos"]+=1

def azar(lista):
    P=[(i,w,j) for i,l in enumerate(lista) for w,n in enumerate(l,1) for j in range(n)]
    rng.shuffle(P)
    libres={tuple(sorted(e)) for e in combinations(P,2) if e[0][0]!=e[1][0]}
    aristas=[]
    for g in combinations(P,3):
        if sum(p[1] for p in g)>6:continue
        ng=set(combinations(sorted(g),2))
        if ng<=libres and rng.randrange(3)==0:
            libres-=ng
            aristas.append(g)
    ensayar(lista,aristas)

for _ in range(1200):
    m=rng.randint(2,5)
    u=rng.randrange(-1,m)
    lista=[]
    for i in range(m):
        d,t=divmod(rng.randint(1,11),4)
        lista.append((int(i==u),d,t))
    azar(lista)
for m in range(2,6):
    for n in range(1,7):
        for tau in range(3):
            lista=[(1,0,tau)]+[(0,n,n+1)]*m
            aristas=[((i,3,j+1),(i%m+1,2,j),(0,1,0)) for i in range(1,m+1) for j in range(n)]
            ensayar(lista,aristas)
for u,d,t in product(range(2),range(3),range(3)):
    azar([(u,d,t,1),(1-u,3,0),(0,2,0)])
    azar([(0,d,t,1,1),(1,0,0)])
for z in range(2,6):
    azar([(0,0,i+1) for i in range(z)])
for clave in sorted(tot):print(clave,tot[clave])
