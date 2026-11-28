"""Reconstruye espacios con una recta arbitrariamente pesada y una clase de peso tres."""
from collections import Counter
from itertools import combinations
from random import Random
from fondo_libre_masa_seis import inicial
from rev_ponderada_masa_seis import add_line,ray_parts,row_cuts,target

rng=Random(955812)

def sample(i):
    lunit=rng.randrange(0,11)
    outside=rng.randrange(14,21)
    L=set(range(lunit))
    w=[1]*(lunit+outside)
    for j in range(0 if i%4==0 else rng.randint(2,5)):
        L.add(len(w));w.append(2)
    if i%4 in (2,3):L.add(len(w));w.append(3)
    for _ in range(rng.randint(3,8)):w.append(2)
    if i%4 in (0,1,3):w.append(3)
    allpts=set(range(len(w)));lines=[]
    if len(L)>=2:add_line(lines,L)
    extra=set(range(lunit,lunit+rng.randint(7,11)))
    add_line(lines,extra)
    for _ in range(900):
        pts=rng.sample(range(len(w)),rng.choice((3,3,4,5)))
        if sum(w[j] for j in pts)<=6:add_line(lines,pts)
    for x,y in combinations(range(len(w)),2):
        if not any({x,y}<=line for line in lines):lines.append(frozenset((x,y)))
    assert all(sum(w[p] for p in line)<=6 for line in lines if line!=L and any(w[q]>1 for q in line))
    def reg(p,S):
        return [sum(w[j] for j in line&S if j!=p) for line in lines if p in line and line!=L and len(line&S)>1]
    U={j for j in allpts if w[j]==1}
    lseq=sorted(L-U,key=lambda p:(-reg(p,U|{p}).count(4),w[p]))
    rest=allpts-U-L
    heavy=[p for p in rest if w[p]>=3]
    spare=heavy.pop() if not lseq or w[lseq[-1]]<3 else None
    db={p for p in rest if w[p]==2}
    seed=U|L|({spare} if spare is not None else set())
    S=seed|db
    rseq=[]
    while db:
        p=min(db,key=lambda j:(ray_parts(j,S,lines,w).count(4),j))
        rseq.append(p);db.remove(p);S.remove(p)
    seq=lseq+([spare] if spare is not None else [])+rseq[::-1]+heavy
    alive=U.copy();ideal=None;tested=0
    for p in seq:
        prev=alive.copy();alive.add(p);N=sum(w[j] for j in prev)
        if p in L:
            g=sum(w[j] for j in L&prev)
            raw=sorted(([g] if g else [])+reg(p,alive),reverse=True)
            parts=raw[1:]+raw[:1]
        else:
            raw=sorted(ray_parts(p,alive,lines,w),reverse=True)
            parts=raw[1:]+raw[:1]
        cuts=row_cuts(parts)
        if ideal is None:
            ext=[line&U for line in lines if p not in line and len(line&U)>=2]
            ideal=inicial(N,parts,ext)
            if ideal is None:return None
        assert all(any(x<v and y<N-v for v in cuts) for x,y,z in ideal)
        ideal={(x,y,z+w[p]) for x,y,z in ideal}|{(x,y,z) for v in cuts for x in range(v) for y in range(N-v) for z in range(w[p])}
        h=target(alive,w,lines);actual=Counter(map(sum,ideal))
        assert len(ideal)==sum(h) and [actual[k] for k in range(len(h))]==h
        assert all(x+y+z==N+w[p]-3 or any(v in ideal for v in ((x+1,y,z),(x,y+1,z),(x,y,z+1))) for x,y,z in ideal)
        tested+=len(ideal)
    return tested,sum(w[j] for j in L),len(extra),lunit

if __name__=='__main__':
    data=[]
    while len(data)<80:
        result=sample(len(data))
        if result:data.append(result)
    print('Espacios',len(data),'masa máxima de la recta',max(x[1] for x in data),'monomios',sum(x[0] for x in data),'rango de unidades iniciales',min(x[3] for x in data),max(x[3] for x in data))
