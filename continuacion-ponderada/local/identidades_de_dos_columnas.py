"""Enumera identidades primitivas de particiones y teselas físicas de dos columnas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd
from rev_placa_bipartita_completa import shapes

def partitions(n,lim,parts):
    if n==0:yield ();return
    if not lim or not parts or n>lim*parts:return
    for x in range(min(n,lim),0,-1):
        for a in partitions(n-x,x,parts-1):yield (x,)+a

def subset_sums(a,k):
    mask=1
    for x in a:mask|=mask<<x
    return mask&~(1|(1<<k))

def fit(a,b):
    cap=max(a+b);k=sum(a);n=Counter(a+b);gs=sorted(set(n)-{1})
    target=tuple(n[i] for i in gs)
    st={(0,(0,)*len(gs))};opts=set()
    for s in [1,*gs]:
        for h in shapes(s):
            if all(j in gs for j in h):
                opts.add((s,tuple(h.count(t) for t in gs)))
    opts=tuple(sorted(opts,reverse=True))
    @lru_cache(None)
    def rec(k,targ):
        if k==0:return not any(targ)
        for s,c in opts:
            if s<=k and all(x<=y for x,y in zip(c,targ)) and rec(k-s,tuple(y-x for x,y in zip(c,targ))):return True
        return False
    return rec(k,target)

def main():
    maximum=7;stats=Counter();bad={}
    for k in range(1,maximum**2+1):
        ps=[(a,subset_sums(a,k)) for a in partitions(k,maximum,2*maximum-1)]
        for i,(a,sa) in enumerate(ps):
            for b,sb in ps[i:]:
                M=max(a[0],b[0])
                if len(a)+len(b)>a[0]+b[0] or sa&sb:continue
                stats[M]+=1
                if not fit(a,b):bad.setdefault(M,[]).append((a,b))
    print('Identidades primitivas por máximo',dict(stats))
    print('Fallos por máximo',{j:len(ns) for j,ns in bad.items()})
    for j in bad:print(j,bad[j][:10])
if __name__=='__main__':main()
