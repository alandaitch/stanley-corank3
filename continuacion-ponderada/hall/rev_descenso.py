"""Audita tres operaciones de descenso con enumeración etiquetada e ideales explícitos."""
from collections import Counter
from itertools import product,accumulate,permutations,combinations
from math import comb


def ideal(apices):
    return set().union(*(set(product(*(range(x+1) for x in a))) for a in apices))


def H(I):
    h=Counter(map(sum,I));return [h[i] for i in range(max(h)+1)]


def matroidal(w,L):
    labels=tuple(i for i,a in enumerate(w) for _ in range(a));n=len(labels);d=n-3
    by=Counter()
    for i in range(d+1):
        for removed in combinations(range(n),i):
            R=set(removed)
            Q={p for j,p in enumerate(labels) if j not in R}
            if len(Q)>=3 and not any(Q<=l for l in L):by[i]+=1
    return [sum((-1)**(j-i)*comb(d-i,j-i)*by[i] for i in range(j+1)) for j in range(d+1)]


def ancho(x):
    return tuple(t+1 for t in x)


def exponente(x):
    return tuple(t-1 for t in x)


def main():
    L=[{0,1,2,3},{0,4,5},{1,6,7}]
    w=[1]*8
    fix=[(1,4,8),(2,2,9),(2,5,6),(3,6,4),(4,1,8),(4,4,5),(4,7,2),
         (5,2,6),(6,3,4),(6,6,1),(7,4,2)]
    added=[(1,1,11),(1,7,5),(1,9,3),(1,11,1),(3,3,7)]
    h=matroidal(w,L);hd=matroidal([2*x for x in w],L)
    assert hd==H(ideal(fix+added)) and len(fix+added)==h[-1]
    posible=set()
    for top in fix:
        for a in product(*({s//2,(s+1)//2} for s in ancho(top))):
            if sum(a)==8 and min(a)>=1:posible.add(a)
    assert len(posible)==10<len(fix)
    print('Hall',h,hd,len(fix),sorted(posible))
    unif=[1]*6+[2]
    add2=[(1,1,11),(1,11,1),(3,3,7),(9,3,1)]
    h=matroidal(unif,[]);assert len(fix+add2)==h[-1]
    assert matroidal([2*x for x in unif],[])==H(ideal(fix+add2))
    print('Hall uniforme ponderado',h,len(fix),len(posible))
    w=[1,1,2,2,1];L=[{0,3,4},{1,2,4}]
    I=ideal(list(map(exponente,[(3,5,6),(4,6,4),(5,4,5),(6,5,3)])))
    assert H(I)==matroidal([2*x for x in w],L)
    h=matroidal(w,L);aciertos=[]
    for parity in product(range(2),repeat=3):
        sub={tuple(k//2 for k in s) for s in I if tuple(k%2 for k in s)==parity}
        if H(sub)==h:aciertos.append(parity)
    assert not aciertos
    print('clases de residuos',h,8,len(aciertos))
    w=[1,1,1,1,2,1];L=[{1,4,5},{2,3,5}]
    T=[(1,1,9),(1,4,6),(1,7,3),(2,5,4),(3,3,5),(4,1,6),(4,4,3),(5,2,4)]
    assert H(ideal(T))==matroidal([2*x for x in w],L)
    h=matroidal(w,L);good=0
    for perm,shift in product(permutations(range(3)),range(2)):
        R=[]
        for widths in map(ancho,T):
            p=[0]+[(i+shift)//2 for i in accumulate(widths[j] for j in perm)]
            R.append(exponente([b-a for a,b in zip(p,p[1:])]))
        good+=H(ideal(R))==h
    assert good==0
    print('redondeo común',h,12,good)


if __name__=='__main__':main()
