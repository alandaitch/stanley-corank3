"""Compara la pila del cono con la clasificación exhaustiva de soportes generadores."""
from itertools import combinations,product,accumulate
from collections import Counter
from random import Random
from math import gcd
from functools import reduce

def test(lines,L,w,seq):
    V=set(w);N=sum(w.values());D=Counter()
    for mask in range(1<<len(V)):
        sub=frozenset(i for i in V if mask>>i&1)
        # Derivada de Möbius de los soportes generadores sobre el retículo booleano.
        if not any(sub<=line for line in lines):D[mask]=1
    for i in V:
        for mask in range(1<<len(V)):
            if not mask>>i&1:D[mask]-=D[mask|1<<i]
    target=Counter()
    for mask,v in D.items():target[N-sum(w[i] for i in V if mask>>i&1)]+=v
    num=Counter();prev=None;carry=None;left=True;shift=0;trans=0;r=max(len(line)-1 for line in lines if line!=L)
    for j,p in enumerate(seq):
        V.remove(p);row={frozenset(line&V) for line in lines if p in line and line&V}
        incoming=frozenset((carry or set())&V)
        assert not incoming or incoming in row
        nextgroup=next((g for g in row if j+1<len(seq) and seq[j+1] in g),None)
        ends=[None,None];slot=0 if left else 1
        if incoming:ends[slot]=incoming
        if nextgroup:
            if incoming and nextgroup!=incoming:slot=1-slot
            ends[slot]=nextgroup
        parts=[e for e in [ends[0],*sorted((g for g in row if g not in ends),key=lambda g:min(g)),ends[1]] if e]
        lengths=[sum(w[i] for i in g) for g in parts];pref=list(accumulate(lengths))[:-1];total=sum(lengths)
        if prev:
            assert all(any(c<=v<=c+w[p] for v in prev) for c in pref)
            tail=[max(w[i] for i in L)]+[w[i] for i in seq[j+1:]]
            assert w[p]+reduce(gcd,(w[i] for i in V|{p}))>=sum(sorted(tail,reverse=True)[:r])
            trans+=1
        before=0
        for cut in pref:
            width=cut-before;h=total-cut
            for x,y,z in product((0,1),repeat=3):num[shift+before+x*width+y*h+z*w[p]]+=(-1)**(x+y+z)
            before=cut
        shift+=w[p];prev=pref;carry=nextgroup;left=(slot==0)
    assert all(target[i]==num[i] for i in set(target)|set(num))
    return trans

def main():
    rng=Random(766);stats=Counter()
    for sample in range(144):
        n=rng.randrange(4,11);V=set(range(n));pairs=set(combinations(range(n),2));lines=[]
        cands=list(combinations(range(n),3))+list(combinations(range(n),4));rng.shuffle(cands)
        for g in cands:
            edges=set(combinations(g,2))
            if pairs>=edges and rng.randrange(3)==0:lines.append(frozenset(g));pairs-=edges
        lines.extend(map(frozenset,pairs));L=rng.choice(lines);tail=list(V-L);rng.shuffle(tail)
        if not tail:continue
        r=max(len(l)-1 for l in lines if l!=L);base=rng.randrange(1,8)
        w={i:base*rng.randrange(1,5) for i in L};v=[max(w.values())]
        for p in reversed(tail[1:]):
            w[p]=max(base,sum(sorted(v,reverse=True)[:r])-base)+rng.randrange(2)*base
            v.append(w[p])
        w[tail[0]]=rng.randrange(1,20)
        got=test(lines,L,w,tail)
        stats.update(geometrias=1,transiciones=got,soportes=1<<n)
    print(dict(stats))
if __name__=='__main__':main()
