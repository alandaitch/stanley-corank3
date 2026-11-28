"""Prueba el transporte de cajas en ampliaciones ponderadas del uniforme."""
from itertools import combinations, product
from collections import Counter
from math import comb
from random import Random


def uniforme(w):
    cuts=[sum(w[:i]) for i in range(1,len(w))]
    return [(x,y-x,sum(w)-y) for x,y in combinations(cuts,2)]


def trasladar(boxes,delta,limit):
    result=[]
    for sides in boxes:
        (axis,)=[i for i,x in enumerate(sides) if x>limit]
        result.append(tuple(x+delta if i==axis else x for i,x in enumerate(sides)))
    return result


def numerador(cajas):
    result=Counter()
    for k in range(1,len(cajas)+1):
        for selected in combinations(cajas,k):
            intersection=tuple(map(min,zip(*selected)))
            for mask in product((0,1),repeat=3):
                e=sum(a*m for a,m in zip(intersection,mask))
                result[e]+=(-1)**(k+1+sum(mask))
    return {a:b for a,b in result.items() if b}


def matroide(w):
    n=sum(w);m=len(w)
    result=Counter({0:1,n:-comb(m-1,2)})
    for a,b in combinations(w,2):result[n-a-b]-=1
    for a in w:result[n-a]+=m-2
    return {a:b for a,b in result.items() if b}


def run():
    rng=Random(458032);covered=Counter();cases=0
    for m in (4,5,6):
        for _ in range(4):
            w=[rng.randint(1,4) for _ in range(m)]
            for p in range(m):
                ext=w[:p]+w[p+1:]
                W=sum(ext)
                C=sum(a*b for a,b in combinations(ext,2))
                B=sum(a*b*c for a,b,c in combinations(ext,3))
                limit=max(W,3*C,(3*B+W-1)//W)
                a=5*limit+1+rng.randint(0,20)
                v=w.copy();v[p]=a;boxes=uniforme(v)
                assert numerador(boxes)==matroide(v)
                covered[len({b.index(max(b)) for b in boxes})]+=1
                for new in (3*limit-W,5*limit,5*limit+1,2*a):
                    v[p]=new;candidates=trasladar(boxes,new-a,limit)
                    assert numerador(candidates)==matroide(v)
                    cases+=1
    print('anclas por cantidad de orientaciones',sorted(covered.items()),'traslados comparados',cases)
if __name__=='__main__':run()
