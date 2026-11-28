"""Control autónomo de las palabras con dos anclas dobles y sus núcleos."""
from collections import Counter
from gzip import open as gzopen
from itertools import combinations
from pathlib import Path

def normal(model):
    return tuple(sorted(tuple(sorted(tuple(sorted(e)) for e in block)) for block in model))

def verify_words(path):
    keys=set()
    prefixes=0
    with gzopen(path,'rt') as stream:
        for line in stream:
            n,*tail=map(int,line.split())
            edges=list(combinations(range(n),2))
            a,b,c,d=tail[:4]
            blocks=[(edges[a],edges[b]),(edges[c],edges[d])]
            assert all(len(set(pair[0]+pair[1]))==4 for pair in blocks)
            rem={edges[k] for k in (a,b,c,d)}
            assert len(rem)==4
            blocks.extend((e,) for e in edges if e not in rem)
            steps=tail[4:]
            assert len(set(steps))==len(steps)==len(blocks) and max(steps)<len(blocks) and min(steps)>=0
            active=set()
            for idx in steps:
                active.update(blocks[idx])
                for j in range(1,n):
                    # Probar todos los rayos extremos del cono de orden.
                    row=[sum((i,v) in active for v in range(i+1,j+1)) for i in range(n)]
                    assert all(row[i]-row[i+1] in range(1+int(i+1<=j)) for i in range(n-1))
                prefixes+=1
            key=(n,normal(blocks[:2]))
            assert key not in keys
            keys.add(key)
    return keys,prefixes

def occupations(h,model,keys):
    tested=0
    for mask in range(1<<h):
        remaining=True
        # En cada hueco presente representamos DOS ordinarios.
        # Sólo uno puede resultar necesario en la lista reducida.
        ordered=[]
        for i in range(h):
            if mask>>i&1:ordered.extend((-(2*i+1),-(2*i+2)))
            ordered.append(i)
        ordered.extend((-100,-101))
        for first in range(h):
            seq=[first]+[x for x in ordered if x!=first]
            pos={x:i for i,x in enumerate(seq)}
            retained=set(range(h))
            for pair in model:
                early=sorted(min(pos[x] for x in e) for e in pair)
                middle=seq[early[0]+1:early[1]]
                if middle and max(middle)<0:retained.add(middle[-1])
            core=[v for v in seq if v in retained]
            relabel={v:i for i,v in enumerate(core)}
            key=(len(core),normal([[(relabel[x],relabel[y]) for x,y in blk] for blk in model]))
            if key not in keys:continue
            # Revisar, uno por uno, el prerrequisito de la inserción.
            for z in (z for z in seq if z not in retained):
                left=[v for v in core if pos[v]<pos[z]]
                right=[v for v in core if pos[v]>pos[z]]
                if left and right:
                    for b in model:
                        openers={min(e,key=pos.get) for e in b}
                        assert openers!={left[-1],right[0]}
                core=left+[z]+right
            assert core==seq
            remaining=False;break
        assert not remaining
        tested+=1
    return tested

def main():
    path=Path(__file__).resolve().parents[1]/'local'/'cert_dos_anclas.txt.gz'
    keys,prefixes=verify_words(path)
    stats=Counter()
    for h in range(4,8):
        V=set(range(h));edges=list(combinations(range(h),2))
        paired=[(u,v) for u,v in combinations(edges,2) if set(u).isdisjoint(v)]
        for model in combinations(paired,2):
            if set(model[0])&set(model[1]):continue
            used={i for block in model for eg in block for i in eg}
            if used!=V:continue
            stats[h]+=occupations(h,model,keys)
    print('palabras',len(keys),'prefijos',prefixes,'perfiles por tamaño',dict(stats),'total',sum(stats.values()))
if __name__=='__main__':main()
