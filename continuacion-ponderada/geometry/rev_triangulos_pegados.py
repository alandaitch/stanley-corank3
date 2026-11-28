"""Marca triángulos sobre una recta horizontal y comprueba todas las distancias."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random

def comprobar(grupos,lineas,rng):
    W=sum(map(len,grupos));G=max(map(len,grupos))
    largos=sorted([len(l)-2 for l in lineas if len(l)>=4],reverse=True)
    if not largos or sum(largos)>W-G-1:return None
    splits=list(accumulate(map(len,grupos)))
    E={(x,y) for b in splits[:-1] for x in range(W-b) for y in range(b)}
    T={};off=0;t=sum(len(l)==3 for l in lineas)
    for side in largos:
        for x in range(side+1):
            for y in range(side+1-x):
                v=(off+x,y)
                assert v in E
                if v in T:assert x==y==0 and T[v]==0
                T[v]=side-x-y
        off+=side
    corners={v for v in E if (v[0]+1,v[1]) not in E and (v[0],v[1]+1) not in E}
    free=E-T.keys();scope=free-corners
    assert len(scope)>=2*t
    odd=[v for v in scope if sum(v)%2];even=list(scope-set(odd))
    remove=set(rng.sample(max((odd,even),key=len),t))
    marks={v for v in E if (v in T and T[v]==0) or (v in free and v not in remove)}
    assert corners<=marks
    dist={}
    for x,y in sorted(E,key=sum,reverse=True):
        old=[dist[k] for k in ((x+1,y),(x,y+1)) if k in dist]
        dist[x,y]=0 if (x,y) in marks else 1+min(old)
    assert all(dist[v]==(T[v] if v in T else int(v in remove)) for v in E)
    hist=Counter(dist.values());expected=Counter()
    for l in lineas:
        for j in range(len(l)-1):expected[j]+=len(l)-1-j
    assert hist==expected
    return len(E),len(largos),t

def muestra(rng,nr):
    W=rng.randrange(12,50);V=list(range(W));long=[]
    for _ in range(30):
        l=set(rng.sample(V,rng.randrange(4,min(W//2,12)+1)))
        if all(len(l&m)<=1 for m in long):long.append(l)
        if len(long)==nr:break
    # Los rayos se construyen sin violar ninguna de las incidencias previas.
    perm=V[:];rng.shuffle(perm);gs=[]
    for x in perm:
        actual=[g for g in gs if len(g)<8 and all(len((g|{x})&l)<=1 for l in long)]
        if actual and rng.random()<0.75:rng.choice(actual).add(x)
        else:gs.append({x})
    lineas=long[:]
    for _ in range(W*3):
        t=set(rng.sample(V,3))
        if all(len(t&l)<=1 for l in lineas+gs):lineas.append(t)
    for u,v in combinations(V,2):
        multiplicity=sum({u,v}<=g for g in gs+lineas);assert multiplicity<=1
        if not multiplicity:lineas.append({u,v})
    return comprobar(gs,lineas,rng)

if __name__=='__main__':
    rng=Random(37650);data=[]
    for i in range(120):
        c=muestra(rng,2+i%5)
        if c:data.append(c)
    print('casos',len(data),'sitios',sum(x[0] for x in data),'máximo de rectas largas',max(x[1] for x in data),
          'máximo de triples adicionales',max(x[2] for x in data))
