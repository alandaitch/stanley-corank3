"""Reconstruye la placa para cualquier número de particiones con partes de uno a cuatro."""
from collections import Counter
from itertools import accumulate
from functools import lru_cache
from pathlib import Path
from ast import literal_eval
from json import loads
from puentes_tres_cuatro import solve,row
from random import Random

folder=Path(__file__).resolve().parent.parent/'hall'
choose={}
for line in (folder/'placas_ordenes_verticales.log').read_text().splitlines():
    seg=line.split(' ',2)
    if seg[1]=='sat':choose[int(seg[0])]=literal_eval(seg[2])
nine=loads((folder/'placa_nueve.json').read_text())

def part(c):
    return tuple(sorted(y-x for x,y in zip((0,*c),c)))

def lower(cols,k):
    count=Counter(tuple(sorted(s)) for s in cols)
    if k<9:
        return [tuple(c) for c in choose[k] for _ in range(count[part(c)])]
    A=(3,3,3);B=(1,4,4)
    key='ambos' if count[A] and count[B] else str(A) if not count[A] else str(B)
    x,y,bridge=(nine[key][i] for i in ('izquierda','derecha','puente'))
    if bridge:count[A]-=1;count[B]-=1
    return ([tuple(c) for c in x for _ in range(count[part(c)])]+
            [tuple(c) for c in (bridge or [])]+[tuple(c) for c in y for _ in range(count[part(c)])])

def native(k,t):
    assert k%t==0
    return tuple(range(t,k+1,t))

def twelve(cols):
    whole=Counter(v for c in cols for v in c)
    extras={t:whole[t]//(12//t) for t in range(1,5)}
    c=[whole[j]%(12//j)+(12//j)*(0 if j<=2 else min(2,extras[j])) for j in range(1,5)]
    hit=solve(c,{j for j in (3,4) if extras[j]>=2},4);assert hit
    w,l,r,ul,ur=hit
    s=c[:]
    if l:s[l-1]-=ul*(12//l)
    if r:s[r-1]-=ur*(12//r)
    @lru_cache(None)
    def path(z,state,budget):
        if z==12:return () if not any(budget) else None
        for mask in range(1<<w):
            q=row(state,z%r if r else 4,mask,w)
            if q is None or (w and l and q[1]+1<z%l):continue
            n,_,h=q;freq=(h%64,(h//64)%64,h//4096)
            if any(a>b for a,b in zip(freq,budget)):continue
            v=path(z+1,n,tuple(b-a for a,b in zip(freq,budget)))
            if v is not None:return (mask,)+v
    if w:
        masks=((1<<w)-1,)+path(1,0,tuple(sum(s[i:]) for i in (1,2,3)))
        middle=[tuple(12-z for z in reversed(range(12)) if masks[z]>>i&1) for i in reversed(range(w))]
    else:middle=[]
    west=[native(12,t) for t in (1,2) for _ in range(extras[t])]
    if l:west+=[native(12,l)]*(ul+max(0,extras[l]-2))
    east=[native(12,r)]*(ur+max(0,extras[r]-2)) if r else []
    return west+middle+east

def subsum(c):
    reach={0:()}
    for i,t in enumerate(c):
        reach.update({s+t:ids+(i,) for s,ids in list(reach.items())})
    return reach

def plate(cols):
    k=sum(cols[0]);assert all(sum(c)==k and all(1<=t<=4 for t in c) for c in cols)
    if k in choose or k==9:ans=lower(cols,k)
    elif k==12:ans=twelve(cols)
    else:
        avail=[subsum(c) for c in cols]
        h=12 if k>=39 else min(set.intersection(*(set(a) for a in avail))-{0,k})
        low=[];up=[]
        for c,hit in zip(cols,avail):
            I=set(hit[h]);low.append([t for i,t in enumerate(c) if i in I])
            up.append([t for i,t in enumerate(c) if i not in I])
        ans=[lo+tuple(h+t for t in hi) for lo,hi in zip(plate(low),plate(up))]
    assert len(ans)==len(cols) and all(k in c for c in ans)
    north={};hist=Counter()
    for j in reversed(range(k)):
        for i in reversed(range(len(cols))):
            v=0 if j+1 in ans[i] else 1+min(north.get((i+1,j),k+len(cols)),north.get((i,j+1),k+len(cols)))
            north[i,j]=v;hist[v]+=1
    assert hist==Counter(d for c in cols for t in c for d in range(t))
    return ans

def validate_tables():
    P=lambda k:[(1,)*a+(2,)*b+(3,)*c+(4,)*d for d in range(1+k//4)
            for c in range(1+(k-4*d)//3) for b in range(1+(k-4*d-3*c)//2)
            for a in (k-4*d-3*c-2*b,)]
    checked=0
    for k in [*sorted(choose),9]:
        families=P(k)
        for i,u in enumerate(families):
            for v in families[:i+1]:
                for on in ([False,True] if k==9 else [False]):
                    Q=[u,v]+([(3,3,3),(1,4,4)] if on else [])
                    plate(Q);checked+=1
    return checked

if __name__=='__main__':
    tests=validate_tables();rng=Random(617133);total=0
    for i in range(150):
        k=rng.choice([9,12,12,12,19,31,63,80]);r=rng.randrange(1,110)
        cols=[]
        for j in range(r):
            c=[];n=k
            while n:t=rng.randint(1,min(4,n));c.append(t);n-=t
            cols.append(c)
        plate(cols);total+=k*r
    print('Pares de tablas de Hall',tests,'placas mixtas',150,'distancias',total)
