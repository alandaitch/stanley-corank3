"""Recorte por un eje de cada caja dilatada; comprueba la condición de caras."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from obstaculo_peso import witness
from pesos import lines
import z3

def H(n,L):
    return [comb(j+2,2)-sum(comb(j-n+len(B)+2,2) for B in L if j>=n-len(B)) for j in range(n-2)]

def check(n,L,p,limit=1500,verify_positive=True):
    S=set(range(n))-{p}
    if any(S<=B for B in L):return None
    Q={frozenset(B&S) for B in L if len(B&S)>=2}
    h=H(n,L);hq=H(n-1,Q)+[0];T=[x-y for x,y in zip(h,hq)]
    _,rows=witness(n,tuple(sorted(map(len,L),reverse=True)))
    F=[(sum(r)-c-1,c-1,z) for z,r in enumerate(rows) for c in list(accumulate(r))[:-1]]
    vertices=set()
    for c in F:vertices.update(product(*(range(t+1) for t in c)))
    assert [sum(sum(v)==j for v in vertices) for j in range(n-2)]==h
    variables=[[z3.Bool('x_%s_%s'%(k,d)) for d in range(3)] for k in range(len(F))]
    ss=z3.Solver();ss.set(timeout=limit)
    for row in variables:ss.add(z3.PbEq([(v,1) for v in row],1))
    terms=[Counter() for _ in T]
    for v in vertices:
        idx=[i for i,m in enumerate(F) if all(a<=b for a,b in zip(v,m))]
        exposed=[d for d in range(3) if all(F[i][d]==v[d] for i in idx)]
        interior=[variables[i][d] for i in idx for d in range(3) if F[i][d]>v[d]]
        solid=z3.Or(*interior)
        cut=z3.Or(*[z3.And(*[variables[i][d] for i in idx]) for d in exposed])
        ss.add(z3.Or(solid,cut))
        terms[sum(v)][tuple((d,tuple(idx)) for d in exposed)]+=1
    for j,counts in enumerate(terms):
        td=[]
        for keys,c in counts.items():
            if keys:
                td.append((z3.Or(*[z3.And(*[variables[i][d] for i in ids]) for d,ids in keys]),c))
        if td:ss.add(z3.PbEq(td,T[j]))
        elif T[j]:return 'unsat'
    status=ss.check()
    if status!=z3.sat:return str(status)
    if not verify_positive:return "sat"
    model=ss.model()
    chosen=[next(d for d,x in enumerate(row) if z3.is_true(model[x])) for row in variables]
    for b,a in [(2,1),(5,2),(4,1)]:
        # Compara los coeficientes contando sólo las columnas de la unión, sin expandir todas las cajas.
        height={}
        for f,d in zip(F,chosen):
            side=[b*(t+1)-(b-a)*(i==d) for i,t in enumerate(f)]
            for x,y in product(range(side[0]),range(side[1])):height[x,y]=max(height.get((x,y),0),side[2])
        delta=Counter()
        for (x,y),v in height.items():delta[x+y]+=1;delta[x+y+v]-=1
        actual=list(accumulate(delta[j] for j in range(b*(n-1)+a-2)))
        w=[a if i==p else b for i in range(n)]
        N=sum(w);num=Counter({0:1})
        for B in L:num[N-sum(w[i] for i in B)]-=1
        for i,wi in enumerate(w):num[N-wi]+=sum(i in B for B in L)-1
        assert actual==[sum(c*comb(j-i+2,2) for i,c in num.items() if i<=j) for j in range(N-2)]
    return 'sat'

def main():
    rng=Random(437819);st=Counter()
    for n in range(5,13):
        for _ in range(35):
            big=[]
            for _ in range(2*n):
                B=set(rng.sample(range(n),rng.randrange(3,min(n,8))))
                if all(len(B&A)<=1 for A in big):big.append(B)
            L=lines(n,big)
            p=rng.randrange(n)
            s=check(n,L,p)
            if s:
                st[s]+=1
                if s=='unsat' and st[s]<=5:print('fallo',n,p,sorted(sorted(B) for B in big),flush=True)
    print(dict(st),flush=True)
if __name__=='__main__':main()
