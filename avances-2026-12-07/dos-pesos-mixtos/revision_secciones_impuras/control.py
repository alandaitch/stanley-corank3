"""Revisión independiente. Solo biblioteca estándar."""

from collections import Counter
from itertools import combinations,permutations,product
from math import comb


def no_nulo(c):
    return {q:x for q,x in c.items() if x}


def numerador_cajas(cajas):
    # Comprimir las intersecciones antes de agregar cada caja.
    C=Counter()
    for b in cajas:
        previo=list(no_nulo(C).items())
        C[b]+=1
        for p,v in previo:
            C[tuple(map(min,zip(p,b)))]-=v
    r=Counter()
    for (x,y,z),v in C.items():
        for u in (0,x+y,x+z,y+z):
            r[u]+=v
        for u in (x,y,z,x+y+z):
            r[u]-=v
    return no_nulo(r)


def rectas(w,L):
    n=sum(w)
    C=Counter({0:1})
    for l in L:
        C[n-sum(w[i] for i in l)]-=1
    for i,a in enumerate(w):
        C[n-a]+=sum(i in l for l in L)-1
    C[n]-=sum(C.values())
    return no_nulo(C)


def secciones(cajas):
    n=sum(cajas[0])
    X=sorted({a for a,b,c in cajas},reverse=True)+[0]
    filas=[]
    herencias=0
    efimera=True
    anterior=set()
    nacidas=set()
    fuentes={}
    comienzos=Counter({n-X[0]:1})
    for r,s in zip(X,X[1:]):
        m=n-r
        D={(y,z) for x,y,z in cajas if x>=r}
        E={(x,y) for x,y in D if not any((q,p)!=(x,y) and q>=x and p>=y for q,p in D)}
        assert all(any(q>=x and p>=y for q,p in E) for x,y in anterior)
        nuevas=E-anterior
        if filas:
            efimera &= bool(nacidas-E)
        assert nuevas=={(y,z) for x,y,z in cajas if x==r}
        assert all(x+y==m for x,y in nuevas)
        for p in anterior-E:
            comienzos[fuentes.pop(p)-r]-=1
        for p in nuevas:
            fuentes[p]=r
        edades=tuple(sorted(m-x-y for x,y in E if x+y<m))
        herencias+=len(edades)
        Q=[(0,m)]+sorted(E)+[(m,0)]
        huecos=tuple(sorted(m-a-d for (a,b),(c,d) in zip(Q,Q[1:])))
        assert sum(huecos)==m+sum(edades)
        for u in huecos:
            comienzos[u+r-s]+=1
            comienzos[u]-=1
        filas.append((r-s,huecos,edades))
        anterior,nacidas=E,nuevas
    for p in anterior:
        comienzos[fuentes[p]]-=1
    c=Counter({0:1,n:-len(cajas)})
    for i,j in comienzos.items():
        c[n-i]-=j
    return X[0],filas,herencias,efimera,no_nulo(c)


def perfiles():
    total=impuras=0
    for n in range(3,8):
        platos=[(x,y,n-x-y) for x in range(1,n-1) for y in range(1,n-x)]
        for k in range(1,len(platos)+1):
            for cajas in combinations(platos,k):
                total+=1
                _,_,herencia,_,C=secciones(cajas)
                impuras+=bool(herencia)
                # Acumular la serie directamente desde los monomios.
                J=set().union(*(set(product(*(range(j) for j in c))) for c in cajas))
                num=Counter()
                for x,y,z in J:
                    for i in range(4):
                        num[x+y+z+i]+=(-1)**i*comb(3,i)
                assert no_nulo(num)==C
    print('Ideales y casos con herencias',total,impuras)


def grupos(L,i,P):
    return [set(l)&P for l in L if i in l and set(l)&P]


def comprobar_filas(w,L,filas):
    puntos=list(range(len(w)))
    pendientes=[]
    for b,_,_ in filas:
        assert b in w
        i=w.index(b)
        assert i in puntos
        pendientes.append(i)
        puntos.remove(i)
    A=set(puntos)
    assert len(A)>=2 and any(A<=set(l) for l in L)
    for i,(_,huecos,edades) in zip(pendientes,filas):
        g=grupos(L,i,A)
        assert len(g)>=2
        masas=[sum(w[k] for k in grupo) for grupo in g]
        assert tuple(sorted(masas+list(edades)))==huecos
        A.add(i)


