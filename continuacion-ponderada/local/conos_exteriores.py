"""Verifica la pared, el ideal y el vector matroidal para los conos en dos planos."""
from itertools import combinations
from random import Random
from collections import Counter
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines, independent_h, test_ideal, join

def construct(n,flats,groups):
    d=n-3
    g=max(map(len,groups))
    if g<3: return
    pos=0
    lower=[]
    for group in groups:
        l=len(group)
        if l>=3:lower.append((n-l-pos,pos,0))
        pos+=l
    other=[len(l) for l in flats if len(l)>=3 and l not in groups]
    if sum(l-2 for l in other)>n-g-1: return
    Z=g-1
    pos=0;upper=[]
    for l in other:
        upper.append((n-l-Z-pos,pos,Z))
        assert upper[-1][0]>=0
        pos+=l-2
    holes=upper+lower
    H=set()
    for x in range(d+1):
        for y in range(d+1-x):
            for z in range(d+1-x-y):
                cnt=sum(a<=x and b<=y and c<=z for a,b,c in holes)
                assert cnt<=1
                if not cnt:H.add((x,y,z))
    return H
def main():
    st=Counter()
    rng=Random(53608)
    for n in range(5,13):
        for rep in range(11):
            blocks=[]
            for _ in range(12):
                l=set(rng.sample(range(n),rng.randrange(3,min(6,n))))
                if all(len(l&ll)<=1 for ll in blocks):blocks.append(l)
            ls=lines(n,blocks)
            opts=list(ls);rng.shuffle(opts)
            opts.sort(key=lambda u:len(u)>=3,reverse=True)
            seen=set();gs=[]
            for b in opts:
                if b.isdisjoint(seen) and rng.randrange(5):
                    seen.update(b);gs.append(b)
            gs.extend({i} for i in range(n) if i not in seen)
            g=construct(n,ls,gs)
            if g is None:continue
            test_ideal(g,independent_h([1]*n,ls))
            w=rng.randrange(2,7)
            final=join(g,list(map(len,gs)),w)
            allb=[b for b in blocks if b not in gs]+[set(b)|{n} for b in gs if len(b)>=2]
            test_ideal(final,independent_h([1]*n+[w],lines(n+1,allb)))
            st['espacios_pegados']+=1
            st['monomios_finales']+=len(final)
    for m in [5,6,7]:
        n=3*m
        gs=[set(range(3*i,3*i+3)) for i in range(m)]
        b=gs+[set(range(0,n,3))]
        g=construct(n,lines(n,b),gs)
        assert g is not None
        final=join(g,[3]*m,7)
        # Identidad simple exacta por los complementos colineales.
        coeff=Counter(map(sum,g))
        for j in range(n-2):
            expected=comb(j+2,2)-sum(comb(j-n+len(L)+2,2) for L in lines(n,b) if j>=n-len(L))
            assert expected==coeff[j]
        st['ejemplos_transversales']+=1
    print(dict(st))
if __name__=='__main__':main()
