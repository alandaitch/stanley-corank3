"""Control auxiliar de Dos diagonales. Python 3 con aserciones."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from re import fullmatch

def histograma(tablero):
    for (x,y),v in tablero.items():
        if v:
            assert v==1+min(tablero.get((x+1,y),7),tablero.get((x,y+1),7))
    c=Counter(tablero.values())
    assert max(c)<=4 and c[1]==2*c[0]
    return c[4],c[3],4*c[0]-len(tablero)+2*c[3]

def tabla(filas):
    a={(x,y):int(c) for y,r in enumerate(reversed(filas)) for x,c in enumerate(r)}
    assert all(v>0 for (x,y),v in a.items() if min(x,y)==0)
    assert all(v<=2 for (x,y),v in a.items() if x+1==len(filas[0]) or y+1==len(filas))
    return a

def transpuesta(a):
    return {(y,x):v for (x,y),v in a.items()}

piezas={(2,2):tabla(['10','21']),(3,2):tabla(['210','321']),
        (3,3):tabla(['210','101','212'])}
opciones={6:[],7:[]}
for r in Path(__file__).with_name("DOS_DIAGONALES_Y_EDAD_CUATRO.md").read_text().splitlines():
    if not fullmatch(r'\d+x\d+(?: [0-4]+)+',r):
        continue
    l,*filas=r.split()
    h,w=map(int,l.split('x'))
    assert len(filas)==h and all(len(f)==w for f in filas)
    a=tabla(filas)
    g,k,z=histograma(a)
    if h==12:
        opciones[w].append(a)
    else:
        assert g==k==0 and abs(z)<=3
        piezas[w,h]=a
for (w,h),a in list(piezas.items()):
    piezas[h,w]=transpuesta(a)
for n in opciones:
    assert list(map(histograma,opciones[n]))==[(0,0,-4),(0,0,0),(0,0,4),(0,1,2),(1,2,0)]
for w in range(5,10):
    for h in range(5,10):
        assert w%2==h%2==0 or (w,h) in piezas
print("Piezas de doce filas",sum(map(len,opciones.values())))
print("Ternas básicas",*(histograma(piezas[r]) for r in [(2,2),(3,2),(3,3)]))

def dividir(n):
    assert n>=2
    return [2]*((n-3*(n%2))//2)+[3]*(n%2)

def grupos():
    pendientes=[[]]
    c=0
    while pendientes:
        l=pendientes.pop()
        if sum(l)<6:
            pendientes.extend(l+[i] for i in (2,3,4,5))
        else:
            k=sum(x!=y for i,b in enumerate(l) for d in l[i+1:] for x in dividir(b) for y in dividir(d))
            assert 3*k<=sum(l)
            c+=1
    print("Grupos pequeños",c)

def apilar(a,p,x,y):
    for (u,v),d in p.items():
        assert (u+x,v+y) not in a
        a[u+x,v+y]=d

def rellenar(a,x,y,w,h,pequeno=False):
    if (w,h) in piezas:
        apilar(a,piezas[w,h],x,y)
    elif w%2==h%2==0 or pequeno:
        for u in dividir(w):
            yy=y
            for v in dividir(h):
                apilar(a,piezas[u,v],x,yy)
                yy+=v
            x+=u
    else:
        assert 6<=w<=17 and 6<=h<=17
        def corta(m):
            return [m] if m<=9 else [m//2,m-m//2]
        for u in corta(w):
            yy=y
            for v in corta(h):
                rellenar(a,x,yy,u,v)
                yy+=v
            x+=u

def franja(celda,a,modo):
    x,y,w,voltear=celda
    if modo=='max':
        b={}
        for ancho in dividir(w):
            # Se completan sucesivamente rectángulos tres por dos.
            u=len(b)//12
            alto=6//ancho
            for v in range(0,12,alto):
                apilar(b,piezas[ancho,alto],u,v)
    elif w==2:
        assert modo==1
        b={}
        rellenar(b,0,0,w,12)
    else:
        b=opciones[w][modo]
    apilar(a,transpuesta(b) if voltear else b,x,y)

def montar(cortes,W,T,k):
    """Monta el tablero en celdas reales, aun por debajo del umbral teórico."""
    g=cortes.count(1)
    restantes=sorted(c for c in cortes if c>=2)
    d=W-sum(restantes)
    e=int(d==1)
    q=(d-e)%2
    p=(d-e-3*q)//2
    longitudes=[2]*p+[3]*q+restantes
    objetivo=k+p+2*q
    anchos=longitudes.copy()
    altos=longitudes.copy()
    anchos[0]+=e
    altos[1]+=e
    X=[sum(anchos[:j]) for j in range(len(anchos)+1)]
    Y=[W-sum(altos[:j]) for j in range(len(altos)+1)]
    a={}
    reservas=[]
    bloques=[]
    i=0
    while i<len(longitudes):
        j=i+1
        while sum(longitudes[i:j])<6 and j<len(longitudes):
            if longitudes[j]>=6 and i>0:
                break
            j+=1
        if sum(longitudes[i:j])<6:
            t,_=bloques.pop()
            bloques.append((t,j))
        else:
            bloques.append((i,j))
        i=j
    def dividir12(x,y,n,v):
        while n>0:
            w=7 if n%2 else 6 if n>=6 else 2
            reservas.append((x,y,w,v))
            n-=w
            if v:
                y+=w
            else:
                x+=w
    for i,j in bloques:
        for t in range(i,j):
            for z in range(t+(t>=p+q),j):
                rellenar(a,X[t],Y[z+1],anchos[t],altos[z],True)
        if j==len(longitudes):
            continue
        w,h=X[j]-X[i],Y[j]
        while h>=18:
            h-=12
            dividir12(X[i],h,w,False)
        while w>=18:
            w-=12
            dividir12(X[i]+w,0,h,True)
        rellenar(a,X[i],0,w,h)
    P0,k0,z0=histograma(a)
    area=len(a)+12*sum(u[2] for u in reservas)
    assert area==W*(W+1)//2-sum(c*(c+1)//2 for c in cortes)+g+p+3*q
    assert P0==0 and objetivo>=2*g+k0
    # Para los ejemplos pequeños basta reservar exclusivamente lo necesario.
    falta=objetivo-2*g-k0
    reservas.sort(key=lambda c:c[2])
    for _ in range(g):
        u=reservas.pop()
        assert u[2]>=6
        franja(u,a,4)
    while reservas and falta>=2*reservas[0][2]:
        u=reservas.pop(0)
        falta-=2*u[2]
        franja(u,a,'max')
    for _ in range(falta):
        franja(reservas.pop(),a,3)
    ajuste=4*T-area+2*objetivo-z0-2*falta
    assert ajuste%4==0
    for _ in range(abs(ajuste)//4):
        franja(reservas.pop(),a,0 if ajuste<0 else 2)
    for u in reservas:
        franja(u,a,1)
    assert histograma(a)==(g,objetivo,4*T-area+2*objetivo) and len(a)==area
    return a,p,q,g,e

def geometria(b,t,tipo):
    # Las rectas no ordinarias se describen por los índices de los puntos.
    pesos=[2]*b+[3]*t
    n=sum(pesos)
    r=n-3
    largas=[]
    if tipo in ('recta','hueco'):
        largas.append(tuple(range(b,b+t)))
    if tipo=='hueco':
        assert t==3 and b%2==0
        largas.append(tuple(range(4)))
        u=b//2
        for i in range(2):
            for j in range(u-(2 if i==1 else 0)):
                largas.append((j,u+(i+j)%u,b+i))
    if tipo=='dobles':
        largas.append(tuple(range(b//3)))
    if tipo=='mixtas':
        largas.extend([tuple(range(4))+(b,),tuple(range(4,13))+(b+1,),tuple(range(13,27))])
    if tipo=='unidades':
        largas.extend(tuple(range(i,i+3)) for i in range(0,b-2,3))
    pares=set(combinations(range(b+t),2))
    for l in largas:
        for ij in combinations(sorted(l),2):
            pares.remove(ij)
    grado=Counter()
    num=Counter({0:1})
    cortes=[]
    for l in largas+list(pares):
        w=sum(pesos[i] for i in l)
        grado.update(l)
        num[n-w]-=1
        if w>5:
            cortes.append(w-5)
    for i,w in enumerate(pesos):
        num[n-w]+=grado[i]-1
    def H(j):
        return sum(a*(j-i+1)*(j-i+2)//2 for i,a in num.items() if i<=j)
    assert H(r-3)>=H(r-4)
    a,p,q,g,e=montar(cortes,r-2,H(r),H(r-3)-H(r-2))
    # Serie de las columnas de los divisores, a partir de las marcas.
    diferencia=Counter()
    for (x,y),edad in a.items():
        assert x+y+edad<=r
        diferencia[x+y]+=1
        diferencia[r+1-edad]-=1
    v=0
    for i in range(r+1):
        v+=diferencia[i]
        assert v==H(i)
    print(tipo,b,t,"p,q,g,epsilon",p,q,g,e,"celdas",len(a))

if __name__=='__main__':
    grupos()
    for caso in [(120,3,'recta'),(120,3,'hueco'),(120,4,'todos'),(120,5,'dobles'),
                 (120,5,'mixtas'),(150,4,'unidades')]:
        geometria(*caso)

def cadenas(m):
    # Dos ejemplos pequeños de §7, con y sin triple en la recta de doce dobles.
    b,t=17,6
    pesos=[2]*b+[3]*t
    n=sum(pesos)
    largas=[tuple(range(12))+((b,) if m else ()),(12,)+tuple(range(b,b+t)),
            (0,13,14,b+1),(1,15,b+2),(2,13,16)]
    pares=set(combinations(range(b+t),2))
    num=Counter({0:1})
    grado=Counter()
    for l in largas:
        for ij in combinations(l,2):
            pares.remove(ij)
    for l in largas+list(pares):
        num[n-sum(pesos[x] for x in l)]-=1
        grado.update(l)
    for i,w in enumerate(pesos):
        num[n-w]+=grado[i]-1
    assert sum(max(0,sum(pesos[i] for i in l)-5) for l in largas)<=n-5
    # Núcleo simple, inversión de las dos paredes y dilatación.
    ideal=set()
    for x in range(b-2):
        for y in range(b-2-x):
            for z in range(b-2-x-y):
                if x>=5 or (y>=1 and z>=13) or (y>=6 and z>=8):
                    continue
                for i in range(8):
                    ideal.add((2*x+i%2,2*y+(i//2)%2,2*z+i//4))
    def ver(I,r):
        for x,y,z in I:
            assert not x or (x-1,y,z) in I
            assert not y or (x,y-1,z) in I
            assert not z or (x,y,z-1) in I
            assert x+y+z==r or (x+1,y,z) in I or (x,y+1,z) in I or (x,y,z+1) in I
    ver(ideal,2*b-3)
    filas=[[3,2]+[1]*11,([1]*4+[12] if m else [1]*16)]+[[1]*16]*(t-2)
    for i,fila in enumerate(filas):
        antes=2*b+3*i
        escalera=set()
        corte=2+3*i
        for j in fila:
            escalera.update((x,z) for x in range(corte) for z in range(antes-corte))
            corte+=2*j
        assert corte==antes
        if i:
            nuevo={(x,y+3,z) for x,y,z in ideal}
            nuevo.update((x,y,z) for y in range(3) for x,z in escalera)
        else:
            nuevo={(x+3,y,z) for x,y,z in ideal}
            nuevo.update((x,y,z) for x in range(3) for y,z in escalera)
        ideal=nuevo
        ver(ideal,antes)
    hist=Counter(map(sum,ideal))
    for j in range(n-2):
        assert hist[j]==sum(a*(j-i+1)*(j-i+2)//2 for i,a in num.items() if i<=j)
    print("Cadenas",m,len(ideal),"monomios",hist[n-3],"maximales")

if __name__=='__main__':
    cadenas(0)
    cadenas(1)
