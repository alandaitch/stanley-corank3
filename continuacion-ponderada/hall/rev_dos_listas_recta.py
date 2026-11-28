"""Dos listas sobre una recta. El núcleo se busca sin usar el constructor propuesto."""
from collections import Counter
from itertools import permutations,accumulate,combinations
from math import gcd
from random import Random
from dos_pesos_mixtos import hgeo,lineas_completas

def cset(G,w):
    return tuple(accumulate(sum(w[i] for i in group) for group in G))[:-1]
def fit(boxes,axis,wall,total):
    return all(any(Z<=c<=total-(Y if axis==0 else X) for c in wall) for X,Y,Z in boxes)
def seed(w,initial):
    n=len(w);V=sum(w)
    wall=[sorted({cset(order,w) for order in permutations(g)}) for g in initial]
    for order in permutations(w):
        cuts=list(accumulate(order))[:-1]
        boxes=[(V-v,v-u,u) for u,v in combinations(cuts,2)]
        first=[next((c for c in wall[i] if fit(boxes,i,c,V)),None) for i in range(2)]
        if None not in first:return boxes,first
    raise AssertionError((w,initial))
def sample(r,n):
    pairs=list(combinations(range(n),2));r.shuffle(pairs)
    lists=[];owners=set()
    for j in range(r.randint(3,7)):
        unused=set(range(n));G=[]
        for a,b in pairs:
            if (a,b) not in owners and {a,b}<=unused and r.randrange(3):
                owners.add((a,b));unused-={a,b};G.append((a,b))
        if G: G += [(a,) for a in unused];r.shuffle(G);lists.append(G)
    if len(lists)<2:return Counter()
    w=[r.randrange(1,8) for _ in range(n)];V=sum(w)
    cols=[[0],[1]]
    for j in range(2,len(lists)):cols[r.randrange(2)].append(j)
    boxes,first=seed(w,lists[:2])
    C=[cset(g,w) for g in lists];C[0],C[1]=first
    weights=[0]*len(lists)
    for col in cols:
        for j,k in zip(col,col[1:]):
            cost=max(min(y-x for y in C[k]+(V,) if y>=x) for x in C[j])
            if r.randrange(2):weights[j]=max(1,cost)+r.randrange(4)
            else:weights[j]=sum(sorted(w)[-2:])-gcd(*w)+r.randrange(4)
        weights[col[-1]]=r.randint(1,7)
    current=[0,0];D=0
    while any(current[i]<len(cols[i]) for i in range(2)):
        avail=[i for i in range(2) if current[i]<len(cols[i])]
        for i in avail:
            cuts=C[cols[i][current[i]]]+((V,) if D else ())
            assert fit(boxes,i,cuts,V+D)
        i=r.choice(avail);j=cols[i][current[i]];current[i]+=1;a=weights[j]
        former=boxes;boxes=[]
        for box in former:
            new=list(box);new[i]+=a;boxes.append(tuple(new))
        for c in C[j]+((V,) if D else ()):
            new=[0,0,c];new[i]=a;new[1-i]=V+D-c
            boxes.append(tuple(new))
        D+=a
    Ls=[tuple(range(n,n+len(lists)))]+[(n+j,*gr) for j,G in enumerate(lists) for gr in G if len(gr)==2]
    w+=weights;H=hgeo(lineas_completas(len(w),Ls),w);shape={}
    for X,Y,Z in boxes:
        assert min(X,Y,Z)>0 and X+Y+Z==sum(w)
        for x in range(X):
            for y in range(Y):shape[x,y]=max(shape.get((x,y),0),Z)
    d=Counter()
    for (x,y),z in shape.items():d[x+y]+=1;d[x+y+z]-=1
    assert list(accumulate(d[t] for t in range(len(H))))==H
    return Counter(geometrias=1,clases_activas=len(lists),monomios=sum(H))
if __name__=='__main__':
    rng=Random(795478);stats=Counter()
    for _ in range(130):stats.update(sample(rng,rng.randrange(4,8)))
    print(dict(stats))
