"""Obtiene perfiles genuinos de seis puntos por recta y sus palabras de control."""
from itertools import combinations
from collections import Counter
from random import Random
from math import comb
from pathlib import Path

def direcciones(R):
    # En cada recta afín caen a lo sumo seis coordenadas x distintas.
    p=R.choice((7,11,13,17,19));cols=sorted(R.sample(range(p),6))
    prob=R.uniform(.2,1);pts={(x,y) for x in cols for y in range(p) if y==0 or R.random()<prob}
    gs=[sum(xx==x for xx,y in pts) for x in cols]
    ext=Counter(sum((x,(a*x+b)%p) in pts for x in cols) for a in range(p) for b in range(p))
    assert ext[6] and sum(ext[l]*comb(l,2) for l in range(2,7))==sum(a*b for a,b in combinations(gs,2))
    return gs,[sum(ext[l]*(l-1-j) for l in range(j+2,7)) for j in range(1,5)]

def cands(R):
    words=set()
    for _ in range(3500):
        n=R.randrange(3,14);rest=sorted([R.randrange(2,n+1),R.randrange(1,n+1),R.randrange(1,n+1)],reverse=True)
        lim=[1+sum(i<x for x in rest) for i in range(n)];R.shuffle(lim)
        w=''.join('01234'[:a+1] for a in lim)
        if len(w)<=43:words.add(w)
    return sorted(words,key=lambda w:(len(w),w))

def main():
    R=Random(682);pool=cands(R);stats=Counter()
    for _ in range(700):
        gs,F=direcciones(R);W=sum(gs)
        f=[W-i-1-sum(max(0,g-i-1) for g in gs) for i in range(W-1)]
        for w in pool:
            counts=[0]*5
            for i,z in enumerate(f):counts[int(w[i%len(w)])]+=z
            if all(a>=b for a,b in zip(counts[1:],F)):break
        else:raise AssertionError((gs,F))
        stats[w]+=1
    print('espacios reales',sum(stats.values()),'palabras candidatas',len(pool),'palabras usadas',len(stats))
    for w,n in stats.most_common(10):print(n,w)
    assert Path(__file__).with_name('seis_muestras.words').read_text() == ('\n'.join(w for w,n in stats.most_common())+'\n')
if __name__=='__main__':main()
