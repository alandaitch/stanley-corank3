"""Control de El rayo de una unidad residual. Ejecutar con aserciones activas."""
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
    'AI':(1,['210','321','0432','1321','2432']),
    'BI':(2,['210','321','432','321','00432','11321','22432']),
    'IV':(2,['210','321','00432','11321','22432']),
    'III':(2,['210','210','321','432','10432','21321','32432'])
}
recuento=Counter()

def divide(X,A,exigir):
    for t in range(min(A.count(3),X//3)+1):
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
        etapa=[]
        for j,R in enumerate(orden_i):
            A=list(R)
            def unos(B):return B['v'] and B['v'][0]==1 and not B['cl']
            vacios=[B for B in prev if unos(B)] if j==0 else []
            desplazar=bool(vacios and (prev[0]['X']+2)%3==0)
            cambio=None
            if vacios and 3 in A and prev[0]['Y']>=3:
                cambio=vacios[-1];recuento['entre rayos']+=1
            if j and X%3==1 and Y%3==2 and sum(A)==3*len(A) and unos(etapa[-1]) and Y>=3:
                cambio=etapa[-1];recuento['mismo rayo']+=1
            if cambio:
                assert len(cambio['v'])>=3 and sum(cambio['v'])==len(cambio['v'])
                cambio['v'][:3]=[3]
                A.remove(3);A.extend([1]*3)
            r=divide(X,A,desplazar)
            inicio=[];cl='';e=0
            if r:
                H,V=r
                if desplazar:inicio=[H.pop()]
            elif desplazar:
                assert Y==0 and all(x==3 for x in A)
                inicio=[-1]
                H=A[1:]+[-2];V=[]
                e=1;recuento['horizontal']+=1
            elif (Y<=6 and g[i]==1) or len(orden_i)-j>=2 or (etapa and etapa[-1]['e']):
                assert not vacios
                e=1;s=Y%3
                corta=[x for x in A if x<3]
                H=[3]*((X-sum(corta)-(3-s))//3)+corta+[s-3]
                V=[3]*(Y//3)
                V.insert(0 if s==2 else 1 if j else len(V),-s)
                recuento['compensadas '+str((X%3,Y%3))]+=1
                recuento['Y='+str(Y)]+=1
                recuento['primera' if not j else 'repetida']+=1
                assert sum(map(abs,H))==X and sum(map(abs,V))==Y
                assert H.count(3)+V.count(3)+1==A.count(3)
            else:
                assert 0<X and Y>=5 and not vacios
                cl='A' if X%3==1 and Y%3==2 else 'B'
                a=patrones[cl][0]
                inicio=[2]*A.count(2)
                H=[3]*((X-a-sum(inicio))//3)
                V=[3]*((Y-6+a-A.count(1))//3)+[1]*A.count(1)
                assert len(H)+V.count(3)+2==A.count(3)
            etapa.append(dict(i=i,X=X,Y=Y,P=P,h=inicio+[3]*P+H,v=V,cl=cl,e=e))
        P+=len(etapa);prev=etapa;orden+=etapa
    return orden

def base(g,al,be,ga,M,S,plan,puros):
    # Parejas de altura impar y una sola zona separada.
    e=sum(B['e'] for B in plan)
    al+=e;M-=6*e
    assert M>=0
    G=sum(g);b=[]
    ini=sum(g[:-2]);uno=g[-2]==1
    for i,v in enumerate(g[:-2]):b.extend([sum(g[i+1:])]*(v//2))
    fr=range(len(b));f=[];faltan=al
    for j in fr:
        cap=max(0,(b[j+2]-3)//4) if j+2<len(b) else 0
        f.append(min(cap,faltan,max(al//2,1)));faltan-=f[-1]
    assert not faltan
    ell=[4*f[0]]+[4*i for i in f[:-1]]
    if al==1:ell[1]=2
    n=[0]*len(b);faltan=be
    # Priorizar la primera plaza de cada pareja de altura impar.
    top=[max(0,(b[j+1]-ell[j])//3) if j+1<len(b) else 0 for j in fr]
    for j in fr:
        n[j]=min(1,top[j],faltan);faltan-=n[j]
    for j in fr:
        t=min(top[j]-n[j],faltan);n[j]+=t;faltan-=t
    assert not faltan
    inicial={}
    porx={}
    for paso in plan:porx.setdefault(paso['X'],paso)
    for x,B in porx.items():
        if x<ini:inicial[x//2]=B
    if uno and ini in porx:
        B=porx[ini]
        if B['cl']=='A':B['cl']='AI'
        if B['cl']=='B':
            B['cl']='BI';assert B['v'].pop(0)==3
    for j in inicial:
        if f[j]==0:ell[j]=0
    L=G-1;N=sum(B['cl']=='A' and not n[j] and not f[j] for j,B in inicial.items())
    if N+e:assert 2*M+S+2*be>=L+4*N
    q=sum(v//2 for v in b)
    if 3*al+2*be+ga+N>q:recuento['ganancia necesaria']+=1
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
    for X,B in porx.items():
        P=B['P'];pos=-3*P
        def pide(x):
            if x>=ant:
                assert x<X
                pedidos.add((x,0))
        for w in B['h']:
            if w==3:pide(pos)
            pos+=abs(w)
        if B['cl'] in ('A','B'):pide(pos)
        ant=X
    if puros and 0 not in porx:
        for k in range(puros):pedidos.add((0,3*k))
    for x,y in list(pedidos):
        if y==0 and x%2 and (x-1,0) in dom:
            assert (x-1,1) in dom
            vertical.add(x-1);dom.difference_update({(x-1,0),(x-1,1)})
            recuento['rotaciones']+=1
            if (x-1)//2 in inicial:
                B=inicial[(x-1)//2]
                if B['cl']=='II':
                    B['cl']='IV' if B['Y']==5 else 'III'
                    assert B['v'].pop(0)==(1 if B['Y']==5 else 3)
    for x,B in porx.items():
        cl=B['cl']
        if cl=='AI':pedidos.update([(x,0),(x,2)])
        if cl=='BI':pedidos.update([(x,0),(x,2),(x,4)])
        if cl=='I':pedidos.add((x,2))
        if cl=='IV':pedidos.update([(x,0),(x+1,0),(x,2)])
        if cl=='II':pedidos.update([(x,0),(x,1)])
        if cl=='III':pedidos.update([(x,0),(x+1,0),(x,2),(x,3)])
        y=0 if not cl else len(patrones[cl][1])
        for d in B['v']:
            if d==3:pedidos.add((x,y))
            y+=abs(d)
        assert y==B['Y']
    fichas=[(x,y,2,1) for x,y in dom]+[(x+i,0,1,2) for x in vertical for i in (0,1)]
    # La columna sin pareja o la franja de altura uno.
    N=sum(g[-2:])-1
    def sitio(k):return (ini,k) if uno else (ini+k,0)
    def agregar(k):fichas.append((*sitio(k),1 if uno else 2,2 if uno else 1))
    usados=set()
    for k in range(N):
        if sitio(k) in pedidos:
            assert k not in usados and k+1<N
            usados.update([k,k+1]);agregar(k)
    sueltas=0
    for k in range(N):
        if k in usados:continue
        if k+1<N and k+1 not in usados:
            usados.update([k,k+1]);agregar(k)
        else:
            rect(*sitio(k),1,1);sueltas+=1
    recuento['sueltas I' if uno else 'sueltas II']+=sueltas
    assert sueltas<=S and sueltas%2==0
    assert len(fichas)==M+be+(S-sueltas)//2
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
        if w<0:
            for i in range(-w):
                d[u+i,0],d[u+i,1],d[u+i,2]=1,0,-w-1-i
            u-=w;continue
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
        if h==-2:
            for i in range(3):d[x+i,v],d[x+i,v+1]=1,0
            v+=2;continue
        if h==-1:
            d[x,v],d[x+1,v],d[x+2,v]=1,0,0
            v+=1;continue
        for i in range(3):
            for j in range(h):d[x+i,v+j]=h+1-i-j
        v+=h
    assert v==y
    return d

def control(R,L):
    t=[r.count(3) for r in R]
    baseR=[[v for v in r if v<3] for r in R]
    G=[sum(r) for r in baseR]
    assert sum(G)-max(G)>=85 and sum(m%2 for m in G)==1 and 1 in G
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
    gg=[v for v in G if v]
    puros=partes(len(gg),0,0).count(3) if len(gg)<len(G) else 0
    A=base(gg,*residual,plan,puros)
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

def saturada(X,Y,b,final=False):
    # Rayo de masa uno con b triples, con sus partes de tamaño tres
    # mediante traslaciones. Orden II si se indica final.
    i=X//2;n=i+2
    rng=Random(100*X+Y)
    g=[2]*i+[1,Y]
    R=[[1]*v+[3]*(b if j==i else int(j<i or Y<=6)) for j,v in enumerate(g)]
    L=[];pares=set()
    def insertar(puntos):
        usados=set(combinations(sorted(puntos),2))
        if len({k for k,a in puntos})<len(puntos) or pares&usados:return False
        pares.update(usados);L.append(puntos)
        return True
    exterior=[(k,a) for k in range(n) if k!=i for a in range(g[k])]
    if len(exterior)%3==1:exterior.pop()
    if len(exterior)%3==2:exterior.append(None)
    m=len(exterior)//3
    for t in range(b):
        for z in range(m):
            grupo=[exterior[a*m+(z+(t+2)*a)%m] for a in range(3)]
            assert insertar([(i,1+t)]+[p for p in grupo if p is not None])
    for j in list(range(i))+([n-1] if Y<=6 and not final else []):
        for _ in range(1000):
            if insertar([(j,g[j])]+[(k,0) for k in rng.sample(range(n-2),3)]):break
        else:raise AssertionError
    if final:
        R[-1],R[-2]=R[-2],R[-1]
        L=[[(k if k<i else 2*i+1-k,a) for k,a in l] for l in L]
    return R,L

def distintos():
    # Hay dobles y dos unitarios juntos. Muchos 122.
    R=[[1,1,3]]+[[2] for _ in range(42)]+[[1,3],[2]*4]
    L=[[(0,j),(1+2*i,0),(2+2*i,0)] for i in range(21) for j in [i%2]]
    return R,L

def puros(X):
    R=[[1,1] for j in range(X//2)]+[[1,3],[1]*10+[3],[3,3]]
    L=[[(len(R)-1,0),(0,0),(1,0),(2,0)]]
    return R,L

if __name__=='__main__':
    for X in (92,94):
        for Y in (2,4,8,10,14,16):
            print('I',X,Y,*[control(*saturada(X,Y,t)) for t in (1,2,5,12)])
    for X,Y in [(94,2),(92,4),(90,6)]:
        print('II',X,Y,control(*saturada(X,Y,1,True)))
    print('Con dobles',control(*distintos()))
    print('Con puros',control(*puros(92)))
    print('Usos',sorted(recuento.items()))
