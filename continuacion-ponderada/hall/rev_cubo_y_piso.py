"""Reconstruye un cubo de tres brazos y su cuarta clase, desde cada recta real."""
from collections import Counter
from itertools import accumulate,combinations,permutations,product
from functools import lru_cache
from bisect import bisect_right
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo

def row(points,center,lines):
    return tuple(L&points for L in lines if center in L and L&points)
def lower_order(groups,high,shift):
    vals=tuple(sorted(groups));distinct=tuple(sorted(set(vals)));st=tuple(vals.count(v) for v in distinct)
    @lru_cache(None)
    def go(state):
        if not any(state):return ()
        x=sum((s-t)*v for s,t,v in zip(st,state,distinct));j=bisect_right(high,x)
        for i,(n,v) in enumerate(zip(state,distinct)):
            if not n or j<len(high) and x+v>high[j]+shift:continue
            nxt=list(state);nxt[i]-=1;suf=go(tuple(nxt))
            if suf is not None:return (v,)+suf
        return None
    return go(st)
def make(space,w,b):
    H=set(range(4));core=set(range(4,len(w)));W=b*len(core);D=len(core)-3
    triples=[L for L in space if len(L)==3]
    count={i:sum(i in L and len(L&core)==2 for L in triples) for i in H}
    def hit(a,i,j):
        return next((T for T in a if any({i,j}|T<=L for L in space)),None)
    for p,q,r,s in permutations(H):
        if count[p]>count[q] or frozenset((q,r,s)) in space:continue
        ids=(q,r,s);gq=row(core,q,space)
        front=hit(gq,q,r);back=hit(gq,q,s);inter=[T for T in gq if T!=front and T!=back]
        n1=sum(len(T)==1 for T in inter);n2=len(inter)-n1
        lowparts=tuple(sum(w[z] for z in T) for T in row(core|{q,r,s},p,space))
        for pair_locs in combinations(range(n1+n2),n2):
            part=tuple((2 if j in pair_locs else 1)*b for j in range(n1+n2))
            g1=len(front or ())*b;g2=len(back or ())*b
            high=tuple(accumulate((w[r]+g1,*part)))
            low=lower_order(lowparts,high,w[q])
            if low is None:continue
            qparts=((g1,) if g1 else ())+part+((g2,) if g2 else ())
            break
        else:continue
        break
    else:raise AssertionError('ninguna cuarta clase')
    walls=[]
    for z,i in enumerate(ids):
        other=[j for j in range(3) if z!=j];u,v=(ids[j] for j in other)
        gi=row(core,i,space)
        if i==q:parts=qparts
        else:
            a=hit(gi,i,u);c=hit(gi,i,v)
            parts=tuple(len(x)*b for x in (([a] if a else [])+[T for T in gi if T!=a and T!=c]+([c] if c else [])))
        walls.append(tuple(accumulate(parts))[:-1])
    # Núcleo homogéneo. Conservamos un color de cada terna de hijos.
    top=[(x,y,D-x-y) for x in range(D+1) for y in range(D-x+1)]
    nt=sum(T<=core for T in triples)
    movable=[a for a in top if (a[0]+2*a[1])%3];assert len(movable)>=nt
    erased=set(movable[:nt]);wt=[w[i] for i in ids]
    cubes=[tuple((a[i]+1)*b+wt[i] for i in range(3)) for a in top if a not in erased]
    for i in range(3):
        other=[j for j in range(3) if j!=i];j,k=other
        for a in walls[i]:
            box=wt.copy();box[j]+=a;box[k]+=W-a;cubes.append(tuple(box))
    for i,j in combinations(range(3),2):
        k=3-i-j;g=len(hit(row(core,ids[i],space),ids[i],ids[j]) or ())*b
        box=wt.copy();box[k]+=W-g;cubes.append(tuple(box))
    cubes.append(tuple(wt))
    V=W+sum(wt);lc=tuple(accumulate(low))[:-1];n=sum(w)
    for x,y,z in cubes:assert any(y<=a<=V-z for a in lc)
    boxes=[(x+w[p],y,z) for x,y,z in cubes]+[(w[p],a,V-a) for a in lc]
    maxima={v for v in set(boxes) if not any(v!=u and all(j<=k for j,k in zip(v,u)) for u in boxes)}
    assert all(sum(t)==n for t in maxima);height={}
    for X,Y,Z in maxima:
        for x in range(X):
            for y in range(Y):height[x,y]=max(height.get((x,y),0),Z)
    delta=Counter()
    for (x,y),z in height.items():delta[x+y]+=1;delta[x+y+z]-=1
    h=list(accumulate(delta[t] for t in range(n-2)));assert h==hgeo(space,w)
    return sum(h),len(maxima)
def main():
    r=Random(814238);stats=Counter()
    for trial in range(150):
        m=r.randrange(5,13);b=r.randint(1,8);w=[r.randint(1,10) for _ in range(4)]+[b]*m
        triples=[];edges=set();poss=list(combinations(range(4+m),3));r.shuffle(poss)
        if trial%3==0:poss.sort(key=lambda z:sum(x<4 for x in z),reverse=True)
        for z in poss:
            used=set(combinations(z,2))
            if used.isdisjoint(edges) and r.randrange(2):triples.append(z);edges|=used
        h,t=make(lineas_completas(4+m,triples),w,b)
        stats.update(espacios=1,monomios=h,maximales=t,con_triple_excepcional=int(any(max(z)<4 for z in triples)))
    print(dict(stats))
if __name__=='__main__':main()
