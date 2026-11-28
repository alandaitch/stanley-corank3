"""Comprueba pisos ponderados sobre espacios lineales con tres colores."""
from collections import Counter
from itertools import accumulate, combinations
from math import comb
from random import Random


def long_lines(colors, rng):
    triples = list(combinations(range(len(colors)),3))
    rng.shuffle(triples)
    used, result = set(), []
    for t in triples:
        pairs=set(combinations(t,2))
        if len({colors[x] for x in t}) != 2 and not used & pairs and rng.randrange(4):
            used.update(pairs);result.append(t)
    return result+[p for p in combinations(range(len(colors)),2) if p not in used]


def run(sizes,weights,rng):
    h,b,c=sizes
    colors=[0]*h+[1]*b+[2]*c
    ws=[weights[i] for i in colors];w=sum(ws)
    lines=long_lines(colors,rng)
    if max(map(len,lines))==len(ws):return (0,0)
    remaining=set(range(len(ws)))
    hs=sorted(range(h),key=lambda p:sum(p in l and len({colors[x] for x in l})==3 for l in lines))
    ord_b=list(range(h,h+b));rng.shuffle(ord_b)
    order=hs+ord_b+list(range(h+b,len(ws)))
    old=None;num=Counter();count=0
    for x in order:
        if any(remaining<=set(l) for l in lines):break
        remaining.remove(x)
        rays=[remaining.intersection(l) for l in lines if x in l and remaining.intersection(l)]
        split=Counter((tuple(sorted(colors[y] for y in r))) for r in rays)
        if colors[x]==0:
            rainbow=split[(1,2)];u=b-rainbow;v=c-rainbow
            groups=[weights[1]+weights[2]]*rainbow+list(weights[1:])*min(u,v)
            groups += [weights[1]]*max(0,u-v)+[weights[2]]*max(0,v-u)
            H=[sum(ws[y] for y in r) for r in rays if all(colors[y]==0 for y in r)]
            rng.shuffle(H);groups+=H
        elif colors[x]==1:
            doubles=split[(1,1)];singles=split[(1,)];k=2*doubles+singles
            r=min(k,c-(c%2));paired=min(r//2,doubles);individual=r-2*paired
            groups=[weights[2],2*weights[1],weights[2]]*paired
            groups += [weights[2],weights[1]]*individual
            rest=[weights[1]]*(singles-individual)+[2*weights[1]]*(doubles-paired)
            rng.shuffle(rest);groups+=rest+[weights[2]]*(c-r)
        else:
            groups=[sum(ws[y] for y in r) for r in rays]
            rng.shuffle(groups)
        assert Counter(groups)==Counter(sum(ws[y] for y in r) for r in rays)
        v=sum(groups);new=list(accumulate(groups))[:-1];assert new
        if old is not None:assert all(any(t<=s<=t+ws[x] for s in old) for t in new)
        # Numerador de la Hilbert de la fila, mediante la frontera por diferencias.
        obs=Counter();prev=0
        for s in new:
            obs[prev]+=1;obs[s]-=1;obs[prev+v-s]-=1;obs[v]+=1;prev=s
        for e,a in obs.items():
            start=w-v-ws[x]+e
            num[start]+=a;num[start+ws[x]]-=a
        old=new;count+=1
    mat=Counter({0:1})
    for l in lines:mat[w-sum(ws[y] for y in l)]-=1
    for i,wi in enumerate(ws):mat[w-wi]+=sum(i in l for l in lines)-1
    assert all(mat[e]==num[e] for e in range(w-2))
    return count,sum(a*comb(w-e,3) for e,a in mat.items() if w-e>=3)


if __name__=='__main__':
    rng=Random(14199);floors=volume=0
    for i in range(310):
        sizes=[rng.randrange(1,13) for k in range(3)]
        u=rng.randrange(1,15);v=rng.randrange(1,u+1)
        f,n=run(sizes,(rng.randrange(1,15),u,v),rng)
        floors+=f;volume+=n
    print('Sistemas generados',310,'pisos efectivos',floors,'monomios',volume)
