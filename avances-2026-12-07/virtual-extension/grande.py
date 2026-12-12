"""Tabla de primera fila X, con primera columna h de carga inferior forzada q.
Se supone 0<=q<=m-1 y 0<=p_j<=m//2 para las demás columnas.
Ningún humano revisó este código. Ejecutar sin -O.
"""
from collections import Counter
from itertools import combinations_with_replacement, accumulate
from random import Random
import signal


def gale(c):
    return all(s>=i*(i+1)//2 for i,s in enumerate(accumulate(sorted(c)),1))


def construir(p,X,h):
    """Devuelve orden de columnas, filas en ese orden y datos del control."""
    X=set(X)
    m=len(X)
    n=m-1
    K=m//2
    assert h in X and X<=set(range(len(p))) and sum(p)==m*n//2
    assert all(0<=v<=(n if j==h else K) for j,v in enumerate(p))
    q=p[h]
    if not n:
        orden=[h]+[j for j in range(len(p)) if j!=h]
        return orden,[[1]+[0]*(len(p)-1)],(False,0,0)
    ys=sorted(X-{h}, key=lambda j:(p[j],j))
    afuera=sorted(set(range(len(p)))-X,key=lambda j:(-p[j],j))
    # En el caso grande el primer hueco contiene solo h. El doble
    # es el primero de los regulares, a la izquierda de las reparaciones.
    base=int(q>K)
    if base:
        marcas=[[h],ys[:2]]+[[j] for j in ys[2:]]
    else:
        marcas=[[h,ys[0]]]+[[j] for j in ys[1:]]
    cargas=[sum(p[j] for j in g) for g in marcas]
    extra=[[] for _ in range(n)]
    for j in afuera:
        i=min(range(base,n),key=cargas.__getitem__)
        extra[i].append(j)
        cargas[i]+=p[j]
    reg=cargas[base:]
    assert max(reg)-min(reg)<=K
    fallo=not gale(cargas)
    piezas={}
    perm=list(range(n))
    if base and m%2==0 and max(reg)-min(reg)==K and min(reg)>0:
        altos=[i for i in range(2,n) if cargas[i]==max(reg)]
        bajos=[i for i in range(2,n) if cargas[i]==min(reg)]
        usados=[]
        for i,j in zip(altos,bajos):
            z=marcas[i][0]
            assert p[z]==min(reg)>0
            cargas[i]-=1
            cargas[j]+=1
            piezas[i]=(j,z)
            usados.extend((i,j))
        perm=[0,1]+usados+[i for i in range(2,n) if i not in usados]
    assert gale(cargas)
    orden=[h]
    for i in perm:
        orden.extend(extra[i])
        orden.append(marcas[i][-1] if not base or i!=0 else marcas[1][0])
    anclas=[j for j in orden if j in X]
    margen={i:set(extra[i]+anclas[r:r+2]) for r,i in enumerate(perm)}
    # Havel-Hakimi: por hueco elegimos las filas con mayor demanda residual.
    faltan=list(range(m,0,-1))
    libres=[set() for _ in range(n)]
    for i in sorted(range(n),key=lambda i:-cargas[i]):
        for r in sorted(range(1,m), key=lambda r:-faltan[r])[:cargas[i]]:
            assert faltan[r]>0
            faltan[r]-=1
            libres[i].add(r)
    assert not any(faltan[1:])
    filas=[[int(j in X) for j in range(len(p))]]+[[0]*len(p) for _ in range(n)]
    def poner(i,j,r):
        libres[i].remove(r)
        assert j in margen[i] and not filas[r][j]
        filas[r][j]=1
    for i,(k,z) in piezas.items():
        r=min(libres[k])
        poner(k,z,r)
        t=sorted(libres[i]-{r})[:p[z]-1]
        assert len(t)==p[z]-1
        for s in t:poner(i,z,s)
    for i in perm:
        for j in ([] if i in piezas else marcas[i])+extra[i]:
            for _ in range(p[j]):
                poner(i,j,min(libres[i]))
        assert not libres[i]
    filas=[[f[j] for j in orden] for f in filas]
    # El redondeo equilibrado de cada par preserva las cotas h_prefijo-i.
    anchos=[list(accumulate(f)) for f in filas]
    H=anchos[0]
    assert all(all(a-i<=b<=a for a,b in zip(H,t)) for i,t in enumerate(anchos))
    pendientes=set(range(1,n))
    cambios=0
    while pendientes:
        i=pendientes.pop()
        u,v=anchos[i:i+2]
        if all(x-y in (0,1) for x,y in zip(u,v)):continue
        for j in range(len(u)):
            s=u[j]+v[j]
            u[j],v[j]=(s+1)//2,s//2
        cambios+=1
        if i>1:pendientes.add(i-1)
        if i+1<n:pendientes.add(i+1)
    filas=[[r[0]]+[y-x for x,y in zip(r,r[1:])] for r in anchos]
    return orden,filas,(fallo,len(piezas),cambios)


def verificar(p,X,h,orden,filas):
    """Recuenta sobre la tabla final, sin consultar huecos ni reparaciones."""
    m=len(X)
    assert sorted(orden)==list(range(len(p))) and orden[0]==h
    assert len(filas)==m and all(len(f)==len(p) and set(f)<={0,1} for f in filas)
    assert [sum(f) for f in filas]==list(range(m,0,-1))
    assert {j for j,v in zip(orden,filas[0]) if v}==set(X)
    assert [f[0] for f in filas[1:]]==[1]*p[h]+[0]*(m-1-p[h])
    for l,j in enumerate(orden):
        assert sum(f[l] for f in filas[1:])==p[j]
    for u,v in zip(filas,filas[1:]):
        assert all(s in (0,1) for s in accumulate(x-y for x,y in zip(u,v)))


def particiones(s,b):
    if s==0:yield ()
    for t in range(1,min(s,b)+1):
        for a in particiones(s-t,t):yield (t,)+a


def casos():
    for m in range(1,8):
        K=m//2
        for q in range(m):
            for otros in combinations_with_replacement(range(K+1),m-1):
                for fuera in particiones(m*(m-1)//2-q-sum(otros),K):
                    yield 'exhaustivo', (q,)+otros+fuera,range(m),0
    # Instancias que obligan a reparar. En la rama q=m-2 la última
    # unidad adicional aumenta una carga baja, pero no alcanza para Gale.
    for K in (5,7,9,11,15,21,31,41):
        m=2*K
        t=(K-1)//2
        for q in (m-1,m-2):
            p=[q,0]+[t]*(m-2)+[K]*(K-1)+[1]*(m-1-q)
            yield 'adversarial',p,range(m),0
    rnd=Random(218)
    for m in (8,9,10,11,12,15,16,23,24,31,32,47,48,63,64):
        K=m//2
        for q in sorted({0,K,min(m-1,K+1),m-2,m-1}):
            for modo in range(3):
                p=[q]+[0]*(m-1)
                resto=m*(m-1)//2-q
                if modo==1:
                    for j in range(1,m):
                        p[j]=min(resto,rnd.randrange(K+1))
                        resto-=p[j]
                while resto>0:
                    t=min(resto,K if modo!=2 else rnd.randint(1,K))
                    p.append(t)
                    resto-=t
                p+=[0]*3
                perm=list(range(len(p)));rnd.shuffle(perm)
                v=[0]*len(p)
                for j,u in enumerate(perm):v[u]=p[j]
                yield 'grande',v,perm[:m],perm[0]


if __name__=='__main__':
    signal.alarm(100)
    contador=Counter()
    for tipo,p,X,h in casos():
        r,f,(fallo,divs,cambios)=construir(p,X,h)
        verificar(p,X,h,r,f)
        if tipo=='adversarial':assert fallo and divs>0
        contador[tipo]+=1
        contador['q>K']+=p[h]>len(X)//2
        contador['Gale inicial falla']+=fallo
        contador['tablas con partición']+=divs>0
        contador['particiones']+=divs
        contador['suavizados']+=cambios
        contador['máximo de particiones']=max(contador['máximo de particiones'],divs)
    print(dict(contador))
