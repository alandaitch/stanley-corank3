"""Control independiente de ventanas disjuntas. Otra instancia de Codex."""
from functools import cache
from itertools import combinations,product
from collections import Counter
from math import comb

A=(
 ((0,0,0),(11,7,8)),((11,0,0),(14,3,9)),((11,3,0),(13,7,6)),
 ((0,7,0),(12,11,3)),((0,7,3),(8,10,8)),((0,0,8),(5,9,12)),((5,0,8),(11,5,10)))
B=(A[0],((0,0,8),(6,7,13)),((6,0,8),(11,3,12)),*A[1:4],((0,7,3),(5,9,12)))

@cache
def orden(P):
    if not P:
        return True
    for p in P:
        rem=tuple(q for q in P if q!=p)
        b=[max((q[i] for q in rem if all(q[j]>=p[j] or i==j for j in range(3))),default=0)
           for i in range(3)]
        if all(any(x<=y for x,y in zip(q,b)) for q in rem) and orden(rem):
            return True
    return False

def suma(X,Y):
    return tuple(x+y for x,y in zip(X,Y))

def resta(X,Y):
    return tuple(x-y for x,y in zip(X,Y))

def build(m,bits):
    for i in range(m):
        for j in range(i+1,m):
            for lo,hi in product(gaps,repeat=2):
                b=(26*(m-j-1)+lo[0],26*i+hi[0],0)
                p=(b[0]+lo[1],b[1]+hi[1],26*(j-i+1)-sum(lo)-sum(hi))
                assert p[2]>=0
                if p[2]:
                    yield b,p
    for i,t in enumerate(bits):
        z=(26*(m-i-1),26*i,0)
        for b,p in A if t else B:
            yield suma(b,z),suma(p,z)

weights=[9,5,4,3,3,2]
gaps=[(sum(weights[:i]),w) for i,w in enumerate(weights)]
long=[(1,3,5),(0,3,4),(2,4,5)]
def mat(m):
    # Subconjuntos de elementos de la expansión por soporte de rango menor que tres.
    n=26*m
    occ=Counter({0:1})
    for size in (1,2,3):
        sets=combinations(range(6*m),size) if size!=3 else (
           tuple(6*k+j for j in t) for t in long for k in range(m))
        for S in sets:
            for lengths in product(*(range(1,weights[i%6]+1) for i in S)):
                a=1
                for i,b in zip(S,lengths):
                    a*=comb(weights[i%6],b)
                occ[sum(lengths)]+=a
    H=[0]*(n-2)
    for d in range(3,n+1):
        for j in range(d-2):
            H[n-d+j]+=(comb(n,d)-occ[d])*comb(d-3,j)*(-1)**j
    return H

def test(blocks,h):
    # Las columnas se reconstruyen uniendo tramos disjuntos, sin usar las alturas esperadas.
    columns={}
    n=len(h)+2
    for i,(b,p) in enumerate(blocks):
        assert sum(p)==n
        for x,y in product(range(b[0],p[0]),range(b[1],p[1])):
            columns.setdefault((x,y),[]).append((b[2],p[2],i))
    change=Counter()
    for (x,y),v in columns.items():
        v.sort()
        k=0
        for a,b,i in v:
            assert k==a<b
            k=b
        for pair in ((x-1,y),(x,y-1)):
            if min(pair)>=0:
                assert pair in columns and max(columns[pair])[1]>=k
        change[x+y]+=1
        change[x+y+k]-=1
    s=0
    for d,g in enumerate(h):
        s+=change[d]
        assert s==g

def shell(blocks):
    dep=[set() for _ in blocks]
    for i,(b,p) in enumerate(blocks):
        for j,(c,q) in enumerate(blocks):
            for k in range(3):
                if b[k]==q[k] and all(k==t or max(b[t],c[t])<min(p[t],q[t]) for t in range(3)):
                    dep[i].add(j)
    ok=set()
    while True:
        nxt={i for i,d in enumerate(dep) if d<=ok}
        if ok==nxt:
            return len(ok)==len(dep)
        ok=nxt

PA=tuple(p for b,p in A)
assert not orden(PA) and orden(tuple(p for b,p in B))
for m in range(1,6):
    h=mat(m)
    assert h[-1]==18*m*m-12*m+1
    data=[]
    for bits in product((0,1),repeat=m):
        blocks=list(build(m,bits))
        P={p for b,p in blocks}
        assert len(P)==len(blocks)==h[-1]
        test(blocks,h)
        assert shell(blocks)==(sum(bits)==0)
        for i,t in enumerate(bits):
            v=(26*(m-i-1),26*i,0)
            local={resta(p,v) for p in P if min(resta(p,v))>0}
            assert local=={p for b,p in (A if t else B)}
            assert orden(tuple(sorted(local)))==(not t)
        for c,Q,T in data:
            d=sum(x!=y for x,y in zip(bits,c))
            assert len(P-Q)==2*d
            assert len(set(blocks)-T)==3*d
        data.append((bits,P,set(blocks)))
    print(m,'bloques, ideales',len(data),'parejas',comb(len(data),2),'sitios',h[-1])
