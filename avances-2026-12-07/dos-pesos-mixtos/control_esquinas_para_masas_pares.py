"""Control auxiliar de Esquinas. Ejecutar con aserciones activas."""
from collections import Counter
from itertools import combinations
from random import Random

from control_tiras_de_cuatro_filas import objetivo

# Filas desde arriba. La porción de los dominós se comprueba por separado.
patrones={
    'A':(1,['210','321','2102','3213','4324']),
    'B':(2,['210','21021','32132','43243']),
    'I':(1,['210','321','0432','1321','2432']),
    'II':(2,['210','10321','21432','32432']),
    'III':(2,['210','210','321','432','10432','21321','32432'])
}
recuento=Counter()

def revisar_reparto():
    cuenta=fallos=0
    for T in range(2,109,2):
        for a in range(T//3+1):
            for b in range((T-3*a)//2+1):
                c=T-3*a-2*b
                cubre=1
                for w in [3]*a+[2]*b+[1]*c:
                    cubre|=cubre<<w
                for X in range(0,T+1,2):
                    Y=T-X;una=tuple([2]*b+[1]*c)
                    defecto=(X%3,Y%3,una) in ((1,2,()),(2,1,()),(1,1,(2,)),(2,2,(1,)))
                    assert defecto==(not(cubre>>X&1))
                    cuenta+=1;fallos+=defecto
    print('Repartos',cuenta,'requieren esquina',fallos)

def divide(X,A,exigir):
    for t in range(min(A.count(3),X//3),-1,-1):
        for d in range(min(A.count(2),(X-3*t)//2),-1,-1):
            z=X-3*t-2*d
            if z<=A.count(1) and (not exigir or z+d):
                H=[3]*t+[2]*d+[1]*z
                V=[3]*(A.count(3)-t)+[2]*(A.count(2)-d)+[1]*(A.count(1)-z)
                return H,V
    return None

def cambios(g,pasos):
    P=0;orden=[];prev=[]
    for i,F in enumerate(pasos):
        if not F:continue
        X=sum(g[:i]);Y=sum(g[i+1:])
        assert all(sum(R)==X+Y for R in F)
        orden_i=sorted(F,key=lambda A:(divide(X,A,False) is None,3 not in A))
        assert sum(divide(X,A,False) is None for A in F)<=1
        etapa=[]
        for j,R in enumerate(orden_i):
            A=list(R)
            def unos(B):return B['v'] and B['v'][0]==1 and not B['cl']
            vacios=[B for B in prev if unos(B)] if j==0 else []
            desplazar=bool(vacios and (prev[0]['X']+2)%3==0)
            cambio=None
            if vacios and 3 in A:
                cambio=vacios[-1];recuento['entre rayos']+=1
            if j and X%3==1 and Y%3==2 and sum(A)==3*len(A) and unos(etapa[-1]):
                cambio=etapa[-1];recuento['mismo rayo']+=1
            if cambio:
                assert len(cambio['v'])>=3 and sum(cambio['v'])==len(cambio['v'])
                cambio['v'][:3]=[3]
                A.remove(3);A.extend([1]*3)
            r=divide(X,A,desplazar)
            inicio=[];cl=''
            if r:
                H,V=r
                if desplazar:inicio=[H.pop()]
            else:
                assert 0<X and Y>=8 and not vacios
                cl='A' if X%3==1 and Y%3==2 else 'B'
                a=patrones[cl][0]
                recuento['residuos '+str((X%3,Y%3))]+=1
                inicio=[2]*A.count(2)
                H=[3]*((X-a-sum(inicio))//3)
                V=[3]*((Y-6+a-A.count(1))//3)+[1]*A.count(1)
                assert len(H)+V.count(3)+2==A.count(3)
            etapa.append(dict(i=i,X=X,Y=Y,P=P,h=inicio+[3]*P+H,v=V,cl=cl))
        P+=len(etapa);prev=etapa;orden+=etapa
    return orden

def base(g,al,be,ga,M,S,plan):
    # Retoma el reparto de TC para masas todas pares.
    G=sum(g);b=[]
    for i,v in enumerate(g):b.extend([sum(g[i+1:])]*(v//2))
    fr=range(len(b));f=[];faltan=al
    for j in fr:
        cap=max(0,(b[j+2]-3)//4) if j+2<len(b) else 0
        f.append(min(cap,faltan,max(al//2,1)));faltan-=f[-1]
    assert not faltan
    ell=[4*f[0]]+[4*i for i in f[:-1]]
    if al==1:ell[1]=2
    n=[];faltan=be
    for j in fr:
        cap=max(0,(b[j+1]-ell[j])//3) if j+1<len(b) else 0
        n.append(min(cap,faltan));faltan-=n[-1]
    assert not faltan
    inicial={}
    for paso in plan:inicial.setdefault(paso['X']//2,paso)
    for j in inicial:
        if f[j]==0:ell[j]=0
    # Colocación de cuadrados y rectángulos antes de los dominós.
    A={};pedidos=set();dom=set();vertical=set()
    def rect(x,y,w,h):
        for i in range(w):
            for z in range(h):
                assert (x+i,y+z) not in A
                A[x+i,y+z]=w+h-2-i-z
    cuadrados=ga+al-sum(ell)//2+2*al
    for j in fr:
        x=2*j
        for y in range(0,4*f[j],4):rect(x,y,2,4)
        for y in range(4*f[j],ell[j],2):rect(x,y,2,2)
        for y in range(ell[j],ell[j]+3*n[j],3):
            rect(x,y,2,3)
            if j+1 not in inicial:pedidos.add((x+2,y))
        y=ell[j]+3*n[j]
        if j in inicial and inicial[j]['cl']=='A' and not y:
            inicial[j]['cl']='I'
            vertical.add(x)
            pedidos.update([(x,0),(x+1,0)])
            y+=2
        while y+2<=b[j] and cuadrados:
            rect(x,y,2,2);y+=2;cuadrados-=1
        if j in inicial and inicial[j]['cl']=='B' and not y:
            inicial[j]['cl']='II'
        while y<b[j]:
            dom.add((x,y));y+=1
    assert cuadrados==0
    # Peticiones sobre la base después del último rayo mixto.
    ant=0
    for j,B in inicial.items():
        X=B['X'];P=B['P'];pos=-3*P
        def pide(x):
            if x>=ant:
                assert x<X
                pedidos.add((x,0))
        for w in B['h']:
            if w==3:pide(pos)
            pos+=w
        if B['cl'] in ('A','B'):pide(pos)
        ant=X
    for x,y in list(pedidos):
        if y==0 and x%2 and (x-1,0) in dom:
            assert (x-1,1) in dom
            vertical.add(x-1);dom.difference_update({(x-1,0),(x-1,1)})
            recuento['rotaciones']+=1
            if (x-1)//2 in inicial:
                B=inicial[(x-1)//2]
                if B['cl']=='II':
                    B['cl']='III'
                    assert B['v'].pop(0)==3
    for j,B in inicial.items():
        x=2*j;cl=B['cl']
        if cl=='I':pedidos.add((x,2))
        if cl=='II':pedidos.update([(x,0),(x,1)])
        if cl=='III':pedidos.update([(x,0),(x+1,0),(x,2),(x,3)])
        y=0 if not cl else len(patrones[cl][1])
        for d in B['v']:
            if d==3:pedidos.add((x,y))
            y+=d
        assert y==B['Y']
    fichas=[(x,y,2,1) for x,y in dom]+[(x+i,0,1,2) for x in vertical for i in (0,1)]
    assert len(fichas)==M+be+S//2
    assert sum((x,y) in pedidos for x,y,w,h in fichas)<=M+be
    fichas.sort(key=lambda f:(f[:2] not in pedidos,f))
    for j,(x,y,w,h) in enumerate(fichas):
        if j<M+be:rect(x,y,w,h)
        else:
            rect(x,y,1,1)
            rect(x+w-1,y+h-1,1,1)
    assert all(A[p]>0 for p in pedidos)
    return A

def aplicar(A,B):
    x=B['X']+3*B['P'];y=B['Y']
    d={(a,b+3) if a<x else (a+3,b):c for (a,b),c in A.items()}
    u=0
    for w in B['h']:
        for i in range(w):
            for j in range(3):d[u+i,j]=w+1-i-j
        u+=w
    v=0
    if B['cl']:
        cl=B['cl'];recuento[cl]+=1
        a,p=patrones[cl]
        assert u==x-a
        for v,f in enumerate(reversed(p)):
            for j,c in enumerate(reversed(f)):d[x+2-j,v]=int(c)
        v+=1
    else:assert u==x
    for h in B['v']:
        for i in range(3):
            for j in range(h):d[x+i,v+j]=h+1-i-j
        v+=h
    assert v==y
    return d

def control(R,L):
    t=[r.count(3) for r in R]
    baseR=[[v for v in r if v<3] for r in R]
    G=[sum(r) for r in baseR]
    assert sum(G)-max(G)>=85 and all(m%2==0 for m in G)
    assert all(G[i] or not any(G[i+1:]) for i in range(len(G)))
    baseL=[]
    for l in L:
        s=[(i,j) for i,j in l if R[i][j]!=3]
        if len(s)>2:baseL.append(s)
    def partes(i,j,prev):
        c=Counter(a for k,r in enumerate(baseR) if k!=i for a in r)
        for l in L:
            if (i,j) in l:
                v=[R[k][a] for k,a in l if k!=i]
                c.subtract(v);c[sum(v)]+=1
        assert min(c.values())>=0
        return list(c.elements())+[3]*prev
    residual,_=objetivo(baseR,baseL)
    _,meta=objetivo(R,L)
    cambiosR=[[partes(i,len(baseR[i])+j,0) for j in range(t[i])] if G[i] else []
             for i in range(len(R))]
    plan=cambios(G,cambiosR)
    A=base(G,*residual,plan)
    for B in plan:A=aplicar(A,B)
    g=[G[i]+3*t[i] for i in range(len(R)) if G[i]]
    for i in range(len(g),len(R)):
        for j in range(t[i]):
            p=sorted(partes(i,j,sum(t[:i])),reverse=True)
            A={(x+3,y):v for (x,y),v in A.items()}
            y=0
            for h in p:
                for a in range(3):
                    for v in range(h):A[a,y+v]=h+1-a-v
                y+=h
            assert y==sum(g)
        g=[3*t[i]]+g
    assert Counter(A.values())==meta
    x=0
    for i,u in enumerate(g):
        for z in range(x,x+u):
            h=sum(g[i+1:])
            assert (z,h) not in A
            for y in range(h):
                v=A[z,y]
                assert not v or v==1+min(A.get((z+1,y),7),A.get((z,y+1),7)),(z,y,v)
        x+=u
    return len(A)

def activas(r,s,modo):
    # Todas las partes posibles son treses en la segunda posición, salvo el resto.
    x=4 if r==1 else 2
    y=100 if s==1 else 104
    g=[x,4]+[2]*(y//2)
    R=[[1]*w+[3]*(i<2 or (i==2 and modo==1)) for i,w in enumerate(g)]
    if modo==3:R[1].append(3)
    if modo==4:R[0].append(3)
    if modo==5:R.extend([[3,3],[3]])
    n=len(g)
    libres={i:list(range(w)) for i,w in enumerate(g) if i!=1}
    L=[];usados=set()
    def guardar(ln):
        L.append(ln)
        usados.update(combinations(sorted(ln),2))
    for c in [(x+y)%3]+[3]*((x+y)//3):
        if not c:continue
        ids=sorted(libres,key=lambda i:-len(libres[i]))[:c]
        a=[(k,libres[k].pop()) for k in ids]
        if c>=2:guardar(a+[(1,g[1])])
    generador=Random(13)
    def agregar(pesos,k):
        for _ in range(5000):
            indices=generador.sample(range(n),k)
            if any(i in indices for i,j in pesos):continue
            a=pesos+[(p,0) for p in indices]
            if all(c not in usados for c in combinations(sorted(a),2)):
                guardar(a);return
        raise AssertionError
    agregar([(0,g[0])],3)
    if modo==1:
        for _ in range(3):agregar([(2,g[2])],3)
    if modo==2:
        for _ in range(5):agregar([],6)
    return R,L

def aleatoria(rng):
    R=[]
    for i in range(12):
        r=[rng.randint(1,2) for _ in range(rng.randint(5,10))]
        if sum(r)%2:r.append(1)
        while sum(r)<8:r.append(2)
        R.append(r+[3]*rng.randrange(1,3))
    L=[];pares=set()
    for i in range(450):
        ids=rng.sample(range(len(R)),rng.randint(3,5))
        a=sorted((i,rng.randrange(len(R[i]))) for i in ids)
        if sum(R[i][j] for i,j in a)>6:continue
        p=set(combinations(a,2))
        if p&pares:continue
        pares.update(p);L.append(a)
    for i,r in enumerate(R):
        if any(sum(R[a][b] for a,b in ln)==6 and any(a==i and R[a][b]==3 for a,b in ln) for ln in L):continue
        for _ in range(500):
            j,k=rng.sample([z for z in range(len(R)) if z!=i],2)
            if 1 not in R[j] or 2 not in R[k]:continue
            A=[(i,len(r)-1),(j,R[j].index(1)),(k,R[k].index(2))]
            p=set(combinations(sorted(A),2))
            if p&pares:continue
            pares.update(p);L.append(A);break
        else:raise AssertionError
    return R,L

if __name__=='__main__':
    revisar_reparto()
    rng=Random(31)
    for r in (1,2):
        for s in (1,2):
            print('Residuos',r,s,'áreas',*[control(*activas(r,s,j)) for j in range(6)])
    n=30
    print('Aleatorias',n,'área conjunta',sum(control(*aleatoria(rng)) for _ in range(n)))
    print('Usos',sorted(recuento.items()))
    assert set(patrones)<=set(recuento)
