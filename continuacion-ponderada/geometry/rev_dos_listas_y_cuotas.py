"""Comprobaciones por soportes de rango completo y unión explícita de cajas."""
from itertools import combinations, product, accumulate
from collections import Counter
from math import gcd
from random import Random


def complete(n,long):
    pairs = set(combinations(range(n),2))
    result = []
    for ids in long:
        line=frozenset(ids)
        own=set(combinations(sorted(line),2))
        assert len(line)>=3 and own<=pairs
        pairs-=own
        result.append(line)
    return result+[frozenset(e) for e in pairs]


def compare(weights,flats,boxes):
    n=len(weights);W=sum(weights)
    points=set()
    for g in boxes:
        assert len(g)==3 and min(g)>0 and sum(g)==W
        points.update(product(*(range(z) for z in g)))
    # La base de lectura anula posibles acarreos de coeficientes con signo.
    B=max(5**n,9*len(points))+2
    inferred=Counter(map(sum,points))
    numerical=sum(c*B**i for i,c in inferred.items())*(1-B)**3
    powers=[B**w for w in weights]
    lines=[sum(1<<i for i in L) for L in flats]
    expected=0
    for mask in range(1<<n):
        if all(mask & ~flat for flat in lines):
            term=1
            for j,weight in enumerate(powers):
                term*=1-weight if mask>>j&1 else weight
            expected+=term
    # Cada coeficiente de N tiene módulo ≤3^n. El otro numerador tiene cota 8·|ideal|.
    assert numerical==expected
    return len(points)


def rational(points):
    def cross(p,q):
        a,b,c=p;d,e,f=q
        v=(b*f-c*e,c*d-a*f,a*e-b*d)
        div=gcd(*v)
        return tuple(t//div * (1 if next(z for z in v if z)>0 else -1) for t in v)
    return set(frozenset(i for i,p in enumerate(points) if sum(t*u for t,u in zip(v,p))==0)
               for v in {cross(p,q) for p,q in combinations(points,2)})


def path_ok(limits,a,b):
    old,new=limits
    for t in new[1:-1]:
        matches=[s for s in old[1:-1] if t<=s<=t+1]
        if not any((s>=old[a+1])==(t>=new[b+1]) for s in matches):return False
    return True


def quotas(points,rows,marks,paths,required):
    flats=rational(points);n=len(points)
    limits=[list(accumulate(v,initial=0)) for v in rows]
    for i in range(len(rows)-1):
        for a,b in zip(paths[i],paths[i+1]):
            assert path_ok(limits[i:i+2],a,b)
    opts=[(j,) for j in range(len(rows[0]))]
    for i in range(len(rows)-1):
        opts=[p+(j,) for p in opts for j in range(len(rows[i+1]))
              if path_ok(limits[i:i+2],p[-1],j)]
    inventories={p:Counter(rows[i][j] for i,j in enumerate(p)) for p in opts}
    required=[Counter(x) for x in required]
    assert not any(all(len(set(level))==len(level) for level in zip(*family))
                   for family in product(*[[p for p in opts if inventories[p]==quota]
                                            for quota in required]))
    volume=0
    for a,b in ((1,1),(1,3),(2,1),(3,2),(11,2),(5,7)):
        wg=[b]*n
        for idx,value in marks.items():wg[idx]=value(a,b)
        W=sum(wg);boxes=[]
        for i,(row,ids) in enumerate(zip(rows,paths),1):
            lengths=[b*g for g in row]
            for part,idx in zip(ids,marks):lengths[part]+=wg[idx]-b
            total=sum(lengths)
            assert total==W-i*b
            for cut in list(accumulate(lengths))[:-1]:
                boxes.append((cut,total-cut,i*b))
        volume+=compare(wg,flats,boxes)
    return volume


def native(lis,w,lines):
    pre=list(accumulate((w[x] for x in lis),initial=0))
    result=[]
    for i,x in enumerate(lis):
        after=lis[i+1:]
        groups=[]
        for y in after:
            block=next(line for line in lines if {x,y}<=line)
            if block not in groups:groups.append(block)
        parts=[sum(w[y] for y in after if y in block) for block in groups]
        for cut in list(accumulate(parts))[:-1]:
            result.append((pre[i+1],cut,pre[-1]-pre[i+1]-cut))
    return result


def dual_list(a,b,w,ls):
    P=list(accumulate((w[x] for x in a)));Q=list(accumulate((w[x] for x in b)))
    W=sum(w);rr=[]
    for i,x in enumerate(a):
        rr.append([])
        for j,y in enumerate(b):
            line=next(L for L in ls if {x,y}<=L)
            h=sum(w[z] for z in a[i+1:]+b[j+1:] if z not in line)
            rr[i].append(h)
            if (i and rr[i-1][j]<h) or (j and rr[i][j-1]<h):return None
    boxes=[(x,y+Q[-1],z) for x,y,z in native(a,w,ls)]
    boxes.extend((x+P[-1],y,z) for y,x,z in native(b,w,ls))
    for i in range(len(a)):
        for j in range(len(b)):
            if rr[i][j] and P[i]+Q[j]+rr[i][j]==W:boxes.append((P[i],Q[j],rr[i][j]))
    # Verificamos cada altura incluso cuando su celda no aporta caja maximal.
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            assert max([0]+[z for X,Y,z in boxes if X>=x and Y>=y])==rr[i][j]
    return compare(w,ls,boxes)


def examples():
    P=[(0,0,1),(1,0,1),(0,1,1),(1,0,0),(0,1,0),(1,2,0)]
    rows=[(2,1,1,1),(2,1,1),(1,1,1)]
    v=quotas(P,rows,{3:lambda a,b:a,4:lambda a,b:a},[(0,1)]*3,[[2,1,1]]*2)
    Q=[(0,1,1),(2,2,1),(4,2,1),(1,1,1),(3,1,1),(1,0,0),(0,1,0),(1,1,0),(1,-1,0),(2,1,0)]
    rows=[(1,3,1,1,1,2),(1,2,1,1,1,2),(1,2,1,1,1,1),(2,1,1,1,1),(2,1,1,1)]
    marks={5:lambda a,b:a,8:lambda a,b:2*b,6:lambda a,b:a+b}
    v+=quotas(Q,rows,marks,[(2,3,4),(2,3,5),(1,2,5),(0,1,4),(0,1,3)],
              [[1,1,2,2,3],[1,1,1,1,2],[1,1,1,1,1]])
    print('Dos ejemplos racionales con cuotas distintas, 12 ideales y',v,'monomios.')
    rng=Random(8944);stats=Counter()
    for rep in range(210):
        n=rng.randint(6,11);m=rng.randrange(2,n-1);a=list(range(m));b=list(range(m,n))
        used=set();ll=[]
        for _ in range(45):
            block=[]
            for group in (a,b):
                k=rng.randrange(min(5,len(group))+1)
                start=rng.randrange(len(group)-k+1)
                block+=group[start:start+k]
            pairs=set(combinations(block,2))
            if len(block)>=3 and used.isdisjoint(pairs):
                used.update(pairs);ll.append(block)
        ls=complete(n,ll)
        if max(map(len,ls))==n:continue
        w=[rng.randint(1,7) for _ in range(n)]
        v=dual_list(a,b,w,ls)
        if v is None:
            stats['monotonía rechazada']+=1
        else:
            stats['espacios aceptados']+=1
            stats['monomios']+=v
    print(dict(stats))


if __name__=='__main__':examples()
