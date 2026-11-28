"""Construye una segunda geometría simple con el mismo vector h ponderado."""
from collections import Counter
from itertools import combinations
from math import comb,gcd
from random import Random
from una_clase_doble import finish,affine

def spectrum(lines,w):
    masses=Counter(sum(w[i] for i in line) for line in lines)
    for i,u in enumerate(w):
        masses[u]-=sum(i in line for line in lines)-1
    return {j:q for j,q in masses.items() if j>=3 and q}

def independent_clique(n,used):
    live=set(range(n));block=[]
    while live:
        v=min(live,key=lambda p:(len(used[p]&live),p))
        block.append(v);live.difference_update(used[v]);live.discard(v)
    return block

def auxiliary(n,ns):
    if min(ns.values(),default=0)<0:return None
    sizes=sorted([m for m,q in ns.items() if m>3 for _ in range(q)],reverse=True)
    used=[set() for _ in range(n)];blocks=[];pairs=0
    for s in sizes:
        if n*n<=(s-1)*(2*pairs+n):return None
        block=independent_clique(n,used)[:s]
        assert len(block)==s
        for v,y in combinations(block,2):used[v].add(y);used[y].add(v)
        blocks.append(tuple(sorted(block)));pairs+=comb(s,2)
    triples=ns.get(3,0);pool=(n*n-3*n+2*gcd(3,n))//6
    if triples==0:return finish(n,blocks)
    if triples>pool-pairs:return None
    count=0
    for x in range(n):
        for y in range(x+1,n):
            z=(-x-y)%n
            if z<=y or y in used[x] or z in used[x] or z in used[y]:continue
            blocks.append((x,y,z));count+=1
            if count==triples:return finish(n,blocks)
    raise AssertionError('Faltan triples cíclicas')

def main():
    rng=Random(331922);stats=Counter()
    for z in range(210):
        n=rng.randrange(5,42);taken=set();long=[]
        for _ in range(rng.randrange(1,1+n//2)):
            block=tuple(sorted(rng.sample(range(n),rng.randint(3,min(6,n-1)))))
            edges=set(combinations(block,2))
            if not edges&taken:taken|=edges;long.append(block)
        lines=finish(n,long);w=[1]*n
        for v in rng.sample(range(n),z%min(n,6)):w[v]=2+(z%7==0)
        ns=spectrum(lines,w);aux=auxiliary(sum(w),ns);stats['geometrias']+=1
        if aux is None:continue
        assert ns==spectrum(aux,[1]*sum(w));stats['levantamientos']+=1
        stats['parejas_reconstruidas']+=comb(sum(w),2)
        stats['ponderados']+=max(w)>1
    # Una configuración efectiva con dobles, triples y una recta de masa ocho.
    n=160;powers=[2,2,2,2,3,3]
    h=n+len(powers);w=[1]*n+powers
    blocks=[tuple(range(n,n+4))];used=set(combinations(blocks[0],2))
    quota=250
    for x in range(n):
        for y in range(x+1,n):
            z=(-x-y)%n
            if y<z and quota:blocks.append((x,y,z));quota-=1
    L=finish(h,blocks);ns=spectrum(L,w);aux=auxiliary(sum(w),ns)
    print('ejemplo mixto',ns,'levantado',aux is not None)
    if aux:assert ns==spectrum(aux,[1]*sum(w))
    # Fano con todos los puntos dobles viola el presupuesto necesario de pares.
    pts=range(1,8);lines=sorted({tuple(sorted((u,v,u^v))) for u,v in combinations(pts,2)})
    N=finish(7,[tuple(u-1 for u in l) for l in lines])
    ns=spectrum(N,[2]*7);assert ns=={6:7} and 7*comb(6,2)>comb(14,2)
    print('Fano duplicado',ns,'parejas exigidas',105,'existentes',91)
    print(dict(stats))
if __name__=='__main__':main()
