"""Arma componentes sucesivas sobre el mismo fondo, con triples mixtas genuinas."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations
from pathlib import Path
from random import Random
from dos_grupos_extremos import complete, rank_three
from recta_con_secante import core_boxes
from tres_rectas_libres import verifica_vector


def regular_rows():
    path=Path(__file__).resolve().parents[1]/'hall'/'ocho_regular_fondo.cert'
    groups=defaultdict(dict)
    for line in path.read_text().splitlines():
        h,*rows=line.split(' / ')
        *masks,flag=map(int,h.split()[1:])
        groups[tuple(masks)][flag]=[list(map(int,k.split())) for k in rows]
    return list(groups.items())


def sample(rng,lib,b,nblocks):
    weights=[1]*b; B=set(range(b)); longlines=[];pairs=set()
    def add(line):
        line=tuple(sorted(line));ed=set(combinations(line,2))
        if ed&pairs:return False
        pairs.update(ed);longlines.append(line);return True
    for _ in range(b):
        if b>=3:add(rng.sample(sorted(B),rng.randrange(3,min(b,6)+1)))
    arms=[]
    for j in range(nblocks):
        isregular=(j%2==rng.randrange(2))
        n=8 if isregular else rng.randint(2,6)
        off=len(weights);A=list(range(off,off+n));G=set(A)
        w=sorted(rng.randint(2,10) for _ in range(n));weights+=w
        if isregular:
            masks,tables=rng.choice(lib)
            for m in masks:assert add([A[k] for k in range(n) if m>>k&1])
            tag=0
            for i,k in combinations(range(n),2):
                if (A[i],A[k]) not in pairs and b and rng.randrange(4):
                    assert add((A[i],A[k],rng.choice(sorted(B))))
                    tag+=(1<<i)+(1<<k)
            rows=tables[tag]
        else:
            possible=[T for T in combinations(sorted(G|B),3) if len(set(T)&G)>=2]
            rng.shuffle(possible)
            for tri in possible:
                if rng.randrange(3):add(tri)
            rows=[[i] for i in range(n)]
        mix=[(p,x,y) for p in A for x,y in combinations(sorted(B),2)]
        rng.shuffle(mix)
        for tri in mix:
            if rng.randrange(3):add(tri)
        arms.append((A,isregular,rows))
    all_lines=complete(len(weights),longlines)
    active=B.copy();ws=[1]*b+[0]*(len(weights)-b);prefix=[];boxes=[]
    if rank_three(B,all_lines):
        boxes=core_boxes(b,[set(l)&B for l in all_lines if len(set(l)&B)>=2])
    stats=Counter()
    for A,regular,rows in arms:
        G=set(A)
        for row in rows:
            index,*codes=row;q=A[index];u=weights[q]
            groups=[set(l)&active for l in all_lines if q in l and set(l)&active]
            prior=set(prefix)
            assert all(len(g)==1 for g in groups if g&prior)
            local=[g for g in groups if not g&prior]
            if regular:
                parts=[];previous=0
                for code in codes:
                    m=code//2
                    parts.append({A[i] for i in range(8) if (m^previous)>>i&1})
                    previous=m
                # En el prefijo se identifican los puntos excepcionales por sus máscaras.
                ordered=[next(g for g in local if g&G==part) for part in parts]
                tail=[g for g in local if g<=B]
                rng.shuffle(tail);ordered+=tail
            else:
                ordered=sorted(local,key=lambda g:-sum(weights[p] for p in g))
                if len(ordered)>2:ordered=[ordered[0],*ordered[2:],ordered[1]]
            seq=[{v} for v in prefix]+ordered
            assert {frozenset(g) for g in seq}=={frozenset(g) for g in groups}
            T=sum(ws);cuts=list(accumulate(sum(weights[v] for v in part) for part in seq))[:-1]
            assert all(any(x<=t<=T-z for t in cuts) for x,_,z in boxes)
            if rank_three(active|{q},all_lines):
                boxes=[(x,y+u,z) for x,y,z in boxes]+[(c,u,T-c) for c in cuts]
            ws[q]=u;active.add(q)
            if q==A[rows[-1][0]]:
                if regular:
                    delta=sum(len(g&B) for g in ordered if g&G)
                    assert delta<=1
                    prefix += [q]+[v for g in ordered if g&G for v in sorted(g&G)]
                    stats['terminaciones_con_unidad']+=delta>0
                else:
                    prefix+=A
                    stats['terminaciones_por_peso']+=1
            stats['filas']+=1
        stats['componentes']+=1
        stats['monomios']+=verifica_vector(boxes,ws,all_lines)
    stats['espacios']+=1
    return stats


if __name__=='__main__':
    rng=Random(1814244);lib=regular_rows();total=Counter()
    for i in range(96):
        total.update(sample(rng,lib,i%10,2+i%3))
    print(dict(total))
