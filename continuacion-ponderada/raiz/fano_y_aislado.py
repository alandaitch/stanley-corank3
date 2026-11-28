"""Revisa el certificado de Fano y reconstruye todas las fibras sobre un punto aislado."""
import ast
from collections import Counter
from itertools import accumulate, combinations
from pathlib import Path
from random import Random

from dos_grupos_extremos import complete, rank_three
from recta_con_secante import core_boxes
from tres_rectas_libres import verifica_vector


def exact_covers():
    pairs = set(combinations(range(7),2))
    def extend(free,chosen):
        if not free:
            yield tuple(sorted(chosen))
            return
        i,j=min(free)
        for k in range(7):
            if k in (i,j):
                continue
            triple=tuple(sorted((i,j,k)))
            sides=set(combinations(triple,2))
            if sides<=free:
                yield from extend(free-sides,[*chosen,triple])
    return set(extend(pairs,[]))


def all_certificates():
    filename=Path(__file__).resolve().parents[1]/'hall'/'rev_fano_fondo.log'
    seen={}
    for ln in filename.read_text().splitlines():
        if not ln.startswith('Fano '):continue
        left,right=ln[5:].split(' pila ')
        lines=ast.literal_eval(left)
        path=ast.literal_eval(right)
        alive=set()
        prior_cuts=[]
        previous=None
        row_data=[]
        for q,word in path:
            parts=[{j for j in range(7) if mask>>j&1} for mask in word]
            assert q not in alive
            wanted=[set(L)&alive for L in lines if q in L and set(L)&alive]
            assert {frozenset(a) for a in parts} == {frozenset(a) for a in wanted}
            cuts=[set().union(*parts[:i]) for i in range(1,len(parts))]
            for old in prior_cuts:
                def valid(new):
                    # Vectores incrementales de cada diferencia de dos pesos consecutivos.
                    for threshold in range(7):
                        delta=sum(j>=threshold for j in new)-sum(j>=threshold for j in old)
                        if not 0<=delta<=int(previous>=threshold):return False
                    return True
                assert any(valid(new) for new in cuts)
            alive.add(q)
            row_data.append((q,parts))
            prior_cuts=cuts
            previous=q
        assert len(alive)==7
        assert lines not in seen
        seen[lines]=row_data
    assert set(seen)==exact_covers()
    return seen


def step(boxes,T,v,cuts):
    assert all(any(x<=c<=T-z for c in cuts) for x,_,z in boxes)
    return [(x,y+v,z) for x,y,z in boxes]+[(c,v,T-c) for c in cuts]


def test(linesA,rows,rng,units,stats):
    A=set(range(7));p=7;B=set(range(8,8+units));F=B|{p}
    lines0=list(linesA)
    used={ij for L in lines0 for ij in combinations(L,2)}
    def add(L):
        L=tuple(sorted(L));edges=set(combinations(L,2))
        if not (edges&used):
            lines0.append(L);used.update(edges)
    # Incluir secantes B+B tanto con p como con un punto de Fano.
    if units<=2 and rng.randrange(2):
        if len(B)==2:add((*B,p))
    else:
        for _ in range(3):
            if len(B)>=3:add(rng.sample(sorted(B),rng.randint(3,min(units,6))))
    for q in rng.sample(sorted(A|{p}),8):
        points=sorted(B|({p} if q!=p else set()))
        rng.shuffle(points)
        for i,j in zip(points[::2],points[1::2]):
            if rng.randrange(4):add((q,i,j))
    lines=complete(8+units,lines0)
    ws=sorted(rng.randint(2,14) for _ in A)+[rng.randint(2,32)]+[1]*units
    bw=[0]*8+[1]*units
    M=ws[p];T=units+M
    if rank_three(B,lines):
        local=[set(g)&B for g in lines if len(set(g)&B)>=2]
        boxes=core_boxes(units,local)
    else:
        boxes=[]
    if rank_three(F,lines):
        parts=[len(set(g)&B) for g in lines if p in g and set(g)&B]
        assert max(parts)<=2
        cuts=list(accumulate(parts))[:-1]
        boxes=step(boxes,units,M,cuts)
        # Dejar sobre el eje z un ancho anterior a la inserción de p.
        assert max(z for _,_,z in boxes)<=units-1
    bw[p]=M
    stats['monomios']+=verifica_vector(boxes,bw,lines)
    alive=F.copy()
    for q,groups in rows:
        actual=[set(g)&alive for g in lines if q in g and set(g)&alive]
        basal=[g for g in actual if g&F]
        assert all(not (g&A) for g in basal)
        special=next(g for g in basal if p in g)
        assert len(special)<=2
        parts=[sum(ws[j] for j in special)]+[len(g) for g in basal if g!=special]
        parts.extend(sum(ws[j] for j in g) for g in groups)
        assert sorted(parts)==sorted(sum(ws[j] for j in g) for g in actual)
        cuts=list(accumulate(parts))[:-1]
        if rank_three(alive|{q},lines):
            boxes=step(boxes,T,ws[q],cuts)
        else:
            assert not boxes
        T+=ws[q]
        alive.add(q)
        bw[q]=ws[q]
        stats['monomios']+=verifica_vector(boxes,bw,lines)
        stats['filas']+=1
    stats['espacios']+=1
    stats['sin_fondo']+=units==0


if __name__=='__main__':
    cert=all_certificates();r=Random(218038);st=Counter()
    for s,path in cert.items():
        for b in (0,1,2,r.randint(3,8)):
            test(s,path,r,b,st)
    print('cubiertas exactas',len(cert),dict(st))