def dos_cajas():
    w=(8,12,14,15)
    n=sum(w)
    a=[1]+[0]*n
    for k in w:
        for i in range(k,n+1):
            a[i]+=a[i-k]
    assert a[n]==1
    metas={}
    for o in range(4):
        r=tuple(i for i in range(4) if i!=o)
        L=[r]+[(i,o) for i in r]
        metas[tuple(sorted(rectas(w,L).items()))]=L
    assert len(metas)==4
    total=imp=ef=sem=aceptados=0
    candidatas=[(i,j,n-i-j) for i in range(1,n-1) for j in range(1,n-i)]
    volumenes={sum((-v)*comb(k,3) for k,v in perfil) for perfil in metas}
    for x,y in combinations(candidatas,2):
        total+=1
        comun=tuple(map(min,zip(x,y)))
        volumen=lambda p:p[0]*p[1]*p[2]
        if volumen(x)+volumen(y)-volumen(comun) not in volumenes:
            continue
        L=metas.get(tuple(sorted(numerador_cajas([x,y]).items())))
        if L is None:
            continue
        aceptados+=1
        _,filas,H,E,C=secciones([x,y])
        assert C==rectas(w,L)
        apar=all(a[b] for b,_,_ in filas)
        assert not E or apar
        imp+=bool(H)
        ef+=E
        sem+=apar
        if apar:
            comprobar_filas(w,L,filas)
    print('Parejas, coincidencias, impuras, efímeras por fila, espesores representables',
          total,aceptados,imp,ef,sem)


L=[tuple(map(int,p)) for p in '012 036 048 057 138 147 156 237 246 258 345 678'.split()]
ORDEN=(7,8,6,2,1,0,4)
CORTES=('5','5 35','5 35','37 3578','7 378 35678','8 578 35678',
        '178 13578 1235678')


def referencia(d,f):
    t=2*d*d
    return (t+14*d+1,t+14*d,t+10*d,2*d+2,f,2*d,t+6*d,t,t+2*d)


def construir(w):
    masa=lambda palabra:sum(w[int(i)] for i in palabra)
    n=sum(w)
    cajas=[]
    a=sum(w[i] for i in ORDEN)
    for punto,cortes in zip(ORDEN,CORTES):
        for palabra in cortes.split():
            b=masa(palabra)
            cajas.append((a,b,n-a-b))
        a-=w[punto]
    assert len(set(cajas))==16
    assert all(min(b)>0 and sum(b)==n for b in cajas)
    num=numerador_cajas(cajas)
    _,filas,H,E,C=secciones(cajas)
    assert H==1 and E and C==num==rectas(w,L)
    assert filas[-1][2]==(w[0],)
    previos={3,5}
    for p,(b,h,e) in zip(ORDEN,filas):
        assert b==w[p]
        particion=grupos(L,p,previos)
        g=[sum(w[j] for j in parte) for parte in particion]
        assert tuple(sorted(g+list(e)))==h
        previos.add(p)


def ultimas():
    # Signos de todas las diferencias de subconjuntos para d=100+v.
    P=set(range(9))-{4}
    B=[]
    for j in range(9):
        for A in combinations(P,j):
            c0,c1,c2=[sum(referencia(d,1)[i] for i in A) for d in (100,101,102)]
            r=(c2+c0-2*c1)//2
            B.append((c0,c1-c0-r,r))
    for u,v in product(B,B):
        if u[0]==v[0]:
            assert u==v
        elif u[0]>v[0]:
            assert u[1]>=v[1] and u[2]>=v[2]
    w=referencia(100,1)

    def opciones(i,Q):
        bloques=grupos(L,i,Q)
        pesos=[sum(w[x] for x in g) for g in bloques]
        return [tuple(sum(v[:j]) for j in range(1,len(v))) for v in permutations(pesos)]

    def entra(antes,despues,h):
        return all(any(p<=q<=p+h for q in despues) for p in antes)

    ultima=opciones(4,P)
    revisadas=0
    for i,j in permutations(P,2):
        a=opciones(i,P-{i,j})
        b=opciones(j,P-{j})
        revisadas+=len(a)*len(b)*len(ultima)
        for q in b:
            posible=any(entra(x,q,w[i]) for x in a)
            if posible:
                assert not any(entra(q,x,w[j]) for x in ultima)
    print('Órdenes cubiertos en las tres filas finales',revisadas)


def ag():
    total=0
    for d in (100,101,150,1250):
        for f in (1,2*d,10**8):
            w=referencia(d,f)
            construir(w)
            q=2**9
            construir(tuple(sum(w)*q*v+q-2**i for i,v in enumerate(w)))
            total+=2
    for signos in product((-1,1),repeat=8):
        w=referencia(100,1)
        construir(tuple((9*b+signos[i-(i>4)]) if i!=4 else 1 for i,b in enumerate(w)))
        total+=1
    print('Controles del plano',total)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Activá las aserciones.')
    dos_cajas()
    ag()
    ultimas()
    perfiles()
