"""Desplaza cada maximal por un eje propio, conservando la misma elección para cada peso."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,product,accumulate
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from obstaculo_peso import witness
from pesos import lines
import z3

def tops(n,L):
    C,rows=witness(n,tuple(sorted(map(len,L),reverse=True)))
    return [(sum(row)-y-1,y-1,z) for z,row in enumerate(rows) for y in list(accumulate(row))[:-1]]
def target(w,lines):
    n=sum(w)
    d=n-3
    cf=Counter({0:1})
    for L in lines:cf[n-sum(w[p] for p in L)]-=1
    for p in range(len(w)):cf[n-w[p]]+=sum(p in L for L in lines)-1
    return [sum(v*comb(i-j+2,2) for j,v in cf.items() if j<=i) for i in range(d+1)]
def box(v):
    return product(*(range(t+1) for t in v))
def lift(n,L,p,weights,timeout=6000):
    F=tops(n,L)
    code=[[z3.Bool('a_%s_%s'%(j,i)) for i in range(3)] for j in range(len(F))]
    m=z3.Solver()
    for row in code:m.add(z3.PbEq([(b,1) for b in row],1))
    base=set().union(*(set(box(v)) for v in F))
    @lru_cache(None)
    def lit(keys):
        return z3.Or(*[code[x//3][x%3] for x in keys])
    last=None
    for a in weights:
        v=[1]*n;v[p]=a
        goal=target(v,L)
        choices=defaultdict(list)
        for j,f in enumerate(F):
            for i in range(3):
                point=list(f);point[i]+=a-1
                for t in box(point):
                    if t not in base:choices[t].append(3*j+i)
        grouped=defaultdict(Counter)
        for t,opts in choices.items():
            grouped[sum(t)][tuple(opts)]+=1
        hbase=Counter(map(sum,base))
        for s,h in enumerate(goal):
            demand=h-hbase[s]
            options=grouped[s]
            if not options:
                if demand:return 'unsat',a
            else:m.add(z3.PbEq([(lit(k),val) for k,val in options.items()],demand))
        m.set(timeout=timeout)
        last=m.check()
        if last!=z3.sat:return str(last),a
    model=m.model()
    return 'sat',tuple(next(i for i,choice in enumerate(cols) if z3.is_true(model[choice])) for cols in code)
def demo():
    rng=Random(7793)
    st=Counter()
    for n in range(4,12):
        for rep in range(9):
            blocks=[]
            for _ in range(20):
                s=rng.randint(3,min(n-1,max(4,n//2)))
                block=frozenset(rng.sample(range(n),s))
                if all(len(block & other)<=1 for other in blocks):
                    blocks.append(block)
            L=lines(n,blocks)
            for p in range(n):
                result,v=lift(n,L,p,list(range(2,n+1)),timeout=1500)
                st[result]+=1
                if result=='unsat':
                    print('N',n,'lineas',[sorted(b) for b in blocks],'p',p,'falla',v,'apices',tops(n,L))
                    print(dict(st))
                    return
        print(n,dict(st),flush=True)
if __name__=='__main__':
    demo()
