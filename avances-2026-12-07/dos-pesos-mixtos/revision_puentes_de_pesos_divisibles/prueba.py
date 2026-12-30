"""Control independiente de PPDV1 y PPDV2. Python 3.10 o posterior."""
from collections import Counter
from itertools import product
from random import Random
from math import gcd


def geometry(weights,rng):
    # Puntos de un plano afín de orden tres. Cada pendiente determina
    # una partición en rectas, asignada a un centro o a grupos libres.
    pts=rng.sample(list(product(range(3),repeat=2)),len(weights))
    lists=[]
    for slope in range(4):
        parts=[]
        for rem in range(3):
            row=[i for i,(x,y) in enumerate(pts)
                 if ((y-slope*x)%3 if slope<3 else x)==rem]
            if row:
                parts.append(row)
        if any(len(t)>=2 for t in parts) and rng.randrange(2):
            lists.append((rng.randint(1,17),parts))
        else:
            lists.extend((0,[t]) for t in parts if len(t)>=2)
    rng.shuffle(lists)
    return lists


def test(weights,S,W,R,rng):
    w=list(weights)
    rng.shuffle(w)
    g,u,v=gcd(*S),min(S),max(S)
    e,K=len(w),sum(w)
    m,rem=divmod(sum(W)+g,u)
    assert not rem and m and u<=min(w)+1
    assert all(z in S for z in W+R) and all(z%g==0 for z in w)
    assert (v>=max(w)-1 and not R) or sum(R)==K
    lists=geometry(w,rng)
    E=[sum(w[j:])//g for j in range(1,e+1)]
    T=E[0]
    simple=[1,13,5]
    expected=Counter()

    def charge(line):
        # Numerador simétrico de la transversal, dividido por (1-z)^2.
        total=sum(line)
        for j in range(total-1):
            expected[j]+=total-j-1-sum(max(0,x-j-1) for x in line)

    heights=[]
    for d,parts in lists:
        t=[0]*e
        for group in parts:
            charge([w[j] for j in group]+([d] if d else []))
            for j in group:
                t[j]=sum(w[h] for h in group if h>j)//g
        heights.append(t)
    assert all(sum(t[i] for t in heights)==E[i] for i in range(e))
    H=sum(max(t) for t in heights)
    B=len(lists)
    P=e*(e-1)//2
    assert B<=P and H<=P*max(w)//g
    reserve=[u]*(m*H)+W*T+(R+[v])*(B+1)
    for z in S:
        assert reserve.count(z)<=(m*P*max(w)//g*(z==u)+W.count(z)*T+
                                  (R.count(z)+(z==v))*(P+1))
    for d in simple+reserve:
        for b in w:
            charge([b,d])
    D=sum(simple+reserve)+sum(d for d,_ in lists)
    contour=[D+g*E[i] for i in range(e) for _ in range(w[i])]
    marks=set()
    bottom=0

    def band(order,piles):
        nonlocal bottom
        x=0
        for b,stack in zip(order,piles):
            x+=b
            y=bottom
            for z in stack:
                y+=z
                if z:
                    assert (x-1,y-1) not in marks
                    marks.add((x-1,y-1))
        assert x==K
        bottom+=max(map(sum,piles))

    def bridge(widths):
        if R:
            rows=sorted(w,reverse=True)
            band(R,[rows]*len(R))
        band(widths,[[v]]*e)

    for z in simple:
        band(w,[[z]]*e)
    flips=0
    for (d,_),t in zip(lists,heights):
        order=sorted(range(e),key=lambda i:(t[i],-w[i]))
        widths=[w[i] for i in order]
        flips+=int(widths!=w)
        bridge(widths)
        band(widths,[[d+g*t[i]]+[u]*(m*(max(t)-t[i]))+W*t[i] for i in order])
    bridge(w)
    band(w,[W*(T-z)+[u]*(m*z) for z in E])
    assert bottom==max(contour)
    assert all(0<=y<contour[x] for x,y in marks)

    # Propagar distancias reales por columnas, sin presuponer contactos.
    counts=Counter()
    ages=[10**9]*(bottom+1)
    for x in reversed(range(K)):
        for y in reversed(range(contour[x])):
            ages[y]=0 if (x,y) in marks else 1+min(ages[y],ages[y+1])
            counts[ages[y]]+=1
    assert counts==expected
    return Counter(casos=1,celdas=sum(contour),reordenadas=flips,
                   grillas=(B+1)*int(bool(R)),listas=B)


def main():
    rng=Random(78901)
    # Pesos exteriores, S, palabra W, palabra R.
    trials=[
        ([1,1],[1],[],[]),
        ([2,3,5,2],[3,4],[4,4],[]),
        ([2,5,6,2,2],[3,5],[5],[]),
        ([2,2,6,7],[2,3],[3],[2]*7+[3]),
        ([3,7,6,8],[3,5],[5],[3]*8),
        ([4,6,8,4,6],[4,6],[6],[4]*4+[6]*2),
        ([2,2,4,6,4,6],[2],[],[2]*12),
        ([3,3,3,3,3,3,3],[3],[],[]),
        ([1,2,3,4,2,1,1,1],[1],[],[1]*15),
    ]
    out=Counter()
    for case in trials:
        for _ in range(18):
            out+=test(*case,rng)
    for name in sorted(out):
        print(name,out[name])


if __name__=='__main__':
    main()
