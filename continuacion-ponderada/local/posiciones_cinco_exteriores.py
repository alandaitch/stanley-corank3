"""Enumera geometrías con cinco exteriores ordenados y cuatro anclas colineales."""
from itertools import combinations
from pathlib import Path
from collections import Counter

def generate():
    pairs={sum(1<<x for x in p) for p in combinations(range(5),2)}
    long=[i for i in range(32) if i.bit_count()>=3]
    def more(j,taken):
        yield tuple(taken)
        for k in range(j,len(long)):
            b=long[k]
            if all((b&q).bit_count()<=1 for q in taken):
                yield from more(k+1,taken+[b])
    for ls in more(0,[]):
        blocks=sorted(list(ls)+[q for q in pairs if not any((l&q)==q for l in ls)],key=lambda k:(-k.bit_count(),k))
        def cols(i,parts,anchors):
            if i==len(blocks):
                yield tuple(sorted([480]+[l for l in parts if l.bit_count()>=3]))
                return
            v=blocks[i]
            yield from cols(i+1,parts+[v],anchors)
            for j,old in enumerate(anchors):
                if old&v:continue
                nxt=anchors[:];nxt[j]|=v
                yield from cols(i+1,parts+[v|(32<<j)],nxt)
            if len(anchors)<4:
                yield from cols(i+1,parts+[v|(32<<len(anchors))],anchors+[v])
        for g in cols(0,[],[]):
            yield tuple(sorted((s.bit_count() for s in ls),reverse=True)),g

if __name__=='__main__':
    r=Path(__file__).parent;st=Counter()
    with (r/'incidencias_cinco_no_uniformes.dat').open('w') as a, (r/'incidencias_cinco_uniformes.dat').open('w') as b:
        for T,g in generate():
            st[T]+=1
            print(*g,file=a if T else b)
    print(dict(st),sum(st.values()))
