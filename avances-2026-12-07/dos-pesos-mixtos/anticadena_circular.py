"""ACIRX. Numerar en orden circular. Python 3.12, con aserciones."""
import json
import sys
from itertools import combinations, accumulate
from random import Random
from asignar_tres_rayos import verificar


def tau(A,m,k=1):
    q,r = divmod(k,3)
    U = A+A
    return tuple(U[i]+m*(q+i//3) for i in range(r,r+3))


def menor(a,b):
    return all(i<=j for i,j in zip(a,b))


def levantar(m,T):
    ds = [0]*len(T)
    arcos = [(i,j,next(d-1 for d in range(4) if menor(a,tau(b,m,d))))
             for i,a in enumerate(T) for j,b in enumerate(T) if i!=j]
    for _ in T:
        cambios = 0
        for i,j,c in arcos:
            if ds[i]+c<ds[j]:
                ds[j] = ds[i]+c
                cambios += 1
        if not cambios:
            break
    if any(ds[i]+c<ds[j] for i,j,c in arcos):
        return None
    return [tau(a,m,k) for a,k in zip(T,ds)]


def sitios(w,A):
    m = len(w)
    n = sum(w)
    S = list(accumulate(w,initial=0))
    def corte(i):
        q,r = divmod(i,m)
        return n*q+S[r]
    b = min(map(sum,A),default=1)-1
    maximo = max(map(sum,A),default=b)
    # Suma de índices de un vértice: entre b+1 y maximo+3.
    lo = (b+1)//3-m-2
    hi = (maximo+3)//3+m+2
    H = {}
    for i,j,k in A:
        H[i,j] = k
    for i in range(hi,lo-1,-1):
        for j in range(hi,lo-1,-1):
            H[i,j] = max(H.get((i,j),b-i-j),b-i-j,
                         H.get((i+1,j),b-i-j),H.get((i,j+1),b-i-j))
    V = set()
    omitidos = {(i+1,j+1,k+1) for i,j,k in A}
    for i in range(lo+1,hi-m+1):
        for j in range(i+1,i+m-1):
            for k in range(max(j+1,H[i,j]+1),min(i+m,H[i-1,j-1]+2)):
                if (i,j,k) not in omitidos:
                    x,y,z = map(corte,(i,j,k))
                    V.add((z-y,x+n-z,y-x))
    return V


def construir(pesos,ternas,levantamientos=None):
    w,m = pesos,len(pesos)
    T = sorted(tuple(sorted(t)) for t in ternas)
    assert all(type(a)==int and a>0 for a in w)
    assert m>=3 and (m>=4 or not T)
    assert all(len(set(t))==len(t)==3 and 0<=t[0]<t[-1]<m for t in T)
    assert len({p for t in T for p in combinations(t,2)})==3*len(T)
    A = levantar(m,T) if levantamientos is None else [tuple(t) for t in levantamientos]
    if A is None:
        return dict(factible=False)
    assert all(i<j<k<i+m for i,j,k in A)
    assert sorted(tuple(sorted(i%m for i in a)) for a in A)==T
    assert all(not menor(a,b) and not menor(b,a) for a,b in combinations(A,2))
    z = verificar(w,T,sitios(w,A))
    z.update(factible=True,levantamientos=A)
    return z


def ensayos():
    rng = Random(1027)
    A = [(-2,0,1),(-3,-1,5),(-5,2,3),(-4,1,4),(-2,-1,3),(-3,1,2)]
    T = [[i%9 for i in a] for a in A]
    for L in (A,None):
        z = construir(list(range(1,10)),T,L)
        assert z['factible']
        print('Ejemplo de nueve puntos. Maximales',len(z['maximales']))
    assert levantar(7,[(0,1,2),(0,3,4),(0,5,6)]) is None
    tot = casos = 0
    for m in range(4,40):
        for s in [0,1]:
            T = [t for t in combinations(range(m),3) if sum(t)%m==s]
            A = [tau(t,m,(s-sum(t))//m) for t in T]
            w = [rng.randint(1,7) for i in range(m)]
            for L in (A,None):
                z = construir(w,T,L)
                assert z['factible']
                casos += 1
                tot += len(z['maximales'])
    print('Capas completas, ensayos',casos,'maximales',tot)
    tot = casos = 0
    for m in range(3,34):
        for _ in range(5):
            a = list(combinations(range(m),3))
            rng.shuffle(a)
            A = []
            for t in a[:200]:
                v = tau(t,m,rng.randint(-1,1)-(sum(t)//m))
                if all(not menor(u,v) and not menor(v,u) for u in A):
                    A.append(v)
            T = [[i%m for i in u] for u in A]
            if m==3 and T:
                T = []
            w = [rng.randint(1,5) for i in range(m)]
            z = construir(w,T)
            assert z['factible']
            casos += 1
            tot += len(z['maximales'])
    print('Anticadenas aleatorias, ensayos',casos,'maximales',tot)


if __name__=='__main__':
    if sys.argv[1:]==['--entrada']:
        print(json.dumps(construir(**json.load(sys.stdin))))
    else:
        ensayos()
