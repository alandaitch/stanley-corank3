"""Pisos en rangos 2 y 3, con incidencia independiente y control del numerador."""
from collections import Counter
from itertools import combinations, accumulate, product
from random import Random

rng = Random(62863)

def add_line(lines, points):
    block=frozenset(points)
    if any(len(old & block)>1 for old in lines): return
    lines.append(block)

def geometry(size,rank_two_core):
    n=size
    u=rng.randrange(3,min(8,n-2))
    if rank_two_core: u=min(5,u)
    weights=[1]*u+[2]*(n-u)
    if rng.randrange(3)!=0:
        for j in range(rng.randrange(1,min(4,n-u))): weights[-1-j]=rng.choice([3,3,4])
    lines=[]
    if rank_two_core:add_line(lines,range(u))
    # Las unitarias restantes están en posición general, para calcular la semilla sin SAT.
    for _ in range(900):
        sample=rng.sample(range(n),rng.choice([3,3,3,4,5]))
        if sum(weights[j] for j in sample)>6:continue
        if sum(j<u for j in sample)>2:continue
        add_line(lines,sample)
    for i,j in combinations(range(n),2):
        if weights[i]+weights[j]>6:return None
        if not any({i,j}<=cl for cl in lines):
            lines.append(frozenset([i,j]))
    return weights,lines

def ray_parts(point,available,lines,weights):
    return [sum(weights[i] for i in L & available if i!=point)
            for L in lines if point in L and len(L & available)>1]

def order(parts):
    return sorted(parts,key=lambda a:(a!=4,a!=2,a))

def row_cuts(parts):
    return list(accumulate(parts))[:-1]

def is_rank_three(alive,lines):
    return not any(alive<=L for L in lines)

def target(alive,weights,lines):
    W=sum(weights[j] for j in alive)
    # Entradas de (1-y)^3 H hasta el grado máximo W-3, por Mobius en el retículo.
    num=[1]+[0]*(W-3)
    through=Counter()
    for line in lines:
        cl=line&alive
        if len(cl)<2:continue
        through.update(cl)
        start=W-sum(weights[i] for i in cl)
        if start<len(num):num[start]-=1
    for i in alive:
        start=W-weights[i]
        if start<len(num):num[start]+=through[i]-1
    for _ in range(3):num=list(accumulate(num))
    return num

def solve(weights,lines):
    U={i for i,x in enumerate(weights) if x==1}
    H=[i for i,x in enumerate(weights) if x>=3]
    alive={i for i,x in enumerate(weights) if x<=2}
    history=[]
    while alive-U:
        t,q=min((ray_parts(q,alive,lines,weights).count(4),q) for q in alive-U)
        row=order(ray_parts(q,alive,lines,weights))
        history.append((q,row,t))
        alive.remove(q)
    if is_rank_three(U,lines):
        d=len(U)-3
        ideal={(x,y,z) for x in range(d+1) for y in range(d+1-x) for z in range(d+1-y-x)}
    else:ideal=set()
    stages=list(reversed(history))
    for p in H:stages.append((p,None,None))
    old=None;windows=rects=drop=seams=0
    for q,parts,t in stages:
        prev=alive.copy()
        alive.add(q)
        if parts is None:
            parts=sorted(ray_parts(q,alive,lines,weights))
        if not is_rank_three(alive,lines):continue
        cuts=row_cuts(parts)
        assert cuts
        W=sum(weights[i] for i in prev)
        if old is not None:
            q0,old_cuts,t0=old
            for c in old_cuts:
                assert any(c<=v<=c+weights[q0] for v in cuts),(weights,prev,c,parts)
                windows+=1
            drop+=int(t is not None and t0==t-1)
        if ideal:
            assert all(any(x+1<=c and y+1<=W-c for c in cuts) for x,y,z in ideal)
        rects+=len(cuts)
        base={(x,y,z) for c in cuts for x in range(c) for y in range(W-c) for z in range(weights[q])}
        ideal=base | {(x,y,z+weights[q]) for x,y,z in ideal}
        tally=Counter(map(sum,ideal))
        hs=target(alive,weights,lines)
        assert hs==[tally[i] for i in range(len(hs))]
        assert len(ideal)==sum(hs)
        for x,y,z in ideal:
            if x+y+z<len(hs)-1:
                assert any(v in ideal for v in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
                seams+=1
        old=(q,cuts,t)
    return windows,rects,drop,seams

def main():
    total=[0]*4
    count=0
    while count<420:
        data=geometry(rng.randint(9,16),count%5==0)
        if data is None:continue
        new=solve(*data)
        total=[a+b for a,b in zip(total,new)]
        count+=1
    print(f'Espacios {count}, ventanas {total[0]}, rectángulos {total[1]}, bajadas críticas {total[2]}, monomios inferiores {total[3]}')

if __name__=='__main__':main()
