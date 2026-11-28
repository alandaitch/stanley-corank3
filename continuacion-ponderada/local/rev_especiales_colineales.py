"""Verificación independiente de clases especiales sobre una recta común."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import independent_h,lines,test_ideal
from obstaculo_peso import witness

def run():
    rng=Random(831019)
    stats=Counter()
    for m in range(4,17):
        for rep in range(9):
            r=rng.randrange(m-1)
            t=rng.randrange(2,7)
            L=set(range(r))|set(range(m,m+t))
            A=[L]
            for _ in range(m*4):
                G=set(rng.sample(range(m),rng.randrange(3,min(8,m)+1)))
                if len(G)<m and all(len(G&B)<=1 for B in A): A.append(G)
            for p in range(m,m+t):
                for _ in range(m):
                    B={p,*rng.sample(range(m),2)}
                    if all(len(B&C)<=1 for C in A): A.append(B)
            all_lines=lines(m+t,A)
            core={frozenset(B&set(range(m))) for B in all_lines if len(B&set(range(m)))>=2}
            _,rows=witness(m,tuple(sorted(map(len,core),reverse=True)))
            ideal=set()
            for x,row in enumerate(rows):
                for c in list(accumulate(row))[:-1]:
                    ideal.update(product(range(x+1),range(c),range(sum(row)-c)))
            assert all(x<m-r for x,y,z in ideal)
            w=[1]*m+[rng.randrange(1,6) for _ in range(t)]
            for p in range(m,m+t):
                G={frozenset(B&set(range(p))) for B in all_lines if p in B}
                G.discard(frozenset())
                g=frozenset(L&set(range(p)))
                parts=sorted(G,key=lambda C:(C!=g,-len(C),min(C)))
                assert all(len(C)<=2 for C in parts if C!=g)
                sizes=[sum(w[i] for i in C) for C in parts]
                eq=set()
                for cut in list(accumulate(sizes))[:-1]:
                    eq.update(product(range(sum(sizes)-cut),range(cut)))
                assert all((x,y) in eq for x,y,z in ideal) and max(x for x,y in eq)<m-r
                ideal={(x,y,z+w[p]) for x,y,z in ideal}|{(x,y,z) for x,y in eq for z in range(w[p])}
            if m+t<=10:
                h=independent_h(w,all_lines)
            else:
                n=sum(w)
                terms=Counter({0:1})
                for B in all_lines:terms[n-sum(w[j] for j in B)]-=1
                for i,val in enumerate(w):terms[n-val]+=sum(i in B for B in all_lines)-1
                h=tuple(sum(v*comb(i-j+2,2) for j,v in terms.items() if j<=i) for i in range(n-2))
            test_ideal(ideal,h)
            stats['espacios']+=1
            stats['pasos']+=t
            stats['monomios']+=len(ideal)
            stats['g_inicial_cero']+=r==0
    print(dict(stats))
if __name__=='__main__':run()
