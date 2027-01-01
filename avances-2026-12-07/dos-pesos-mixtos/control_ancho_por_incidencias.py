"""Prueba de masa, mayorización y reconstrucción de franjas."""
from collections import Counter
from math import comb
from itertools import product


def ancho(n,G):
    return (sum(G)+n-1)//n


def masa(n,grupos,d):
    totales=[sum(comb(x,2) for x in G) for G in grupos]
    assert sum(d)==sum(totales)
    perfiles=[]
    for G,t in zip(grupos,totales):
        m=ancho(n,G)
        perfiles.append([(j*m,t-sum(comb(max(x-j,0),2) for x in G)) for j in range(max(G))])
    for cortes in product(*perfiles):
        tope=sum(a for a,_ in cortes)
        assert sum(v for _,v in cortes)<=sum(min(tope,r) for r in d)


def columnas(n,G):
    m=ancho(n,G)
    cajas=[]
    for j in range(1,max(G)):
        b=sum(max(0,x-j) for x in G)
        k=max(i for i in range(m+1) if comb(i+1,2)<=b)
        u,r=divmod(b-comb(k,2),k)
        cajas.extend([u+k-i-1+(i<r) for i in range(k)]+[0]*(m-k))
    if max(cajas)>=n or any(a<=b and b for a,b in zip(cajas,cajas[1:])):return None
    return [[v for v in cajas[i::m] if v] for i in range(m)]


def estabilizar(n,C):
    v=Counter(x for L in C for x in L)
    disparos=set()
    while True:
        j=next((k for k in sorted(v,reverse=True) if v[k]>1),0)
        if not j:break
        assert j<n-1
        v[j]-=2
        v[j+1]+=1
        if j>1:v[j-1]+=1
        disparos.add(j)
    return {x for x in v if v[x]},disparos


def revisar(n,C,S,filas):
    assert len(filas)==n and not any(filas[0])
    for i,L in enumerate(C):
        valores=[z[i] for z in filas]
        assert max(valores)==len(L)
        assert L==[sum(v>=k for v in valores) for k in range(1,len(L)+1)]
    for r,z in enumerate(filas):
        assert sum(z)==sum(x>=n-r for x in S)
        if r:
            v=0
            for x,y in zip(filas[r-1],z):
                v+=y-x
                assert 0<=v<=1


def insertar(n,C,S):
    T=set()
    filas=[[0]*len(C) for _ in range(n)]
    for j,L in enumerate(C):
        alto=n
        for a in L:
            x=y=a
            while x in T:x-=1
            while y in T:y+=1
            if y>=alto:return False
            alto=x
            if x!=y:T.remove(x+y-a)
            if x:T.add(x)
            T.add(y)
        for r in range(n):
            filas[r][j]=sum(x>=n-r for x in T)-sum(filas[r])
    assert T==S
    revisar(n,C,S,filas)
    return True


def binario(n,S,cargas):
    d=[sum(x>=n-r for x in S) for r in range(n)]
    V=[[0]*len(cargas) for _ in range(n)]
    for j,c in enumerate(cargas):
        for r in sorted(range(n),key=d.__getitem__,reverse=True)[:c]:
            assert d[r]>0
            V[r][j]=1
            d[r]-=1
    assert not any(d)
    while True:
        cambio=False
        for p,q in zip(V,V[1:]):
            primero=0
            for a,(x,y) in enumerate(zip(p,q)):
                if x!=y:
                    if x!=primero:
                        p[a],q[a]=y,x
                        cambio=True
                    primero=1-primero
        if not cambio:return V


def franjas(n,C,S,disparos):
    componentes=[]
    f=[]
    for x in range(1,n):
        if x not in disparos and x-1 not in disparos:
            if f:componentes.append(set(f))
            f=[]
        f.append(x)
    componentes.append(set(f))
    cumple=all(any(i not in disparos for i in range(y,x+1)) for t in C for x,y in zip(t,t[1:]))
    if not cumple:return False
    V=[[0]*len(C) for _ in range(n)]
    for I in componentes:
        cargas=[]
        for t in C:
            z=[x for x in t if x in I]
            assert len(z)<=1
            cargas.append(sum(z))
        if not any(cargas):continue
        M=binario(n,I&S,cargas)
        for v,w in zip(V,M):
            for j,x in enumerate(w):
                v[j]+=x
    revisar(n,C,S,V)
    return True


def perfiles(t,h):
    if t==0:
        yield []
    elif h==2:
        yield [2]*t
    else:
        for i in range(t//comb(h,2)+1):
            for resto in perfiles(t-i*comb(h,2),h-1):
                yield [h]*i+resto


def prueba(n,G,N):
    N['perfiles']+=1
    masa(n,G,list(range(n)))
    if len(G)<2:return
    V=[columnas(n,g) for g in G[:-1]]
    if any(v is None for v in V):return
    C=sum(V,[])
    N['bloques']+=1
    S,D=estabilizar(n,C)
    d=[r-sum(x>=n-r for x in S) for r in range(n)]
    masa(n,G[-1:],d)
    N['con disparos']+=bool(D)
    N['inserciones']+=int(insertar(n,C,S))
    N['franjas']+=int(franjas(n,C,S,D))


def familia(t,p,c,s):
    n=t*t
    D=t*(t+1-s)-p*c
    m=(D+t-1)//t
    C=[list(range((t-1)*c,0,-c)) for _ in range(p)]
    S,disparos=estabilizar(n,C)
    assert insertar(n,C,S) and len(S)==p*(t-1)
    assert franjas(n,C,S,disparos)
    d=[r-sum(x>=n-r for x in S) for r in range(n)]
    assert m+t-2+len(S)<=D
    # Las parejas aportan t*s*C(t,2) unidades y tienen altura uno.
    extras=t*s*comb(t,2)
    assert D*comb(t,2)+extras==sum(d)
    for j in range(t):
        for k in (0,1):
            l=j*m+k*((2*extras+n-1)//n)
            g=(j*t-comb(j+1,2))*D+k*extras
            assert g<=sum(min(l,x) for x in d)


if __name__=='__main__':
    assert __debug__
    N=Counter()
    for n in range(3,13):
        for v in perfiles(comb(n,2),n):
            for z in (2,3):
                G=[v[i::z] for i in range(z) if v[i::z]]
                prueba(n,G,N)
            if len(v)>=3:
                prueba(n,[[v[0]],[v[1]],v[2:]],N)
    print(dict(N),flush=True)
    n=0
    for t in (7,8,9,11,13,16,17):
        for p in range(2,(t-2)//2+1):
            for c in range(2*p,t):
                for s in {0,t-2*p-1}:
                    familia(t,p,c,s)
                    n+=1
    print('familia afín',n)
