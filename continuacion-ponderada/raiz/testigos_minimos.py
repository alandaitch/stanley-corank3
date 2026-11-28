"""Comprueba pérdidas por triples con una clase de peso mínimo y dos extremos."""
from itertools import combinations,accumulate
from random import Random
from collections import Counter
from math import comb


def verificar(seq,w,triples,borrar):
    P=list(accumulate(w[v] for v in seq));n=P[-1];m=len(seq);index=set(combinations(range(m-1),2))
    assert set(borrar)<=index and len(set(borrar))==len(triples)
    # Acumulamos las divisiones en columnas. Las alturas se reconstruyen desde todas las cajas.
    H={};area=0
    for i,j in index-set(borrar):
        x,y,z=P[i],P[j]-P[i],n-P[j]
        assert x+y+z==n
        for a in range(x):
            for c in range(z):H[a,c]=max(H.get((a,c),0),y)
    delta=Counter()
    for (a,c),y in H.items():delta[a+c]+=1;delta[a+c+y]-=1;area+=y
    ideal=list(accumulate(delta[i] for i in range(n-2)))
    tlines=list(map(frozenset,triples));covered=set()
    for l in tlines:
        e=set(map(frozenset,combinations(l,2)));assert not(e&covered);covered|=e
    ls=tlines+[frozenset(g) for g in combinations(seq,2) if frozenset(g) not in covered]
    hnum=Counter({0:1})
    for l in ls:hnum[n-sum(w[z] for z in l)]-=1
    for z in seq:hnum[n-w[z]]+=sum(z in l for l in ls)-1
    assert ideal==[sum(a*comb(i-d+2,2) for d,a in hnum.items() if d<=i) for i in range(n-2)]
    return area


def familia(rng,m,r):
    Q=list(range(m));H=list(range(m,m+r));S=rng.sample(Q,min(m,r)//2+1)
    S=S[:r];G=[];edges=set();b=rng.randint(1,4)
    for h in H:
        V=list(Q);rng.shuffle(V)
        for u,v in zip(V[::2],V[1::2]):
            e=frozenset((u,v))
            if e not in edges and (u in S or v in S):
                edges.add(e);G.append((u,v,h))
    seq=[i for duo in zip(S,H) for i in duo]+[u for u in Q if u not in S]+H[len(S):]
    pos={u:i for i,u in enumerate(seq)}
    D=[]
    for u,v,h in G:
        i,j=sorted([pos[u],pos[v]]);assert seq[i+1] in H
        D.append((i,j-1))
    w={a:rng.randint(b,2*b+4) for a in Q}|dict.fromkeys(H,b)
    return verificar(seq,w,G,D),len(G)


def tres_colores(rng,h,a,c):
    B=list(range(h));A=list(range(h,h+a));C=list(range(h+a,h+a+c))
    b=rng.randint(1,4);w=dict.fromkeys(B,b)|dict.fromkeys(A,b+rng.randint(1,5))|dict.fromkeys(C,b+rng.randint(6,9))
    # Restricción de un cuadrado latino cíclico. Los pares restantes son rectas ordinarias.
    t=max(h,a,c);L=[(x,y,z) for i,x in enumerate(A) for j,y in enumerate(C) for k,z in enumerate(B)
                       if (i+j)%t==k and rng.random()<.85]
    k=min(a,h);seq=[u for pair in zip(A,B) for u in pair]+A[k:]+B[k:]+C
    # La construcción sólo necesita las cantidades de rectas de cada perfil.
    remove=[(2*i,seq.index(v)-1) for i in range(k) for v in C][:len(L)]
    return verificar(seq,w,L,remove),len(L)

if __name__=='__main__':
    rng=Random(66172);stat=Counter()
    for k in range(72):
        v,l=familia(rng,rng.randint(4,12),rng.randint(2,8))
        stat['extremos libres']+=1;stat['monomios libres']+=v;stat['triples libres']+=l
        v,l=tres_colores(rng,rng.randint(2,8),rng.randint(2,8),rng.randint(2,8))
        stat['tres colores']+=1;stat['monomios tres colores']+=v;stat['triples tres colores']+=l
    print(dict(stat))
