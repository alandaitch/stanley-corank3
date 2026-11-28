"""Construye el ideal completo con una o más rectas unitarias largas."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from rev_ponderada_masa_seis import add_line, target, ray_parts, row_cuts

rng=Random(721833)

def inicial(W,parts,ext):
    # Los triángulos consecutivos proporcionan la semilla explícita de estos ejemplos.
    width=sum(len(L)-2 for L in ext if len(L)>=4)
    if width>W-max(parts)-1:return None
    E={(x,y) for c in row_cuts(parts) for x in range(c) for y in range(W-c)}
    off=0;labels={};triples=0
    for L in sorted(ext,key=len,reverse=True):
        d=len(L)-2
        if d<2:
            triples+=(d==1)
            continue
        for x in range(d+1):
            for y in range(d-x+1):
                pos=(off+x,y)
                assert pos in E
                labels[pos]=d-x-y
        off+=d
    pool=[(x,y) for x,y in E if (x,y) not in labels and
          any(n in E for n in ((x+1,y),(x,y+1)))]
    sites=max(([v for v in pool if sum(v)%2==c] for c in (0,1)),key=len)
    assert len(sites)>=triples
    labels.update({v:1 for v in sites[:triples]})
    dist={}
    for x,y in sorted(E,key=sum,reverse=True):
        if labels.get((x,y),0):
            dist[x,y]=1+min(dist[v] for v in ((x+1,y),(x,y+1)) if v in E)
        else:
            dist[x,y]=0
        assert dist[x,y]==labels.get((x,y),0)
    return {(x,y,z) for (x,y),d in dist.items() for z in range(W-2-x-y-d)}

def geometria(case):
    lengths=[rng.randint(7,13)]
    if case%3==0:lengths.append(rng.randint(7,10))
    unit=sum(lengths)+rng.randint(6,14)
    doubles=rng.randint(5,10)
    w=[1]*unit+[2]*doubles
    if case%3:w+=[rng.choice([3,3,4])]
    lines=[];n=len(w);begin=0
    for v in lengths:
        add_line(lines,range(begin,begin+v));begin+=v
    for _ in range(1100):
        k=rng.choice((3,3,4,5))
        pts=rng.sample(range(n),k)
        if all(i<unit for i in pts) or sum(w[i] for i in pts)>6:continue
        add_line(lines,pts)
    for a,b in combinations(range(n),2):
        if not any({a,b}<=L for L in lines):lines.append(frozenset((a,b)))
    assert all(sum(w[j] for j in L)<=6 or all(w[j]==1 for j in L) for L in lines)
    return unit,w,lines,lengths

def solve(case):
    u,w,lines,lengths=geometria(case)
    alive={i for i,v in enumerate(w) if v<=2}
    removed=[]
    while len(alive)>u:
        pool=alive-set(range(u))
        t,q=min((ray_parts(i,alive,lines,w).count(4),i) for i in pool)
        removed.append(q)
        alive.remove(q)
    seq=removed[::-1]+[i for i,v in enumerate(w) if v>2]
    old_parts=None;total=critical=0
    for p in seq:
        prev=alive.copy();alive.add(p)
        N=sum(w[i] for i in prev)
        raw=sorted(ray_parts(p,alive,lines,w),reverse=True)
        parts=raw[1:]+raw[:1]
        if old_parts is None:
            ext=[L&prev for L in lines if p not in L and len(L&prev)>=2]
            ideal=inicial(N,parts,ext)
            if ideal is None:return None
        else:
            before=sum(old_parts)
            assert before+prev_w==N
            assert all(any(k<=j<=k+prev_w for j in row_cuts(parts)) for k in row_cuts(old_parts))
            critical+=parts.count(4)==old_parts.count(4)+1 and w[p]==prev_w==2
        cuts=row_cuts(parts)
        assert all(any(x<c and y<N-c for c in cuts) for x,y,z in ideal)
        ideal={(x,y,z+w[p]) for x,y,z in ideal}|{(x,y,z) for c in cuts for x in range(c) for y in range(N-c) for z in range(w[p])}
        h=target(alive,w,lines)
        hactual=Counter(map(sum,ideal))
        assert [hactual[i] for i in range(len(h))]==h and sum(h)==len(ideal)
        assert all(x+y+z==N+w[p]-3 or any(s in ideal for s in ((x+1,y,z),(x,y+1,z),(x,y,z+1))) for x,y,z in ideal)
        old_parts,prev_w=parts,w[p]
        total+=len(ideal)
    return max(lengths),len(lengths),total,critical

if __name__=='__main__':
    out=[]
    while len(out)<100:
        v=solve(len(out))
        if v:out.append(v)
    print('Espacios',len(out),'rectas unitarias largas',sum(v[1] for v in out),'longitud máxima',max(v[0] for v in out),'monomios',sum(v[2] for v in out),'bajadas críticas',sum(v[3] for v in out))
