"""Control independiente del arco de livianos. Python 3.10+."""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt
from platform import python_version
from random import Random

def tabla(q,f):
    def mult(a,b):
        c=0
        while b:
            if b&1:
                c^=a
            a<<=1
            if a>=q:
                a^=f
            b>>=1
        return c
    T=[[mult(a,b) for b in range(q)] for a in range(q)]
    assert all(set(T[a])==set(range(q)) for a in range(1,q))
    return T

def cuarto(T):
    q=len(T)
    inv=[None]+[T[x].index(1) for x in range(1,q)]
    V=[sum(1-2*((x^T[c][inv[x]])&1) for x in range(1,q)) for c in range(q)]
    assert sum(t**4 for t in V)==q*(2*q*q-2*q-3)
    return max(map(abs,V))

def arco(T,k):
    q=len(T)
    t=q//k
    F=range(q)
    lam=min(set(F)-{x^T[x][x] for x in F})
    S={(x,y) for x,y in product(F,repeat=2)
       if (T[x][x]^T[x][y]^T[lam][T[y][y]])%k==0}
    assert len(S)==1+(t-1)*(q+1)
    rectas=[{(x,y) for x in F} for y in F]
    rectas+=[{(b^T[a][y],y) for y in F} for a,b in product(F,repeat=2)]
    vacias=Counter()
    for L in rectas:
        r=len(S&L)
        assert r in (0,t)
        if r==0:
            vacias.update(L)
    assert all(vacias[p]==(0 if p in S else k) for p in product(F,repeat=2))
    return S,rectas

def pares(S,rectas,u,v):
    filas=[L for L in rectas if u in L and v not in L]
    columnas=[L for L in rectas if v in L and u not in L]
    H=[[j for j,C in enumerate(columnas) if R&C and not R&C&S] for R in filas]
    A=[{j for j,C in enumerate(columnas) if R&C&S} for R in filas]
    return H,A

def ocultas(H):
    # Tome ocho filas. Oculte cuatro pares con suma uno.
    assert len(H)==8 and all(len(h)==4 for h in H)
    comunes=[min(set(H[i])&set(H[i+1])) for i in range(0,8,2)]
    visibles=[]
    for i,h in enumerate(H):
        k=i//2
        b=1 if i%2 else 3*(k%2)
        visibles.extend((i,j) for j in [j for j in h if j!=comunes[k]][:b])
    columnas=set()
    frecuencias=Counter()
    for coins in product([0,1],repeat=4):
        E=visibles+[(2*k+c,comunes[k]) for k,c in enumerate(coins)]
        columnas.add(tuple(sorted(Counter(j for i,j in E).items())))
        porfila=Counter(i for i,j in E)
        hist=Counter(porfila[i] for i in range(8))
        frecuencias[hist[0],hist[3]]+=1
    assert len(columnas)==1
    assert all(frecuencias[x,y]==comb(2,x)*comb(2,y)
               for x,y in product(range(3),repeat=2))
    print('Ocultamiento exacto, columnas elegidas',comunes,'resultados',sum(frecuencias.values()))

def conectividad(A,t):
    # Pruebe borrados dirigidos y aleatorios.
    q=len(A)
    E=[(i,j) for i,r in enumerate(A) for j in r]
    D={j for i,j in E}
    rng=Random(291226)
    for z in range(100):
        if z==0:
            E.sort()
        elif z==1:
            E.sort(key=lambda p:p[::-1])
        else:
            rng.shuffle(E)
        B=E[3*t//2:]
        fila=Counter(i for i,j in B).most_common()[0][0]
        R={fila}
        while True:
            C={j for i,j in B if i in R}
            NR={i for i,j in B if j in C}
            if NR==R:
                break
            R=NR
        assert len(R)>=q-2 and len(C)>=len(D)-2
    return 100

def campos():
    casos=0
    for q,f in [(8,11),(16,19),(32,37),(64,67),(128,131),(256,283)]:
        T=tabla(q,f)
        m=cuarto(T)
        print('Cuerpo',q,'máximo absoluto de Kloosterman',m)
        if q>64:
            continue
        for k in (2,4,8,32):
            if 2*k>q:
                continue
            t=q//k
            S,rectas=arco(T,k)
            u=sorted(S)[1]
            for v in [sorted(S)[-1],min(set(product(range(q),repeat=2))-S)]:
                H,A=pares(S,rectas,u,v)
                assert all(len(r)==t-1 for r in A)
                comun=min(len(a&b) for a,b in combinations(A,2))
                assert comun*k*k>=q-2-4*(k-1)-(k-1)**2*(m+1)
                if q==8 and k==2 and v in S:
                    ocultas(H)
                if q==64 and k==2:
                    casos+=conectividad(A,t)
        print('Arcos revisados en el cuerpo',q)
    print('Borrados controlados',casos)

def cotas():
    for j in range(42,61):
        q=1<<(6*j+4)
        k=32
        t=q//k
        s=isqrt(q)
        r=isqrt(s)
        v=r+1
        assert s*s==q and t%7==4
        assert q-4>4*k*k*s*v
        assert t//2-1>6*k and t+7*s*v+7<=3*t//2
        assert 2*s*v<=q
        assert (q-t-1)//s-2*v>=3*s//4
        assert r//40>=190 and 128*80*2<r
        # Sustituya e por la base dos en las cotas negativas.
        assert 4*(2*q*q)<1<<q.bit_length()**2 and q.bit_length()**2<s
        assert 4*64*q**4<1<<q.bit_length()**2 and 512*q.bit_length()**2<r
        assert 4*2**640<s**8
        for U in (t-1,t-2):
            assert all(abs(U-7*l)>1 for l in range(t//7-1,t//7+3))
        assert q-6-1-1-1-7-2==q-18>q+1-k
    print('Cotas enteras con j desde 42 hasta 60')

def base():
    c=[1,7,1,1]
    n0=sum(c)
    B=10*len(c)+2*n0+201
    L=B**(len(c)+1)
    a=[L*v+B**i for i,v in enumerate(c)]
    sols=[w for w in product(range(n0+1),repeat=len(c))
          if sum(x*y for x,y in zip(w,a))==sum(a)]
    assert sols==[(1,)*len(c)]
    print('Representaciones del ejemplo en base B',sols)

if __name__=='__main__':
    print('Python',python_version())
    campos()
    cotas()
    base()
