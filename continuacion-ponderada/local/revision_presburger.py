"""Compara fórmulas por subconjuntos con matrices de frecuencias finitas."""
from collections import Counter
from itertools import combinations,product
from random import Random
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import independent_h,lines

def product_numer(exps):
    d=Counter({0:1})
    for e in exps:
        old=d.copy()
        for i,amount in old.items():d[i+e]-=amount
    return d
def cubical(boxes):
    d=Counter()
    for k in range(1,len(boxes)+1):
        for subset in combinations(boxes,k):
            for i,amount in product_numer(list(map(min,zip(*subset)))).items():
                d[i]+=amount*(-1)**(k+1)
    return d
def check():
    rng=Random(67325)
    stats=Counter()
    for _ in range(80):
        n=rng.randrange(3,16)
        rows=[(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
        boxes=rng.choices(rows,k=rng.randrange(1,9))
        cells=set()
        for b in boxes: cells.update(product(*[range(q) for q in b]))
        h=Counter(map(sum,cells))
        expected=Counter()
        for i,amount in h.items():
            for j in range(4):
                expected[i+j]+=(-1)**j*comb(3,j)*amount
        got=cubical(boxes)
        assert all(got[i]==expected[i] for i in set(got)|set(expected))
        stats['uniones_cajas']+=1
    for m in range(3,12):
        for _ in range(6):
            weights=rng.choices([1,2,3,4],k=m)
            blocks=[]
            for _ in range(15):
                b=set(rng.sample(range(m),rng.randrange(2,m)))
                if len(b)>=3 and all(len(b&l)<=1 for l in blocks):blocks.append(b)
            N=sum(weights)
            L=lines(m,blocks)
            H=independent_h(weights,L)
            T=sum(len(l)-1 for l in L)-m+1
            assert H[-1]==T
            mat=Counter({0:1,N:-T})
            for l in L:mat[N-sum(weights[i] for i in l)]-=1
            for i,w in enumerate(weights): mat[N-w]+=sum(i in l for l in L)-1
            expected=Counter()
            for i,h in enumerate(H):
                for j in range(4):expected[i+j]+=h*comb(3,j)*(-1)**j
            assert expected==mat,(H,mat)
            stats['matroides_ponderadas']+=1
    print(dict(stats))
if __name__=='__main__':check()
