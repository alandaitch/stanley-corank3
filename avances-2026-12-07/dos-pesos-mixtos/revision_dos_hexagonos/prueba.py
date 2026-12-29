"""Comparación con el numerador de rectas y emparejamiento máximo."""
from collections import Counter
from itertools import product, combinations, islice
from math import comb

def triple(code):
    return tuple(map(int, str(code)))

cycle = list(map(triple, [134, 143, 242, 332, 431, 521, 512, 413, 323, 224]))
fixed = list(map(triple, [116, 125, 152, 161, 314, 422]))


def triangle(n):
    return {(x,y,n-x-y) for x in range(1,n-1) for y in range(1,n-x)}


def plus(a,b):
    return tuple(i+j for i,j in zip(a,b))


def twice(a):
    return plus(a,a)


def down(S):
    # Cada punto se genera bajando una coordenada de un divisor de grado mayor.
    level=set(S)
    D=set(S)
    while level:
        L=set()
        for x,y,z in level:
            if x>1:
                L.add((x-1,y,z))
            if y>1:
                L.add((x,y-1,z))
            if z>1:
                L.add((x,y,z-1))
        D.update(L)
        level=L
    return D


def numer(D):
    c=Counter()
    for p,v in Counter(sum(q)-3 for q in D).items():
        for i in range(4):
            c[p+i]+=v*(-1)**i*comb(3,i)
    return {p:v for p,v in c.items() if v}


def geometry(k):
    n=7*k+8
    m=2*k+2
    q=comb(k+2,2)
    assert 3*m<=n
    L=list(islice(((a,b+m,(a+b)%m+2*m) for b,a in product(range(m),repeat=2)),4*q))
    assert len(L)==4*q
    pairs=Counter(p for t in L for p in combinations(t,2))
    assert max(pairs.values())==1
    L.extend(p for p in combinations(range(n),2) if p not in pairs)
    f=Counter(x for t in L for x in t)
    U=Counter({0:1})
    for t in L:
        U[n-len(t)]-=1
    U[n-1]=sum(v-1 for v in f.values())
    U[n]=-sum(U.values())
    return dict(U)


def obstruction(S,n):
    # Aristas de distancia estrictamente menor que uno en las unidades iniciales.
    graph={q:[p for p in product(*(set((k//2,(k+1)//2)) for k in q))
              if min(p)>0 and sum(p)==n] for q in S}
    dest={}
    def augment(q,seen):
        for p in graph[q]:
            if p not in seen:
                seen.add(p)
                if p not in dest or augment(dest[p],seen):
                    dest[p]=q
                    return True
        return False
    return sum(not augment(q,set()) for q in S)


def run(k):
    n=7*k+8
    q=comb(k+2,2)
    T=comb(n-1,2)-4*q
    blocks=[tuple(7*(x-1) for x in p) for p in triangle(k+3)]
    outside=triangle(n)
    sites={}
    for a in blocks:
        part={plus(a,p) for p in triangle(8)}
        assert part<=outside
        outside-=part
        for p in fixed:
            target=plus(a,p)
            sites[twice(target)]=target
        for p,v in zip(cycle,cycle[1:]+cycle[:1]):
            sites[plus(plus(p,v),twice(a))]=plus(a,v)
        sites[plus(plus(cycle[3],cycle[8]),twice(a))]=plus(a,triple(233))
    sites.update({twice(p):p for p in outside})
    assert len(set(sites.values()))==len(sites)==T
    moves=Counter(max(abs(x-2*y) for x,y in zip(p,q)) for p,q in sites.items())
    assert moves[2]==q and max(moves)==2 and obstruction(sites,n)==q
    X,Y=down(sites.values()),down(sites)
    U=geometry(k)
    assert numer(X)==U and numer(Y)=={2*p:v for p,v in U.items()}
    # La diferencia de divisores admite ganancias fuera de la dilatación plena.
    extra=[]
    for x,y,z in Y:
        s=(x+1)//2+(y+1)//2+(z+1)//2
        if s>n:
            assert s==n+1
            assert sum(1 for u,v,w in blocks if 2*u<x and 2*v<y and 2*w<z)==1
            extra.append((x,y,z))
    if k==0:
        rows=Counter((x,z) for x,y,z in Y)
        print('Longitudes por z',[[rows[x,z] for x in range(1,13) if rows[x,z]] for z in range(1,13)])
    print('k',k,'sitios',T,'defecto de Hall',q,'divisores duplicados fuera',len(extra))


if __name__=='__main__':
    for k in range(8):
        run(k)
