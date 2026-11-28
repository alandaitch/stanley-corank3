"""Revisión local de la contribución por intervalo, incluidos los pisos entre rayos."""
from collections import Counter
from itertools import pairwise
from random import Random
def verify(groups,S,intervals):
    last=None;total=0;stats=Counter();expected=Counter()
    for g,spans in zip(groups,intervals):
        for x,a,t in spans:
            assert 0<=t*(a+1)<=x and x+a<=g-1
            for k in range(2,a+1):expected[k]+=1+2*t
        for k in range(2,g):expected[k]+=1
        for h in reversed(range(g)):
            walls=[(0,h)] if h else []
            for x,a,t in spans:
                u=t*(a+1)
                if u<=h<u+a:
                    delta=u+a-h;walls.append((x+a-delta,x+a))
                elif h<u:
                    split=h%(a+1);walls += [(x,x+split),(x+split,x+a)]
            sites=sorted({0,S}|{i for i in range(S+1) if not any(p<i<q for p,q in walls)})
            if last is not None:assert all(x in last or x+1 in last for x in sites)
            if S:assert sites[1]>=h
            for x,y in pairwise(sites):
                if y>x+1:stats[y-x]+=1
            last=set(sites);total+=1
    assert stats==expected
    return total
def main():
    r=Random(57117);stats=Counter()
    for _ in range(550):
        groups=sorted(r.choices(range(1,39),k=r.randint(1,10)))
        S=groups[-1]-1+r.randrange(6);intervals=[]
        for g in groups:
            spans=[];x=0
            while x+2<g:
                a=r.randint(2,min(10,g-1-x))
                t=r.randint(0,x//(a+1))
                spans.append((x,a,t));x+=a+r.randrange(4)
                stats.update(intervalos=1,rectas=1+2*t)
            intervals.append(spans)
        stats.update(casos=1,pisos=verify(groups,S,intervals))
    print(dict(stats))
if __name__=='__main__':main()
