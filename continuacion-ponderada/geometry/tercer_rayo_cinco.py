"""Construye las marcas explícitas cuando falla una condición lateral de tamaño cinco."""
from collections import Counter
from itertools import accumulate, combinations
from math import comb
from random import Random
from tercer_rayo_cuatro import vertices, desplazar


def blocks(rs, principal, rng):
    ray = []
    count = 0
    for g in rs:
        ray.append(list(range(count,count+g)))
        count += g
    taken = {pair for group in ray for pair in combinations(group,2)}
    base = [r[0] for r in rng.sample(ray,principal)]
    taken.update(combinations(sorted(base),2))
    result = [principal]
    n=sum(g>=5 for g in rs)
    for size, amount in ((8,n//8),(7,n//4),(6,n//4),(5,n//3),(4,2*n),(3,2*n)):
        for _ in range(amount):
            for attempt in range(120):
                new = sorted(rng.choice(r) for r in rng.sample(ray,size))
                pairs = set(combinations(new,2))
                if pairs.isdisjoint(taken):
                    taken.update(pairs);result.append(size);break
    assert len(taken)==sum(comb(l,2) for l in rs+result)
    return result


def empaquetar(hs):
    if not hs:return []
    parts=[(h+2,[(idx,h+2,0,0)]) for idx,h in enumerate(hs)]
    while len(parts)>=3:
        group=parts[-3:]
        del parts[-3:]
        level=2+sum(d-2 for d,_ in group)
        parts.append((level,vertices(level,group)))
    return vertices(sum(hs)+5,parts)


def solve(rs, sizes, stats):
    W=sum(rs);r,B=rs[:2];H=max(sizes);V=W-r;U=W-H
    count=sum(g>=5 for g in rs)
    ext_dom = H>=r
    T=sum(max(0,z-4) for z in sizes)-(H-4 if ext_dom else 0)
    if T>4*count-(r+5 if ext_dom else 9):return
    dominant=H>=3*U if ext_dom else 7*r>=3*W
    if dominant:return
    pending=sizes.copy()
    placed=[]
    if ext_dom:
        pending.remove(H);placed=[(-1,H-2,0,0)]
    longer=[w for w in pending if w>=7]
    paid=sum(w-4 for w in longer)
    offset=H-1 if ext_dom else 0
    assert W-r-1-offset>=paid+5
    placed.extend(desplazar(empaquetar([w-4 for w in longer]),offset,0))
    cuts=list(accumulate(rs))[:-1]
    width=cuts[-1]
    ceilings=[]
    s=0
    for x in range(width):
        while cuts[s]<=x:s+=1
        ceilings.append(W-cuts[s])
    board={(x,y) for x,end in enumerate(ceilings) for y in range(end)}
    occupied=set()
    holes=set()
    for _,d,a,b in placed:
        v={(a+i,b+j) for i in range(d+1) for j in range(d+1-i)}
        assert v<=board and not v&occupied
        occupied.update(v)
        holes.update((a+i,b+j) for i in range(d) for j in range(d-i))
    free=board-occupied
    cost=Counter(pending)
    area=len(free)
    delta=18*W+45*T+(18*H+9 if ext_dom else 0)+33
    assert area>=delta
    grid={(i,j):[] for i in range(4) for j in range(4)}
    for x,y in free:
        if all((x+i,y+j) in free for i in range(4) for j in range(4)):
            grid[x%4,y%4].append((x,y))
    pool=max(grid.values(),key=len)
    for length in (3,4,5,6):
        left=cost[length]
        while left:
            a,b=pool.pop()
            if length==3:
                offsets=[(dx,dy) for dx in (0,2) for dy in range(4)]
            elif length==4:
                offsets=[(dx,dy) for dx in (0,2) for dy in (0,2)]
            else:offsets=[(0,0)]
            for dx,dy in offsets[:left]:
                for i in range(length-2):
                    for j in range(length-2-i):holes.add((a+dx+i,b+dy+j))
            left-=min(left,len(offsets))
    distances={}
    for x,y in sorted(holes,key=sum,reverse=True):
        options=[distances.get(v,0) for v in ((x+1,y),(x,y+1)) if v in board]
        assert options
        distances[x,y]=1+min(options)
    hist=Counter(distances.values())
    expect=Counter()
    for l in sizes:
        for d in range(1,l-1):expect[d]+=l-1-d
    assert hist==expect
    stats['geometrias']+=1
    stats['principal_exterior']+=ext_dom
    stats['celdas']+=len(board)
    stats['triangulos']+=len(placed)
    stats['huecos_de_distancia_positiva']+=len(distances)


if __name__=='__main__':
    rng=Random(25101)
    stats=Counter()
    for i in range(20):
        n=rng.randint(66,80)
        r=rng.randint(7,12) if i%2 else rng.randint(23,39)
        B=rng.randint(5,r)
        rs=[r,B]+[5]*(n-2)+[1]*(10+rng.randrange(18))
        H=rng.randint(26,50) if i%2 else rng.randint(10,19)
        ls=blocks(rs,H,rng)
        solve(rs,ls,stats)
    print(dict(stats))
