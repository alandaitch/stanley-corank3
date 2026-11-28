"""Control independiente de casquetes por paridad para rectas de peso máximo cuatro."""
from collections import Counter
from itertools import combinations
from random import Random
from nbc import href

def espacio(weights,rng):
    p=list(range(len(weights)))
    libres=set(combinations(p,2))
    big=[]
    candidatos=[b for j in [3,4] for b in combinations(p,j) if sum(weights[i] for i in b)<=4]
    rng.shuffle(candidatos)
    for b in candidatos:
        ps=set(combinations(b,2))
        if ps<=libres and rng.random()<0.45:
            libres-=ps;big.append(set(b))
    return big+[set(pair) for pair in libres]

def verify(lines,w,rng):
    W=sum(w); d=W-3
    tamaños=Counter(sum(w[x] for x in L) for L in lines)
    u,v=tamaños[4],tamaños[3]
    s=w.count(1); e=s%2
    capa=lambda g:{(x,y,g-x-y) for x in range(g+1) for y in range(g+1-x)}
    q=lambda z:tuple(t%2 for t in z)
    nxt=lambda z,i: tuple(n+(j==i) for j,n in enumerate(z))
    candidatos=[z for z in sorted(capa(d-1)) if q(z)==(0,0,e)]
    remov=set(rng.sample(candidatos,u))
    todo=capa(d)
    descend={nxt(z,i) for z in remov for i in range(3)}
    assert len(descend)==3*u
    ps=[q(nxt((0,0,e),i)) for i in range(3)]
    avail=sorted(([z for z in sorted(todo-descend) if q(z)==j] for j in ps),key=len)
    add=set(rng.sample(avail[1]+avail[2],v))
    G=set().union(*(capa(k) for k in range(d+1)))-remov-descend-add
    assert all(z in todo or any(nxt(z,i) in G for i in range(3)) for z in G)
    assert [sum(sum(z)==i for z in G) for i in range(d+1)]==href(lines,w)
    return len(G)

if __name__=='__main__':
    rng=Random(218)
    ncase=mon=0
    for n in range(3,15):
        for t in range(n+1):
            w=[2]*t+[1]*(n-t)
            for _ in range(2):
                L=espacio(w,rng)
                if max(map(len,L))==n: continue
                mon+=verify(L,w,rng); ncase+=1
    print('casos:',ncase,'monomios:',mon)
