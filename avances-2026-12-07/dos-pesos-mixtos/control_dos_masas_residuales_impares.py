"""Control de Dos masas residuales impares. Ejecutar con aserciones activas."""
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
            elif (Y<8 and not Y%2) or len(orden_i)-j>=2 or (etapa and etapa[-1]['e']):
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
    # Parejas enteras y columnas aisladas.
    e=sum(B['e'] for B in plan)
    al+=e;M-=6*e
    assert M>=0
    G=sum(g);b=[];xx=[];sol={}
    iR,iD=[i for i,v in enumerate(g) if v%2]
    final=iD==len(g)-1
    recuento['final' if final else 'interior']+=1
    assert iD==iR+1
    assert final or (g[iR]==1 and g[iD] in (1,3) and sum(g[iD+1:])>=8)
    for i,v in enumerate(g[:-1]):
        y=sum(g[i+1:]);x=sum(g[:i])
        xx.extend(range(x,x+v-1,2));b.extend([y]*(v//2))
        if v%2:sol[x+v-1]=y
    idx={x:j for j,x in enumerate(xx)}
    tr=len(b) if final else sum(g[:iR])//2
    assert tr>=5 and b[4]>=76
    L=sum(sol.values())+2*sum(t%2 for t in b)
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
    for paso in plan:porx.setdefault(paso['X'],paso)
    for x,B in porx.items():
        if x in idx:inicial[idx[x]]=B
        elif x in sol:
            if B['cl']=='A':B['cl']='AI'
            if B['cl']=='B':
                B['cl']='BI' if B['Y']>=7 else 'IV'
                assert B['v'].pop(0)==(3 if B['Y']>=7 else 1)
    N0=sum(B['cl']=='A' for B in inicial.values())
    q=sum(v//2 for v in b)
    gan=max(0,3*al+2*be+ga+N0-q)
    top=[max(0,(b[j+1]-ell[j])//3) if j+1<tr else 0 for j in fr]
    assert 2*gan<=be and 4*sum(c//2 for c in top)>=G
    recuento['plazas necesarias']+=gan
    for j in fr:
        a=min(top[j]//2,gan);gan-=a
        n[j]=2*a;faltan-=n[j]
    assert not gan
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
        if y==0 and (x-1,0) in dom:
            assert (x-1,1) in dom
            vertical.add(x-1);dom.difference_update({(x-1,0),(x-1,1)})
            recuento['rotaciones']+=1
            if idx[x-1] in inicial:
                B=inicial[idx[x-1]]
                if B['cl']=='II':
                    B['cl']='IV' if B['Y']==5 else 'III'
                    assert B['v'].pop(0)==(1 if B['Y']==5 else 3)
    for x,B in porx.items():
        cl=B['cl']
        if cl=='AI':pedidos.update([(x,0),(x,2)])
        if cl=='BI':pedidos.update([(x,0),(x,2),(x,4)])
        if cl=='I':pedidos.add((x,2))
        if cl=='IV':pedidos.update([(x,0),(x,2)])
        if cl=='II':pedidos.update([(x,0),(x,1)])
        if cl=='III':pedidos.update([(x,0),(x+1,0),(x,2),(x,3)])
        y=0 if not cl else len(patrones[cl][1])
        for d in B['v']:
            if d==3:pedidos.add((x,y))
            y+=abs(d)
        assert y==B['Y']
    fichas=[(x,y,2,1) for x,y in dom]+[(x+i,0,1,2) for x in vertical for i in (0,1)]
    sueltas=0
    for x,h in sol.items():
        ocupado=set()
        for y in range(h):
            if (x,y) in pedidos:
                assert y not in ocupado and y+1<h
                fichas.append((x,y,1,2))
                ocupado.update((y,y+1))
        for y in range(h):
            if y in ocupado:continue
            if y+1<h and y+1 not in ocupado:
                fichas.append((x,y,1,2));ocupado.update((y,y+1))
            else:
                rect(x,y,1,1);sueltas+=1
    recuento['sueltas']+=sueltas
    assert sueltas<=S and sueltas%2==1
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
    assert sum(G)-max(G)>=85 and sum(m%2 for m in G)==2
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


def lleno(X,b,g,cola,veces):
    # R seguido de D, con dos listas extremas sobre los unitarios
    # de los rayos exteriores. Solo R y D tienen triples.
    masas=[2]*(X//2)+[g,b]+([cola] if cola else [])
    i=X//2
    R=[[1]*v+[3]*(veces if j in [i,i+1] else 0) for j,v in enumerate(masas)]
    L=[];pares=set();rng=Random(7112)
    for s in range(2):
        z=i+s
        U=[(j,k) for j,v in enumerate(masas) for k in range(v)
             if j not in (i,i+1)]
        U.extend((i+1-s,k) for k in range(masas[i+1-s]))
        for t in range(veces):
            for it in range(3000):
                Z=U.copy();rng.shuffle(Z)
                nuevos=[]
                while Z:
                    grupo=[Z.pop()]
                    while Z and len(grupo)<3:
                        a=next((j for j,x in enumerate(Z) if
                            all(x[0]!=y[0] and tuple(sorted((x,y))) not in pares for y in grupo)),None)
                        if a is None:break
                        grupo.append(Z.pop(a))
                    if len(grupo)<3 and Z:break
                    nuevos.append(grupo)
                if not Z:break
            else:raise AssertionError
            for grupo in nuevos:
                pares.update(combinations(sorted(grupo),2))
                if len(grupo)>=2:L.append([(z,masas[z]+t)]+grupo)
    return R,L

def extremo(a,c):
    # Una recta 1122, y el resto de las mixtas son casi todas 122.
    R=[[2]*a,[1,3],[1,3],[2]*c]
    L=[[(0,0),(1,0),(2,0),(3,0)]]
    usados=set()
    for h in range(2):
        if a==c:
            omitida=1+h
            shift=1+h
            A=[i for i in range(1,a) if i!=omitida]
            C=[i for i in range(1,c) if i!=omitida]
        else:
            omitida=1+h
            shift=1+h
            A=[i for i in range(1,a) if i!=omitida]
            C=list(range(1,c))
        L.append([(1+h,0),(0,omitida),(2-h,1)])
        while any((x,y) in usados for x,y in zip(A,C[shift:]+C[:shift])):
            shift+=1;assert shift<len(C)
        for x,y in zip(A,C[shift:]+C[:shift]):
            usados.add((x,y))
            L.append([(1+h,0),(0,x),(3,y)])
    return R,L

if __name__=='__main__':
    total=0
    for X in (92,94):
        for g,b in [(1,5),(1,7),(1,9),(1,11),(3,3),(3,5),(3,7),(3,9),(3,11)]:
            vals=[control(*lleno(X,b,g,0,v)) for v in (1,2,4)]
            print('Final',X,g,b,*vals)
            total+=sum(vals)
        for b in (1,3):
            for Y in (8,10,14,16):
                vals=[control(*lleno(X,b,1,Y,v)) for v in (1,2,4)]
                print('Interior',X,b,Y,*vals)
                total+=sum(vals)
    for a,c in [(42,42),(43,42),(44,44),(45,44)]:
        z=control(*extremo(a,c))
        print('Dos unitarios',a,c,z)
        total+=z
    for k in (1,3):
        R=[[2]*43,[2]*42,[1,3],[1]+[2]*(k//2)+[3],[3,3]]
        z=control(R,[])
        total+=z
        print('Dos unitarios y solo triples',k,z)
    print('Celdas',total)
    print('Usos',sorted(recuento.items()))
