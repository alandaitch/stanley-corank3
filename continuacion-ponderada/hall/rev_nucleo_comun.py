"""Pilas locales concretas sobre el mismo núcleo, con dos o tres brazos."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo

def prefixes(items):
    if not items:yield ();return
    for a in set(items):
        v=list(items);v.remove(a)
        for tail in prefixes(tuple(v)):yield (a,)+tail

def local(F,external,axis,space,w,core):
    others=list({0,1,2}-{axis});full=set(external)|F;W=sum(w[i] for i in full)
    @lru_cache(None)
    def stack(rest,prev):
        alive=F|set(rest)
        if not rest:return () if not prev or all(any(u[others[0]]<=c<=sum(w[i] for i in F)-u[others[1]] for c in prev) for u in core) else None
        for p in rest:
            after=alive-{p};total=sum(w[i] for i in after)
            groups=[sum(w[j] for j in L&after) for L in space if p in L and L&after]
            for parts in prefixes(tuple(groups)):
                cs=tuple(accumulate(parts))[:-1]
                if prev and not all(any(u<=v<=u+w[p] for v in prev) for u in cs):continue
                tail=stack(tuple(sorted(set(rest)-{p})),cs)
                if tail is not None:return ((p,cs,total),)+tail
        return None
    rows=stack(tuple(sorted(external)),())
    if rows is None:return None
    ideal=[];individual=[];mass=0
    for p,cs,total in rows:
        mass+=w[p];individual.append(mass)
        for c in cs:
            box=[0]*3;box[axis]=mass;box[others[0]]=c;box[others[1]]=total-c
            ideal.append(tuple(box))
    for t in core:
        box=list(t);box[axis]+=mass;ideal.append(tuple(box))
    assert all(sum(u)==W for u in ideal)
    return ideal,individual
def volumeboxes(boxes,W):
    height={}
    for X,Y,Z in boxes:
        assert min(X,Y,Z)>0 and X+Y+Z==W
        for x in range(X):
            for z in range(Z):height[x,z]=max(height.get((x,z),0),Y)
    d=Counter()
    for (x,z),y in height.items():d[x+z]+=1;d[x+z+y]-=1
    return list(accumulate(d[i] for i in range(W-2)))
def sample(r,rank,arms):
    m=r.randint(3,7);b=r.randint(1,4)
    F=set(range(m));w=([b]*m if rank==3 else [r.randint(1,5) for _ in F])
    exclusive=[]
    for _ in range(arms):
        s=r.randint(1,3);exclusive.append(set(range(len(w),len(w)+s)));w.extend(r.randrange(1,7) for _ in range(s))
    used=set();longs=[]
    def put(z):
        es=set(combinations(sorted(z),2))
        if used&es:return False
        used.update(es);longs.append(tuple(sorted(z)));return True
    if rank==2:put(F)
    for E in exclusive:
        triples=list(combinations(sorted(F|E),3));r.shuffle(triples)
        for z in triples:
            if r.randrange(3):put(z)
    if rank==3 and any(F<=set(v) for v in longs):return None
    space=lineas_completas(len(w),longs);core=[]
    if rank==3:
        T=sum(set(v)<=F for v in longs);D=m-3
        top=[(x,y,D-x-y) for x in range(D+1) for y in range(D-x+1)]
        free=[v for v in top if (v[0]+2*v[1])%3];assert len(free)>=T
        removed=set(r.sample(free,T));core=[tuple((x+1)*b for x in v) for v in top if v not in removed]
    structure=[local(F,E,i,space,w,core) for i,E in enumerate(exclusive)]
    if None in structure:return None
    T=[sum(w[x] for x in E) for E in exclusive]+[0]*(3-arms);W=sum(w);boxes=[]
    for i,(ideal,ends) in enumerate(structure):
        boxes.extend(tuple(x+(T[j] if j!=i else 0) for j,x in enumerate(v)) for v in ideal)
    for i,j in combinations(range(arms),2):
        k=3-i-j
        for p in structure[i][1]:
            for q in structure[j][1]:
                v=[0]*3;v[i]=p;v[j]=q;v[k]=W-p-q;boxes.append(tuple(v))
    h=volumeboxes(boxes,W)
    assert h==hgeo(space,w),(rank,arms,w,longs)
    return sum(h),sum(any(x in E for x in v) and bool(set(v)&F) for E in exclusive for v in longs)
def main():
    r=Random(1587432);stats=Counter()
    for rank in (2,3):
        for arms in (2,3):
            n=0
            while n<45:
                outcome=sample(r,rank,arms)
                if outcome is None:continue
                vol,meet=outcome;n+=1;stats.update(espacios=1,monomios=vol,rectas_hacia_nucleo=meet)
            stats[f'rango{rank}_brazos{arms}']=n
    print(dict(stats))
if __name__=='__main__':main()
