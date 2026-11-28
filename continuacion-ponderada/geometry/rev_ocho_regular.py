"""Enumeración independiente por coberturas exactas de aristas y verificación simbólica."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path


def systems():
    edges=list(combinations(range(8),2)); pos={v:i for i,v in enumerate(edges)}
    candidates=[(sum(1<<p for p in triple),sum(1<<pos[uv] for uv in combinations(triple,2))) for triple in combinations(range(8),3)]
    per={j:[(mask,tri) for mask,tri in candidates if tri>>j & 1] for j in range(28)}
    def perfect(vertices,selected):
        if not vertices:
            yield selected;return
        root,*others=vertices
        for n in others:yield from perfect([i for i in others if i!=n],selected+[(root,n)])
    def exact(remaining,chosen):
        if not remaining:
            yield tuple(sorted(chosen));return
        j=(remaining & -remaining).bit_length()-1
        for mask,tri in per[j]:
            if (tri&remaining)==tri:yield from exact(remaining^tri,chosen+[mask])
    for match in perfect(list(range(8)),[]):
        rest=(1<<28)-1-sum(1<<pos[e] for e in match)
        marks={sum((1<<u)+(1<<v) for j,(u,v) in enumerate(match) if bits>>j&1) for bits in range(16)}
        for tri in exact(rest,[]):yield tri,marks


@cache
def compare(c,d):
    # El cono ordenado tiene origen (2,...,2) y ocho incrementos de sufijo.
    def eval_at(t,v):return v%2+sum(w for i,w in enumerate(t) if v>>(i+1)&1)
    baseline=eval_at((2,)*8,d)-eval_at((2,)*8,c)
    if baseline<0:return False
    for j in range(8):
        direction=[int(i>=j) for i in range(8)]
        if eval_at(direction,d)-d%2 < eval_at(direction,c)-c%2:return False
    return True


def main():
    allsys=dict(systems());expect={(tri,mark) for tri,marks in allsys.items() for mark in marks}
    stats=Counter(sistemas=len(allsys),firmas=len(expect));seen=set()
    fn=Path(__file__).resolve().parents[1]/'hall'/'ocho_regular_fondo.cert'
    for row in fn.read_text().splitlines():
        head,*steps=row.split(' / ');h=list(map(int,head.split()[1:]));tri=tuple(h[:8]);mark=h[8]
        assert (tri,mark) in expect and (tri,mark) not in seen;seen.add((tri,mark))
        alive=0;old=[];prev=None
        for step in steps:
            q,*cuts=map(int,step.split());bit=1<<q;assert not alive&bit
            groups=[];missing=((1<<8)-1)^bit
            for l in tri:
                if l&bit:
                    missing&=~l
                    if l&alive:groups.append(2*(l&alive))
            assert missing.bit_count()==1
            if missing&alive:groups.append(2*missing+int(bool(mark&bit)))
            assert sorted(groups)==sorted(v-u for u,v in zip([0]+cuts,cuts))
            for c in old:
                assert any(compare(c,v) and compare(v,c+2*prev) for v in cuts)
                stats['ventanas']+=1
            old=cuts;alive|=bit;prev=bit
        assert alive==255 and len(steps)==8
    assert seen==expect
    # Colas unitarias o binarias: recorremos todas las particiones hasta diez fondos.
    # En el origen no hay grupos previos de excepcionales y la proyección viene del núcleo.
    def words(n):
        if n==0:yield [];return
        for u in (1,2):
            if u<=n:
                for w in words(n-u):yield [u]+w
    for n in range(1,11):
        for m,eps,new in product(range(0,7),(0,1),(0,1)):
            for a in (2,3,17):
                for w in words(n-eps):
                    for v in words(n-new):
                        upper=m+eps;lo=m+a+new
                        lower=[lo]
                        for x in v:lower.append(lower[-1]+x)
                        lower=[x for x in lower if 0<x<m+a+n]
                        for x in w[:-1]:
                            upper+=x;assert any(upper<=c<=upper+a for c in lower)
                        stats['colas']+=1
    print(dict(stats))
if __name__=='__main__':main()
