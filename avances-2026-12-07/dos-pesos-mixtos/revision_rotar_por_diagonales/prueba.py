"""Revisión RPDG. Comparación directa de histogramas y condiciones de borde."""
from itertools import product,combinations,accumulate
from math import gcd
from collections import Counter
from random import Random

rng=Random(30122026)
stats=Counter()


def ends(B):
    return [x for x,w in zip(accumulate(B),B) for _ in range(w)]


def rotate(B,k,heights):
    B2=B[:k]+B[k+1:]+B[k:k+1]
    W,H=sum(B),sum(heights)
    Y=B[k]
    assert H-heights[-1]<Y<=H
    p=sum(B[:k])
    marks={(W,H)}
    for L in accumulate([0]+heights[:-1]):
        for x in accumulate(B[:k]):
            marks.add((x,H-L))
        for x in accumulate([L]+B[k+1:]):
            if x:
                marks.add((p+x,H-L))
    # Sumas óptimas sin asignación de destinos.
    top=[10**8]*(W+1)
    q=Counter()
    for y in range(H,0,-1):
        for x in range(W,0,-1):
            if (x,y) in marks:
                top[x-1]=x+y
            else:
                top[x-1]=min(top[x-1],top[x])
            q[top[x-1]-x-y]+=1
        if y==H:
            assert top[:-1]==[H+t for t in ends(B2)]
    assert all(m>=x for m,x in zip(top,ends(B)))
    target=Counter(x+y for w in B for h in heights for x in range(w) for y in range(h))
    assert q==target
    stats['bandas']+=1
    stats['celdas']+=W*H
    return B2


for length in range(1,5):
    for B in product(range(1,5),repeat=length):
        B=list(B)
        for i,w in enumerate(B):
            for cuts in product((False,True),repeat=w-1):
                for ext in (0,1,5):
                    points=[0]+[j for j,flag in enumerate(cuts,1) if flag]+[w+ext]
                    rotate(B,i,[b-a for a,b in zip(points,points[1:])])


def pile(order,W,u,m,d,t,end=False):
    last=0
    for b,i in order:
        # t[i] es incremento en una lista y E_i en el remate.
        if end:
            heights=W*(max(t)-t[i])+[u]*(m*t[i])
        else:
            heights=[d+g*t[i]]+[u]*(m*(max(t)-t[i]))+W*t[i]
        cuts=[h for h in accumulate(heights) if h]
        col=[a for a,h in zip(accumulate(heights),heights) for _ in range(h)]
        assert not cuts or cuts[-1]==len(col)
        if last:
            assert all(a<=b+c for a,c in zip(last,col))
        last=col
    stats['pilas']+=1


for u in range(1,11):
    for v in range(u,u+8):
        g=gcd(u,v)
        w=next(k for k in range(u) if (g+k*v)%u==0)
        W=[v]*w
        m=(g+w*v)//u
        for e in range(2,9):
            B=[max(1,u-g)+rng.randrange(3)]+[u+g*rng.randrange(4) for _ in range(e-1)]
            E=[sum(B[i+1:])//g for i in range(e)]
            total=[0]*e
            H=0
            free=set(combinations(range(e),2))
            while free:
                i,j=rng.choice(sorted(free))
                group=[i,j]
                for x in range(e):
                    if all(tuple(sorted((x,y))) in free for y in group) and rng.randrange(2):
                        group.append(x)
                free.difference_update(combinations(sorted(group),2))
                t=[sum(B[k] for k in group if k>j)//g if j in group else 0 for j in range(e)]
                order=sorted(zip(B,range(e)),key=lambda p:t[p[1]])
                pile(order,W,u,m,rng.choice([0,1,500]),t)
                total=[x+y for x,y in zip(total,t)]
                H+=max(t)
            assert total==E and H<=len(list(combinations(range(e),2)))*(max(B)//g)
            pile(list(zip(B,range(e))),W,u,m,0,E,True)

print(dict(stats))
