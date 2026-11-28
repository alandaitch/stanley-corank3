"""Testigo de fallo del redondeo local. Verifica el h por todos los subconjuntos."""
from itertools import product
from collections import Counter
from math import comb
from panal import nucleo


def matroidal(w):
    pts=[p for p,a in enumerate(w) for _ in range(a)]
    n=len(pts)
    f=Counter()
    for mascara in range(1<<n):
        if len({p for j,p in enumerate(pts) if mascara>>j&1})>=3:
            f[n-mascara.bit_count()]+=1
    return [sum((-1)**(i-j)*comb(n-3-j,i-j)*f[j] for j in range(i+1))
            for i in range(n-2)]


def vecino(row):
    opciones=({a//2,(a+1)//2} for a in row)
    return {v for v in product(*opciones) if sum(v)*2==sum(row)}


def todos(U):
    D=set().union(*(set(product(*(range(x+1) for x in u))) for u in U))
    return [sum(sum(m)==g for m in D) for g in range(1+max(map(sum,D)))]


if __name__=='__main__':
    core=nucleo(5)
    assert len(core)==11
    otros=[(1,1,11),(1,11,1),(3,3,7),(9,3,1)]
    w=[2,1,1,1,1,1,1]
    h=matroidal(w)
    H=matroidal([2*a for a in w])
    assert todos(core+otros)==H
    vecinos={v for u in core for v in vecino(tuple(c+1 for c in u))}
    assert len(vecinos)==10
    print('h original',h,'h doble',H)
    print('Esquinas núcleo',core)
    print('Esquinas adicionales',otros)
    print('Destinos de los once anchos',sorted(vecinos))
