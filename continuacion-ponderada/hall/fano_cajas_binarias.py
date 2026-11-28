"""Fano con una recta doble. Busca subconjuntos arbitrarios de los ápices uniformes."""
from collections import Counter
from itertools import combinations,accumulate,product
from math import comb
from cupos_binarios import palabras


def href():
    fan=[frozenset({i,(i+1)%7,(i+3)%7}) for i in range(7)]
    double=fan[0]
    t=Counter(len(l&double) for l in fan)
    assert [t[i] for i in range(4)]==[0,6,0,1]
    pts=[i for i in range(7) for _ in range(1+(i in double))]
    d=len(pts)-3
    f=Counter()
    for mask in product(range(2),repeat=len(pts)):
        comp={p for p,b in zip(pts,mask) if not b}
        if not any(comp<=l for l in fan):f[sum(mask)]+=1
    return [sum((-1)**(j-i)*comb(d-i,j-i)*f[i] for i in range(j+1)) for j in range(d+1)]


def main():
    h=href();D=len(h)-1
    lattice=[(i,j,k) for i in range(D+1) for j in range(D+1-i) for k in range(D+1-i-j)]
    card=[sum(1<<x for x,v in enumerate(lattice) if sum(v)==d) for d in range(D+1)]
    result=Counter();example=None
    for bits in palabras(7,3):
        w=[1+b for b in bits];pref=list(accumulate(w))[:-1]
        a=[(x-1,y-x-1,sum(w)-y-1) for x,y in combinations(pref,2)]
        boxes=[sum(1<<x for x,v in enumerate(lattice) if all(i<=j for i,j in zip(v,c))) for c in a]
        for I in combinations(range(len(a)),h[-1]):
            result['candidatos']+=1
            b=0
            for i in I:b|=boxes[i]
            if b.bit_count()!=sum(h):continue
            if all((b&c).bit_count()==t for c,t in zip(card,h)):
                result['aciertos']+=1
                if not example:example=(bits,I,[a[i] for i in I])
    print('Fano',h,dict(result),'ejemplo',example)


if __name__=='__main__':main()
