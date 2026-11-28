"""Auditoría independiente. Requiere z3-solver y el certificado de geometry."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from itertools import accumulate
from z3 import Real, SolverFor, Or, unsat

@cache
def profile(word,level):
    # Segunda diferencia entera, luego corregimos la primera diferencia para cerrar el ciclo.
    digits=tuple(map(int,word)); p=len(digits);h=digits.count(level)
    assert digits[0]==0 and all(b==0 or b==a+1 for a,b in zip(digits,digits[1:]+(0,)))
    assert max(digits)<=4
    curv=[p*(p*(z==level)-h) for z in digits]
    deriv=[0]+list(accumulate(curv))[:-1]
    period=sum(deriv); ds=[0]+list(accumulate(p*y-period for y in deriv))
    assert ds[-1]==0
    return ds[:-1], h, p   # ds guarda p*D

def bounds(word,W,large,level):
    ds,h,p=profile(word,level);hi=max(ds);lo=min(ds)
    if large:
        a=max(Q(ds[n%p],n) for n in range(1,p+1))
        e=max(Q(ds[r]-ds[(r+s)%p],s) for s in range(5,5+p) for r in range(p))
        error=max(a+Q(2*(hi-lo),W),e+Q(2*hi,W))
    else:
        error=max(Q(ds[n%p],n)+Q(ds[n%p]-ds[W%p],W-n) for n in range(1,W-4))
    return Q(h,p)-2*error/(p**3*W)

def check():
    src=Path(__file__).resolve().parents[1]/'geometry'/'seis_cubiertas.cert'
    u,v=Real('u'),Real('v');need=[(10-u-v)/30,(5+v)/30,(3*v+u)/30,u/15]
    cases=words=checks=0;tags=set();rng=Random(91863)
    for line in src.read_text().splitlines():
        tag,*ws=line.split();assert tag not in tags;tags.add(tag);large=tag.startswith('T');W=int(tag.removeprefix('T'));s=SolverFor('QF_LRA');s.add(u>=0,u<=v,v<=1)
        for word in ws:
            vals=[bounds(word,W,large,j) for j in range(1,5)]
            s.add(Or(*[f*c.denominator>c.numerator for f,c in zip(need,vals)]));words+=1
            for _ in range(2):
                n=W+rng.randrange(120) if large else W;parts=sorted(rng.sample(range(1,n),rng.randrange(5,min(n,15))));groups=[b-a for a,b in zip([0]+parts,parts+[n])]
                mass=0;cnt=[0]*5
                for i in range(n-1):
                    f=n-1-i-sum(max(0,g-1-i) for g in groups);mass+=f;cnt[int(word[i%len(word)])]+=f
                assert all(Q(a,mass)>=c for a,c in zip(cnt[1:],vals));checks+=1
        result=s.check();assert result==unsat,(tag,s.model());cases+=1
    assert tags=={str(w) for w in range(43,100)}|{'T100'}
    print('dominios UNSAT',cases,'palabras',words,'controles exactos sobre particiones',checks)
if __name__=='__main__':check()
