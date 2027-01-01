"""Control de Cruzar las parejas. Ejecutar con aserciones activas."""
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
        assert len(F)==1
        A=list(F[0]);X=sum(g[:i]);Y=sum(g[i+1:])
        assert sum(A)==X+Y
        coste=A.count(2)+3*A.count(3)
        if Y==1:assert 2*coste<=sum(g)-1
        cola=0
        if X%2 and Y>0:
            X-=1
            if X<18:assert coste<=sum(g)-5
            if 1 in A:
                cola=3;A.remove(1)
            else:
                cola=4;A.remove(2);A.append(1)
            recuento['cruce'+str(cola)]+=1
        desplazar=prev and prev['v'] and prev['v'][0]==1 and not prev['cl'] and (prev['X']+2)%3==0
        if desplazar and 3 in A and prev['Y']>=3:
            assert prev['v']==[1]*prev['Y']
            prev['v'][:3]=[3]
            A.remove(3);A.extend([1]*3)
            recuento['intercambios']+=1
        r=divide(X,A,desplazar)
        inicio=[];cl='';e=0
        if r:
            H,V=r
            if desplazar:inicio=[H.pop()]
        elif desplazar:
            assert Y==0 and all(x==3 for x in A)
            inicio=[-1];H=A[1:]+[-2];V=[]
            e=1;recuento['horizontal']+=1
        elif X>=18 or pasos[i+1]:
            e=1;s=Y%3
            corta=[x for x in A if x<3]
            H=[3]*((X-sum(corta)-(3-s))//3)+corta+[s-3]
            V=[3]*(Y//3)
            V.insert(0 if s==2 else len(V),-s)
            recuento['pago horizontal' if X>=18 else 'pago vertical']+=1
            assert sum(map(abs,H))==X and sum(map(abs,V))==Y
            if X>=18:assert prev['X']>=18
            assert H.count(3)+V.count(3)+1==A.count(3)
        else:
            assert 0<X and Y>=68 and not cola
            cl='A' if X%3==1 and Y%3==2 else 'B'
            a=patrones[cl][0]
            inicio=[2]*A.count(2)
            H=[3]*((X-a-sum(inicio))//3)
            V=[3]*((Y-6+a-A.count(1))//3)+[1]*A.count(1)
            assert len(H)+V.count(3)+2==A.count(3)
        prev=dict(i=i,X=X,Y=Y,P=P,h=inicio+[3]*P+H,v=V,cl=cl,e=e,cola=cola)
        P+=1;orden.append(prev)
    return orden

def base(g,al,be,ga,M,S,plan,puros):
    # Parejas enteras y columnas aisladas.
    e=sum(B['e'] for B in plan)
    al+=e;M-=6*e
    assert M>=0
    G=sum(g);xx=list(range(0,G-1,2))
    b=[G-x-2 for x in xx]
    idx={x:j for j,x in enumerate(xx)}
    tr=len(b);sol={x:G-x-2 for x in xx}
    assert tr>=5 and b[4]>=76
    L=len(sol)+2*sum(t%2 for t in b)
    area=sum(g[i]*sum(g[i+1:]) for i in range(len(g)))
    assert L==area-4*sum(t//2 for t in b)
    assert 2*sum(b[:tr])>=area-3*G
    fr=range(len(b));f=[];faltan=al
    for j in fr:
        cap=max(0,(b[j+2]-3)//4) if j+2<tr else 0
        f.append(min(cap,faltan,max(al//2,1)));faltan-=f[-1]
    assert not faltan
    ell=[4*f[0]]+[4*i for i in f[:-1]]
    if al==1:ell[1]=2
    n=[0]*len(b);faltan=be
    inicial={}
    porx={}
    for paso in plan:porx[paso['X']]=paso
    for x,B in porx.items():
        if x in idx:inicial[idx[x]]=B
    N0=sum(B['cl']=='A' for B in inicial.values())
    q=sum(v//2 for v in b)
    gan=max(0,3*al+2*be+ga+N0-q)
    top=[max(0,(b[j+1]-ell[j])//3) if j+1<tr else 0 for j in fr]
    assert gan==0 and L<=S
    for j in fr:
        t=min(top[j]-n[j],faltan);n[j]+=t;faltan-=t
    assert not faltan
    for j in inicial:
        if f[j]==0:ell[j]=0
    N=sum(B['cl']=='A' and not n[j] and not f[j] for j,B in inicial.items())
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
        x=xx[j]
        for y in range(0,4*f[j],4):rect(x,y,2,4)
        for y in range(4*f[j],ell[j],2):rect(x,y,2,2)
        for y in range(ell[j],ell[j]+3*n[j],3):
            rect(x,y,2,3)
            if j+1 not in inicial:pedidos.add((x+2,y))
        y=ell[j]+3*n[j]
        if j in inicial and inicial[j]['cl']=='A' and not y:
            inicial[j]['cl']='I'
            vertical.add(x)
            pedidos.add((x,0))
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
    for B in plan:
        X=B["X"]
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
        if y==0 and (x-1,0) in dom:
            assert (x-1,1) in dom
            vertical.add(x-1);dom.difference_update({(x-1,0),(x-1,1)})
            recuento['rotaciones']+=1
            if idx[x-1] in inicial:
                B=inicial[idx[x-1]]
                if B['cl']=='II':
                    B['cl']='III'
                    assert B['v'].pop(0)==3
    for x,B in porx.items():
        cl=B['cl']
        if cl=='I':pedidos.add((x,2))
        if cl=='II':pedidos.update([(x,0),(x,1)])
        if cl=='III':pedidos.update([(x,0),(x+1,0),(x,2),(x,3)])
        y=0 if not cl else len(patrones[cl][1])
        for d in B['v']:
            if d==3:pedidos.add((x,y))
            y+=abs(d)
        assert y==B['Y']
    fichas=[(x,y,2,1) for x,y in dom]+[(x+i,0,1,2) for x in vertical for i in (0,1)]
    for x,h in sol.items():rect(x,h,1,1)
    sueltas=len(sol)
    assert sueltas<=S and (S-sueltas)%2==0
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
    if B['cola']:assert A.pop((x,y))==0
    d={(a,b+3) if a<x else (a+3,b):c for (a,b),c in A.items()}
    if B['cola']:
        for t in range(4):d[x,y+t]=max(0,B['cola']-1-t)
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
    assert sum(G)-max(G)>=85 and max(G)==1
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


def base_libre(G,mixtos):
    return [[1,3] if i in mixtos else [1] for i in range(G)]

def matching(G):
    # Todos los triples sin un solo uno residual, usando el emparejamiento
    # cíclico fuera de cada punto. Debe ser impar.
    assert G%2
    R=base_libre(G,range(G))
    L=[[(i,1),((i+j)%G,0),((i-j)%G,0)] for i in range(G) for j in range(1,G//2+1)]
    return control(R,L)

def saturado(G,i,cruce,semilla):
    # Un rayo con tantos treses como permita la capacidad, incluso en D.
    assert i%2==0 or cruce
    mixtos=set(range(0,G-2,2))
    if cruce:mixtos.add(i|1)
    p=i
    R=base_libre(G,mixtos)
    E=[(j,0) for j in range(G) if j!=p]
    Random(semilla).shuffle(E)
    if i%2==1 and not (G-1)%3:E=E[:-1]
    L=[[(i,1)]+E[t:t+3] for t in range(0,len(E),3) if len(E)-t>=2]
    return control(R,L)

def pocos(G):
    R=base_libre(G,range(18,30,2))+[[3,3,3]]
    L=[]
    # Pocas inserciones, con barras y rectángulos altos residuales.
    for j in range(0,30,6):L.append([(k,0) for k in range(j,j+6)])
    for j in range(30,60,5):L.append([(k,0) for k in range(j,j+5)])
    L.append([(G,0),(61,0),(62,0),(63,0)])
    return control(R,L)

def dispersa(G):
    # Cruces sin inserción en la primera posición, rectas largas y contactos.
    rng=Random(G)
    mixtos={0,4,8,12,18,21,23,27,31,32,35,41,43,49,52,53,61,75,77,81}
    R=base_libre(G,mixtos)
    incidencias=set();L=[]
    for i in range(800):
        l=rng.choice((3,4,5,6))
        if i%3==0:
            p=rng.choice(sorted(mixtos))
            P=[(p,1)]+[(z,0) for z in rng.sample(range(G),rng.randint(2,3))]
        else:P=[(z,0) for z in rng.sample(range(G),l)]
        if len(set(x for x,y in P))<len(P):continue
        parejas=set(combinations(sorted(P),2))
        if not (parejas&incidencias):
            incidencias.update(parejas)
            L.append(P)
    return control(R,L)

if __name__=='__main__':
    total=0
    for G in range(86,92):
        valores=[]
        for i in (2,4,8,10,14,16,20,22,G-3-(G-3)%2):
            for cruce in (False,True):
                valores.append(saturado(G,i,cruce,3*i))
        for i in (21,23,25):
            valores.append(saturado(G,i,True,3*i))
        valores.append(pocos(G))
        valores.append(dispersa(G))
        if G%2:valores.append(matching(G))
        print(G,len(valores),sum(valores))
        total+=sum(valores)
    print('Celdas',total)
    print('Usos',sorted(recuento.items()))
