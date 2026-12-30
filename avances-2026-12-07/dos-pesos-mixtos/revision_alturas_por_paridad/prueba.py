"""Revisión independiente. Python 3 con aserciones."""
from collections import Counter,defaultdict
from math import factorial,gcd
from itertools import combinations,product

def prim(v):
    g=gcd(*v)
    if not g:return tuple(v)
    if next(x for x in v if x)<0:g=-g
    return tuple(x//g for x in v)

def piv(f):
    return next(i for i,x in enumerate(f) if x)

def limpiar(v,f):
    j=piv(f)
    return tuple(f[j]*x-v[j]*y for x,y in zip(v,f)) if v[j] else v

def agregar(A,v):
    for f in A:
        v=limpiar(v,f)
    if not any(v):
        return A
    return tuple(sorted((prim(v),)+tuple(prim(limpiar(f,v)) for f in A),key=piv))

def rango(filas):
    a=()
    for f in filas:
        a=agregar(a,f)
    return len(a)

def clase(A,v):
    # Resto con un denominador común para comparar indicadores distintos.
    for f in A:
        j=piv(f)
        v=tuple(f[j]*x-v[j]*y for x,y in zip(v,f))
    return v

def subconj(s):
    i=s
    while i:
        yield i
        i=(i-1)&s
    yield 0

def simples(m):
    # Simple por cobertura de cada singleton y pareja por las bases.
    full=(1<<m)-1
    for q in range(1,m+1):
        t=[i for i in range(1,full+1) if i.bit_count()==q]
        for mask in range(1,1<<len(t)):
            bases={v for j,v in enumerate(t) if mask>>j&1}
            if not all(any(a&c==c for a in bases) for c in range(1,full+1) if c.bit_count()<=2):
                continue
            if all(any(a^x^y in bases for y in subdiv(b&~a))
                   for a,b in product(bases,repeat=2) for x in subdiv(a&~b)):
                yield q,bases

def subdiv(s):
    while s:
        k=s&-s
        yield k
        s-=k

def polinomio(m,bases):
    gen=[i for i in range(1<<m) if any(i&b==b for b in bases)]
    mu=Counter()
    for d in gen:
        for l in subconj(d):
            mu[l]+=(-1)**(d^l).bit_count()
    K=max(i.bit_count() for i in range(1<<m) if i not in gen)
    F={i for i in range(1<<m) if i not in gen and i.bit_count()==K}
    return mu,K,F,gen

def vec(m,i):
    return tuple(i>>j&1 for j in range(m))

def maximos(m,q,bases):
    mu,K,F,gen=polinomio(m,bases)
    coef={vec(m,i):x for i,x in mu.items() if x}
    for s in range(1<<m):
        valor=sum(x*(-1)**((s&i).bit_count()) for i,x in mu.items())
        if s in gen:
            assert valor*(-1)**q>0
        else:
            assert not valor
        if s in F:
            for j in range(m):
                derivada=sum(x*(-1)**((s&i).bit_count()) for i,x in mu.items() if i>>j&1)
                if s>>j&1:assert not derivada
                else:assert derivada*(-1)**(q-1)>0
    # Enumerar todos los núcleos de dimensión >=K con cancelaciones.
    # Si una clase tiene saldo positivo se identifica con alguna negativa.
    esperados={tuple(vec(m,1<<j) for j in range(m) if not s>>j&1) for s in F}
    vistos=set()
    buenos=set()
    def recorrer(A):
        if A in vistos:return
        vistos.add(A)
        grupos=Counter()
        rep={}
        for v,x in coef.items():
            c=clase(A,v)
            rep[c]=v
            grupos[c]+=x
        p=[c for c,x in grupos.items() if x>0]
        n=[c for c,x in grupos.items() if x<0]
        if not p:
            assert not n
            buenos.add(A)
        elif len(A)<m-K:
            if len(p)<len(n):p,n=n,p
            for d in n:
                dif=tuple(x-y for x,y in zip(rep[p[0]],rep[d]))
                recorrer(agregar(A,dif))
    recorrer(())
    assert buenos==esperados
    return len(vistos),len(buenos)

def grafos(q):
    # U(q,q+1), la caja común se prolonga por turno en cada eje.
    m=q+1
    bases={(1<<m)-1-(1<<j) for j in range(m)}
    mu,K,F,gen=polinomio(m,bases)
    h=q
    U=(h+1)**q
    C=factorial(m)*U**m
    a=[(C+2)**j for j in range(m)]
    n=sum(a)
    sitios=[[a[j+1]+(a[0] if i==j else 0) for j in range(q)] for i in range(h)]
    assert all(sum(s)==n for s in sitios)
    pol=Counter()
    ady=[defaultdict(set) for _ in range(q)]
    for I in range(1,1<<h):
        b=[min(s[j] for i,s in enumerate(sitios) if I>>i&1) for j in range(q)]
        for J in range(1<<q):
            z=n-sum(x for j,x in enumerate(b) if J>>j&1)
            pol[z]+=(-1)**(I.bit_count()+J.bit_count()+1)
            for j,x in enumerate(b):
                if not J>>j&1:
                    ady[j][z].add(z-x)
                    ady[j][z-x].add(z)
    nombres={sum(a[j] for j in range(m) if d>>j&1):d for d in range(1<<m)}
    assert Counter({x:mu[d] for x,d in nombres.items()})==pol
    for j,G in enumerate(ady):
        assert len(G)<=U
        zz=sorted({s[j] for s in sitios})
        assert len(zz)==m-K
        B=[]
        R=[]
        faltan=set(G)|set(nombres)
        while faltan:
            raiz=faltan.pop()
            paso={raiz:(0,)*len(zz)}
            cola=[raiz]
            for r in cola:
                for x in G.get(r,()):
                    if x not in faltan:continue
                    cola.append(x)
                    faltan.remove(x)
                    paso[x]=tuple(p+(1 if x>r else -1)*(z==abs(x-r)) for p,z in zip(paso[r],zz))
            masa=[x for x in cola if x in nombres]
            assert sum(mu[nombres[x]] for x in masa)==0
            for x,y in combinations(masa,2):
                b=tuple(i-l for i,l in zip(vec(m,nombres[x]),vec(m,nombres[y])))
                r=tuple(i-l for i,l in zip(paso[x],paso[y]))
                assert sum(i*l for i,l in zip(a,b))==sum(i*l for i,l in zip(zz,r))
                assert max(map(abs,r))<=U
                B.append(b)
                R.append(r)
        assert rango(B)==rango(R)==rango([x+y for x,y in zip(B,R)])==m-K
        assert all(not any(v[l] for l in range(1,m) if l!=j+1) for v in B)
    return q

if __name__=='__main__':
    for m in range(1,6):
        ensayos=[maximos(m,q,bases) for q,bases in simples(m)]
        print("m, matroides, núcleos recorridos, anulaciones",m,len(ensayos),*map(sum,zip(*ensayos)))
    print("Ejes con igualdad y comprobación de componentes",sum(grafos(q) for q in range(2,8)))
