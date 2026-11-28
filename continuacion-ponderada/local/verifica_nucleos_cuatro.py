"""Verifica los testigos suministrados, incluyendo la completitud de órdenes."""
from gzip import open as read_gzip
from itertools import combinations, permutations
from pathlib import Path
from collections import Counter

def geometry(j):
    if j==8:
        # Complemento de la recta 456, emparejado por los tres apareamientos de K4.
        return 7, [(4,5,6),(0,1,4),(2,3,4),(0,2,5),(1,3,5),(0,3,6),(1,2,6)]
    t,k=divmod(j,4); a=4
    spans=[[0,1,2]]
    if t:spans[0].append(a);a+=1
    for p in range(k):spans.append([p,3,a]);a+=1
    n=max(6,a);spans.append(list(range(4,n)))
    return n,spans

def masks(parts):
    return {sum(1<<v for v in s) for s in parts}

def dominance(old,new,center,order):
    prefix=0
    for v in order:
        prefix|=1<<v
        count=(old&prefix).bit_count()-(new&prefix).bit_count()
        if not 0<=count<=bool(prefix>>center&1):return False
    return True

def verify(parts,order,levels):
    n=len(order);live=(1<<n)-1
    centers=set()
    lines=masks(parts)
    for pair in masks(combinations(range(n),2)):
        if not any(pair&f==pair for f in lines):lines.add(pair)
    old=None
    for stage,lev in enumerate(levels):
        v,*groups=lev
        assert live>>v&1 and (stage or v>=4)
        live^=1<<v
        assert sorted(groups)==sorted(f&live for f in lines if f>>v&1 and f&live)
        cuts=[];prefix=0
        for g in groups[:-1]:
            prefix|=g;cuts.append(prefix)
        if old is not None:
            assert all(any(dominance(c,b,v,order) for c in old) for b in cuts)
        old=cuts
        terminal=any((f&live)==live for f in lines)
        assert terminal==(stage==len(levels)-1)
        centers.add(v)
    assert levels and len(levels)==len(centers)
def main():
    expected=set()
    models={}
    for j in range(9):
        n,parts=geometry(j);models[j]=parts
        for p in permutations(range(n)):
            if j==8 or next(v for v in p if v<4)==3:expected.add((j,p))
    counts=Counter(); stages=0
    with read_gzip(Path(__file__).with_name('cert_nucleos_cuatro.txt.gz'),'rt') as f:
        for row in f:
            fields=[tuple(map(int,s.split())) for s in row.strip().split(' -1') if s.strip()]
            j,*w=fields[0];order=tuple(w)
            expected.remove((j,order));levels=fields[1:]
            verify(models[j],order,levels);counts[j]+=1;stages+=len(levels)
    assert not expected
    print('Núcleos',sorted(counts.items()),'certificados',sum(counts.values()),'pisos',stages)
if __name__=='__main__':main()
