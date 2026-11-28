"""Control con incidencias, sin importar el repositorio."""
from itertools import combinations
from math import comb
from random import Random
from collections import Counter

def complete(v, blocks):
    owner={}
    for block in blocks:
        assert len(block)==len(set(block))
        for pair in combinations(sorted(block),2):
            assert pair not in owner
            owner[pair]=block
    lines=blocks+[pair for pair in combinations(range(v),2) if pair not in owner]
    assert sum(comb(len(block),2) for block in lines)==comb(v,2)
    return lines

def arrangement(sizes,mask):
    # Empieza con rectas disjuntas. Cada cruce elegido usa puntos nuevos.
    lines=[[] for size in sizes]
    n=0
    for l,r in combinations(range(len(lines)),2):
        if mask.get((l,r),False) and len(lines[l])<sizes[l] and len(lines[r])<sizes[r]:
            lines[l].append(n)
            lines[r].append(n)
            n+=1
    for size,line in zip(sizes,lines):
        while len(line)<size:
            line.append(n)
            n+=1
    return n,complete(n,lines)

def verify(n,lines):
    sizes=sorted(map(len,lines),reverse=True)
    K=sizes[0]
    J=sizes[1]-2
    k=n-K
    beta=[sum(s>=j+2 for s in sizes[1:]) for j in range(J+1)]
    result=Counter()
    for j in range(1,J):
        B=beta[j+1]
        delta=sum(beta[j+1:])-k
        assert delta <= comb(B,2)-(j+1)*B
        if delta>0:
            c=0
            while (c+1)+(j+2)*comb(c+1,2)<=delta:
                c+=1
            if c+J-j>beta[j]:
                result[J]+=1
    return result

if __name__=='__main__':
    rng=Random(120104)
    bad=Counter()
    nt=Counter()
    for s in range(3,14):
        for K in range(4,16):
            sizes=[K]*s
            n,lines=arrangement(sizes,{p:True for p in combinations(range(s),2)})
            bad.update(verify(n,lines))
            nt.update([sorted(map(len,lines),reverse=True)[1]-2])
        for _ in range(230):
            sizes=[rng.randrange(3,15) for i in range(s)]
            n,lines=arrangement(sizes,{p:rng.randrange(5)>0 for p in combinations(range(s),2)})
            bad.update(verify(n,lines))
            nt.update([sorted(map(len,lines),reverse=True)[1]-2])
    print('Espacios por J:',dict(sorted(nt.items())))
    print('Pares que incumplen la cota suficiente por J:',dict(sorted(bad.items())))
