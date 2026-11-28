"""Audita por mochilas aditivas y enumeración la cobertura de rectas exteriores pequeñas."""
from math import comb
from functools import cache
from itertools import accumulate
from pathlib import Path
import sys
SEMILLAS=('012010123','012301201','010123012','012301012','01230123','0120123012','0123012301','0120123',
          '0123010123','01230120123','0123012010123','01230120101230101201230101201','0123012010123012')
def pesos(W,w):
    labels=[int(w[j%len(w)]) for j in range(W-1)]
    assert labels[0]==0 and all(b in (0,a+1) for a,b in zip(labels,labels[1:]))
    return [tuple(sum(max(g-1-i,0) for i,l in enumerate(labels[:g-1]) if l==j) for g in range(W+1))
            for j in (1,2,3)]
def inferiores(W,w):
    ds=(3,5,10);out=[]
    for d,coef in zip(ds,pesos(W,w)):
        @cache
        def f(n,s):
            if n==0:return 0 if s==0 else 10**9
            return min(comb(g,2)-d*coef[g]+f(n-g,max(s-1,0)) for g in range(1,min(n,W-4)+1))
        out.append(d*coef[W]-comb(W,2)+f(W,5))
    return tuple(out)

if __name__=='__main__':
    no=[]
    for W in range(5,201):
        ok=False
        for w in SEMILLAS[:3]:
            vals=inferiores(W,w)
            if all(x>=1-d for x,d in zip(vals,(3,5,10))):ok=True;break
        if not ok:no.append(W)
    print('pendientes por cotas separadas',no,flush=True)
