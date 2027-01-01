"""Control auxiliar de INTERCALAR_LOS_TRIPLES. Python 3.10+."""
from collections import Counter
from itertools import combinations
from random import Random


def check(seq,one_double,rng):
    # Todos los puntos salvo p. Los no ligeros pesan tres.
    points=[]
    for r,(g,t) in enumerate(seq):
        points.extend([(r,3)]*t)
        q=int(one_double and g>=2)
        points.extend([(r,1)]*(g-2*q))
        if q:
            points.append((r,2))
            one_double=False
    ray=dict(enumerate(r for r,w in points))
    mass=dict(enumerate(w for r,w in points))
    light={x for x in ray if mass[x]<3}
    heavy=sorted(set(ray)-light,key=lambda i:seq[ray[i]][0])
    last=heavy[-1]
    # Transversales no ordinarias de masa seis a través del último triple.
    groups=[]
    available={x for x in light if ray[x]!=ray[last]}
    while available:
        S=[]
        for x in sorted(available,key=lambda y:(-mass[y],rng.random())):
            if ray[x] not in {ray[i] for i in S} and sum(mass[i] for i in S)+mass[x]<=3:
                S.append(x)
        if sum(mass[i] for i in S)<3:
            break
        available.difference_update(S)
        groups.append(tuple(S+[last]))
    used=set()
    for L in groups:
        assert len({ray[x] for x in L})==len(L)
        for x,y in combinations(sorted(L),2):
            assert (x,y) not in used
            used.add((x,y))
    lines=groups+[(i,j) for i,j in combinations(ray,2)
                  if ray[i]!=ray[j] and (i,j) not in used]
    q=[0]*5
    M=0
    for L in lines:
        w=sum(mass[x] for x in L)
        assert w<=6
        M+=sum(mass[x] for x in L if x in light)==3
        for j in range(5):
            q[j]+=(len(L)-1)*(j+1)+max(0,j+1-w)-sum(max(0,j+1-mass[x]) for x in L)

    H=[]
    marks=set()
    gone=set()
    for i in heavy:
        gone.add(i)
        parts=[sum(mass[x] for x in L if x not in gone) for L in lines if i in L]
        height=0
        for d in sorted(parts,reverse=True):
            if d:
                height+=d
                marks.add((len(H)+2,height-1))
        H.extend([height]*3)
    j0=len(H)
    G=sum(g for g,t in seq)
    for g,t in sorted(seq,reverse=True):
        G-=g
        H.extend([G]*g)
    assert H==sorted(H,reverse=True)
    W=len(H)
    observed=Counter(x+h for x,h in enumerate(H))
    expected=Counter(j for g,t in seq for j in range(W-g-3*t,W))
    assert observed==expected
    # Con a lo sumo un doble las transversales ligeras pesan dos o tres.
    slots=[(x,y) for x in range(j0,W-1,2) for y in range(H[x+1])]
    priority={(j0,3*j) for j in range(len(groups)) if 3*j<H[j0]}
    assert priority.issubset(slots)
    assert len(priority)<=M<=len(slots)
    holes=set(sorted(slots,key=lambda p:p not in priority)[:M])
    marks.update((x,y) for x in range(j0,W) for y in range(H[x]) if (x,y) not in holes)
    ages={}
    for x in reversed(range(W)):
        for y in reversed(range(H[x])):
            d=0 if (x,y) in marks else 1+min(ages.get((x+1,y),99),ages.get((x,y+1),99))
            assert d<=4
            ages[x,y]=d
    assert Counter(ages.values())==Counter(dict(enumerate(q)))
    return len(ages),len(groups),len(priority)


if __name__=='__main__':
    rng=Random(63030)
    data=[]
    for i in range(48):
        if i%3==0:
            g=[1]*(86+i)+[0]
        elif i%3==1:
            g=[9]+[2]*(43+i)
        else:
            g=[rng.randint(1,10) for j in range(26)]
            while sum(g)-max(g)<85:
                g.append(3)
        t=[rng.randrange(3) if j<8 else 0 for j in range(len(g))]
        t[-1]=1
        data.append(check(list(zip(g,t)),bool(i%2),rng))
    print("Tableros",len(data))
    print("Celdas, partes finales de tres, reservas",tuple(map(sum,zip(*data))))
