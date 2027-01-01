"""Control independiente de Dos diagonales nuevas y una edad cuatro."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import comb

W1=(b'10',b'21')
W2=(b'210',b'321')
W3=(b'210',b'101',b'212')
def numero(p):
    return tuple(tuple(a-48 for a in fila) for fila in p)
A2,A3,A9=map(numero,(W1,W2,W3))

def trans(p):
    return tuple(tuple(reversed(f)) for f in list(zip(*p))[::-1])

def estadisticas(p):
    h,w=len(p),len(p[0])
    d=Counter()
    for y,f in enumerate(p):
        assert len(f)==w
        for x,v in enumerate(f):
            assert 0<=v<=4
            if v:
                a=p[y-1][x] if y else 9
                b=p[y][x+1] if x+1<w else 9
                assert v==1+min(a,b)
            if y==0 or x==w-1:assert v<=2
            if x==0 or y==h-1:assert v>0
            d[v]+=1
    assert d[1]==2*d[0]
    return d[4],d[3],4*d[0]+2*d[3]-w*h

def tablas():
    for p,v in [(A2,(0,0,0)),(A3,(0,1,0)),(A9,(0,0,-1))]:
        assert estadisticas(p)==estadisticas(trans(p))==v
    ruta=Path(__file__).resolve().parents[1]/'DOS_DIAGONALES_Y_EDAD_CUATRO.md'
    if not ruta.exists():ruta=ruta.parents[1]/'grafo29'/ruta.name
    texto=ruta.read_text().split('## 4.')[1].split('## 5.')[0]
    altas={6:[],7:[]};cortas={}
    for bloque in texto.split('~~~text')[1:]:
        for linea in bloque.split('~~~')[0].strip().splitlines():
            dims,*filas=linea.split()
            h,w=map(int,dims.split('x'))
            p=numero(f.encode() for f in filas)
            assert (len(p),len(p[0]))==(h,w)
            c=estadisticas(p)
            assert c==estadisticas(trans(p))
            if h==12:altas[w].append((c,p))
            else:
                assert c[:2]==(0,0) and abs(c[2])<=3
                cortas[w,h]=p;cortas[h,w]=trans(p)
    for w in altas:
        assert [c for c,p in altas[w]]==[(0,0,-4),(0,0,0),(0,0,4),(0,1,2),(1,2,0)]
    for h in range(5,10):
        for w in range(5,10):
            assert (h%2==w%2==0) or (w,h) in cortas
    return cortas,{w:[p for c,p in v] for w,v in altas.items()}
cortas,altas=tablas()

def particion(n):
    assert n>=2
    return [2]*(n//2-n%2)+[3]*(n%2)

def grupos_pequenos(prefijo=()):
    if sum(prefijo)>=6:
        n=sum(prefijo)
        xy=sum(sum(x!=y for x in particion(a) for y in particion(b))
               for a,b in combinations(prefijo,2))
        assert 3*xy<=n<=10
        return 1
    return sum(grupos_pequenos(prefijo+(j,)) for j in range(2,6))

def datos(b,t,lineas):
    pesos=[2]*b+[3]*t;n=sum(pesos);r=n-3
    L=[tuple(sorted(l)) for l in lineas]
    libres=set(combinations(range(b+t),2))
    for l in L:
        for p in combinations(l,2):libres.remove(p)
    L.extend(sorted(libres))
    numerador=Counter({0:1})
    inc=Counter()
    masas=[]
    for l in L:
        w=sum(pesos[i] for i in l)
        numerador[n-w]-=1
        inc.update(l)
        masas.append(w)
    for i in range(b+t):numerador[n-pesos[i]]+=inc[i]-1
    numerador[n]-=1-b-t+sum(len(l)-1 for l in L)
    h=[numerador[i] for i in range(n+1)]
    for _ in range(3):
        for i in range(1,n+1):h[i]+=h[i-1]
    assert not any(h[r+1:])
    return h[:r+1],masas

def control_tablero(b,t,l,mix):
    # Una recta de l dobles, y opcionalmente todos los triples en recta.
    d=b-l;lineas=[range(l)]
    if mix==-1:lineas.append(range(l,b+t))
    elif mix is not None:
        lineas.append(range(b,b+t))
        for j in range(mix):lineas.append([j,l+j%d,b+j%t])
    h,masas=datos(b,t,lineas)
    r=len(h)-1;W=r-2
    cortes=[w-5 for w in masas if w>5]
    delta=W-sum(cortes)
    assert delta==h[-4]-h[-5]>=0
    g=cortes.count(1);K=W-max(cortes)
    q=int((delta+g)%2==1 and delta+g>1)
    p=(delta+g-3*q)//2
    especiales=[2]*p+[3]*q
    lista=especiales+sorted(c for c in cortes if c>1)
    u=lista.copy();v=lista.copy()
    if delta+g==1:u[0]+=1;v[1]+=1
    assert sum(u)==sum(v)==W
    A=h[-4]+g+p+3*q
    k=h[-4]-h[-3]+p+2*q
    xi=4*h[-1]-A+2*k
    assert abs(xi)<=K+2 and k>=2*g
    X=[0];Y=[W]
    for a,c in zip(u,v):
        X.append(X[-1]+a);Y.append(Y[-1]-c)
    intervalos=[]
    j=0
    while j<len(lista) and lista[j]<6:
        i=j
        while j<len(lista) and lista[j]<6 and X[j]-X[i]-(delta+g==1 and i==0 and j>0)<6:j+=1
        if sum(lista[i:j])<6:
            if intervalos:intervalos[-1]=(intervalos[-1][0],j)
            else:intervalos.append((i,j+1));j+=1
        else:intervalos.append((i,j))
    intervalos.extend((i,i+1) for i in range(j,len(lista)))
    tab=[bytearray([255])*W for _ in range(W)]
    contador=Counter()
    def pone(x,y,tile):
        w=len(tile[0])
        for z,f in enumerate(reversed(tile),y):
            assert len(tab[z][x:x+w])==w and all(c==255 for c in tab[z][x:x+w])
            tab[z][x:x+w]=bytes(f)
            contador.update(f)
    def basicas(x,y,w,H):
        for a in particion(w):
            z=y
            for c in particion(H):
                pieza={(2,2):A2,(3,3):A9,(3,2):A3,(2,3):trans(A3)}[a,c]
                pone(x,z,pieza);z+=c
            x+=a
    altas_por_resolver=[]
    def franja(x,y,n,tras):
        medidas=[7] if n%2 else []
        a=n-sum(medidas)
        medidas+=[6]*(a//6)+[2]*((a%6)//2)
        for w in medidas:
            altas_por_resolver.append((x,y,w,tras))
            if tras:y+=w
            else:x+=w
    def corta(n):
        return [n] if n<10 else [n//2,n-n//2]
    for i,j in intervalos:
        for a in range(i,j):
            for c in range(a+(a>=len(especiales)),j):
                x=X[a];y=Y[c+1];H=v[c]
                if lista[c]>=6:
                    while H>=8:
                        for m in particion(u[a]):
                            for z in range(y,y+6,m):pone(x,z,A2 if m==2 else A9)
                            x+=m
                        H-=6;x=X[a];y+=6
                basicas(x,y,u[a],H)
        if Y[j]:
            x=X[i];w=X[j]-x;H=Y[j];y=0
            assert min(w,H)>=6
            while H>=18:
                franja(x,y,w,False);y+=12;H-=12
            while w>=18:
                franja(x,y,H,True);x+=12;w-=12
            for a in corta(w):
                z=y
                for c in corta(H):
                    if a%2==c%2==0:basicas(x,z,a,c)
                    else:pone(x,z,cortas[a,c])
                    z+=c
                x+=a
    fijo=sum(contador.values())
    xif=4*contador[0]-fijo+2*contador[3]
    assert fijo<=70*K and contador[3]<=K/3+300 and abs(xif)<=6*K
    grandes=sorted(altas_por_resolver,key=lambda e:-e[2])
    assert len(grandes)>=5*K and grandes[5*K-1][2]>=6
    pendientes=k-contador[3]-2*g
    resto=grandes[5*K:]
    reserva=grandes[:5*K]
    assert 0<=pendientes<=sum(2*z[2] for z in resto)
    for x,y,n,tras in resto:
        w,H=(12,n) if tras else (n,12)
        if pendientes>=2*n:
            pendientes-=2*n
            for c in particion(n):
                paso=3 if c==2 else 2
                for a in range(0,12,paso):
                    baldosa=A3 if paso==2 else trans(A3)
                    if tras:pone(x+a,y,trans(baldosa))
                    else:pone(x,y+a,baldosa)
                if tras:y+=c
                else:x+=c
        elif n==2:basicas(x,y,w,H)
        else:pone(x,y,trans(altas[n][1]) if tras else altas[n][1])
    assert 0<=pendientes<=13
    z=xi-xif-2*pendientes
    assert z%4==0
    eleccion=[4]*g+[3]*pendientes+[2 if z>0 else 0]*(abs(z)//4)
    assert len(eleccion)<=len(reserva)
    eleccion.extend([1]*(len(reserva)-len(eleccion)))
    for (x,y,n,tras),idx in zip(reserva,eleccion):
        pieza=altas[n][idx]
        pone(x,y,trans(pieza) if tras else pieza)
    assert [contador[j] for j in range(5)]==[h[-1],2*h[-1],h[-3]-h[-2]+q,k,g]
    # Distancias y serie del ideal completo, sin suponer el lema de pegado.
    serie=[0]*(r+2);superior=[255]*(W+1);marcas=0
    for y in range(W-1,-1,-1):
        fila=tab[y];der=255
        for x in range(W-1,-1,-1):
            if fila[x]==255:
                assert der==superior[x]==255
            else:
                if fila[x]:assert fila[x]==1+min(der,superior[x])
                else:marcas+=1
                serie[x+y]+=1;serie[r+1-fila[x]]-=1
            der=superior[x]=fila[x]
    for i in range(1,len(serie)):serie[i]+=serie[i-1]
    assert serie==h+[0] and marcas==h[-1]
    print('Tablero W K A g p q epsilon',W,K,A,g,p,q,int(delta+g==1),'marcas',marcas)

def control_conos(d,m,g):
    t=5;b=28+d;l=b-d
    A=list(range(l));L=list(range(b,b+t))+list(range(l,l+g))
    if m:A.append(b)
    largas=[A,L]
    no_grandes=[];otros=[]
    if d:
        a=l+g
        assert b-a>=6
        grupos=[[0,a,a+1],[1,a+2],[2,a+3,a+4]]
        for i,G in enumerate(grupos,1):
            no_grandes.append(len(G))
            largas.append(G+[b+i])
        for G in [[3,a,a+2],[4,a+1,a+5]]:
            otros.append(len(G));largas.append(G)
    h,_=datos(b,t,largas)
    s=b-g
    U=no_grandes+[1]*(s-sum(no_grandes))
    V=([1]*(s-l)+[l]) if m else [1]*s
    generadores=[(d,0,0)]
    p=0
    for j in [g]+no_grandes+otros:
        if j>=3:generadores.append((0,p,b-p-j))
        p+=j
    assert all(sum(max(x,y) for x,y in zip(P,Q))>=b-2 for P,Q in combinations(generadores,2))
    # Unidad de X,Y y cota superior exclusiva de Z.
    nucleo={}
    for x in range(b-2):
        for y in range(b-2-x):
            z=b-2-x-y
            for a,c,e in generadores:
                if a<=x and c<=y:z=min(z,e)
            if z:nucleo[x,y]=z
    I={(2*x+i,2*y+j):2*z for (x,y),z in nucleo.items() for i in range(2) for j in range(2)}
    def puro(grado):
        for (x,y),z in I.items():
            assert x==0 or I[x-1,y]>=z
            assert y==0 or I[x,y-1]>=z
            if max(I.get((x+1,y),0),I.get((x,y+1),0))<z:
                assert x+y+z==grado+1
    puro(2*b-3)
    for i,fila in enumerate([U,V]+[[1]*s]*(t-2)):
        D=2*b+3*i
        j=2*g+3*i
        E={}
        for parte in fila:
            for y in range(j):E[y]=max(E.get(y,0),D-j)
            j+=2*parte
        assert j==D
        I={(x+3*(i==0),y+3*(i!=0)):z for (x,y),z in I.items()}
        for y,z in E.items():
            for v in range(3):I[(v,y) if not i else (y,v)]=z
        puro(D)
    H=[0]*(len(h)+1)
    for (x,y),z in I.items():
        H[x+y]+=1;H[x+y+z]-=1
    for i in range(1,len(H)):H[i]+=H[i-1]
    assert H==h+[0]
    print('Conos d m g',d,m,g,'área inicial',len(nucleo),'coeficientes',len(h),'monomios',sum(h))

print('Grupos pequeños',grupos_pequenos())
for a in [(640,15,548,None),(750,20,630,None),(680,11,610,72),(720,9,640,82),(700,7,622,None),(604,8,512,0),(750,6,650,-1)]:
    control_tablero(*a)
for m in (0,1):
    for d,g in [(0,0),(8,2),(10,4)]:control_conos(d,m,g)
