"""Un triángulo inicial, marcas por paridad y comparación exacta con las rectas."""
from itertools import combinations,product
from random import Random
from collections import Counter
from cuatro_exteriores import escal,clases_completas


def main():
    rng=Random(256306);stats=Counter()
    for rep in range(480):
        size=rng.randint(5,16);n=rng.randint(size+1,size+10)
        p=n;line=set(range(size));G=[{i} for i in range(size)]
        for x in range(size,n):
            gi=rng.randint(0,len(G))
            if gi==len(G):G.append({x})
            else:G[gi].add(x)
        candidates=list(combinations(range(n),3));rng.shuffle(candidates)
        free=set(combinations(range(n),2))
        for l in G+[line]:free-=set(combinations(sorted(l),2))
        tri=[]
        for t in candidates:
            pairs=set(combinations(t,2))
            if pairs<=free and rng.random()<0.6:
                tri.append(t);free-=pairs
        L=clases_completas(G,[line,*tri])
        E=escal([len(g) for g in G]);m=len(tri)
        T={v for v in E if sum(v)<=size-2}
        assert len(T)==size*(size-1)//2
        M={v for v in E if (v[0]+1,v[1]) not in E and (v[0],v[1]+1) not in E}
        A=E-T-M
        assert len(A)>=2*m
        outside=max(([v for v in A if sum(v)%2==i] for i in (0,1)),key=len)
        U=E-set(outside[:m])-{v for v in T if sum(v)<size-2}
        d={}
        for x,y in sorted(E,key=sum,reverse=True):
            d[x,y]=0 if (x,y) in U else 1+min(d[s] for s in ((x+1,y),(x,y+1)) if s in d)
        h=Counter()
        for l in L:
            if n not in l:h.update({i:len(l)-1-i for i in range(len(l)-1)})
        assert h==Counter(d.values())
        stats.update(dict(casos=1,celdas=len(E),triples=m))
    print(dict(stats))


if __name__=='__main__':main()
