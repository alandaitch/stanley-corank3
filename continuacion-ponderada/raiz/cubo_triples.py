"""Busca fallas del pegado simultáneo cuando las paredes del núcleo tienen huecos."""
from collections import Counter
from random import Random
from cubo import cubo, lines, target

def run():
    rng=Random(349827);stats=Counter()
    for m in range(4,18):
        for b in (1,2,3):
            for rep in range(5):
                blocks=[]
                fijar=min(2,b)
                if rep%2==0:blocks.append(frozenset([0,1,2,*range(m,m+fijar)]))
                for r in range(120):
                    size=rng.randint(3,min(5,m+b-1))
                    L=frozenset(rng.sample(range(m+b),size))
                    ns=sum(i>=m for i in L)
                    if ns>=3 or size-ns>3:continue
                    if all(len(L&prev)<=1 for prev in blocks):blocks.append(L)
                flats=lines(m+b,blocks)
                w=[rng.randint(1,7) for i in range(b)]
                scale=2 if rep==1 else 1
                ideal=cubo(m,b,w,flats,scale,paredes_triples=True)
                d=scale*m+sum(w)-3
                H=Counter(map(sum,ideal))
                assert [H[k] for k in range(d+1)]==target([scale]*m+w,flats)
                for v in ideal:
                    assert sum(v)==d or any(tuple(a+(k==i) for k,a in enumerate(v)) in ideal for i in range(3))
                    assert all(tuple(a-(k==i) for k,a in enumerate(v)) in ideal for i in range(3) if v[i])
                stats['casos']+=1;stats['volumen']+=len(ideal)
                stats['triples_con_dos_especiales']+=sum(len(L)==5 for L in flats)
    print(dict(stats))
if __name__=='__main__':run()
