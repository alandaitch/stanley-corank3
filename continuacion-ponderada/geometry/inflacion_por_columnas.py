"""Infla incidencias auténticas de longitudes variadas. Contrasta las distancias globales."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from columnas_transversales import matrix

def test(macro,q,h,st):
    # Asigna un diseño transversal concreto distinto para cada recta macroscópica.
    A=matrix(h-1,q);data=[Counter() for _ in range(h-1)];ext=[];allpairs=set()
    for line in macro:
        for j,p in enumerate(line):
            if j:data[p-1][j]+=1
        for x,y in product(range(q),repeat=2):
            vec=[p*q+(x*j+y)%q if j<q else p*q+x for j,p in enumerate(line)]
            ext.append(len(vec))
            for pair in combinations(vec,2):
                assert pair not in allpairs;allpairs.add(pair)
    assert len(allpairs)==h*(h-1)//2*q*q
    total=Counter();prev=[]
    for t,source in enumerate(A,1):
        row=[]
        for d,v in zip(data,source):
            for j,qty in d.items():row.extend([j]*(qty*v))
        assert sum(row)==q
        cuts={v-1 for v in accumulate(row)}
        for x in reversed(range(q)):
            now=[0]*(q*t)
            for y in reversed(range(q*t)):
                east=prev[y] if y<len(prev) else 10**8
                north=now[y+1] if y+1<len(now) else 10**8
                now[y]=0 if x in cuts else min(north,east)+1;total[now[y]]+=1
            prev=now
    goal=Counter()
    for ell,qty in Counter(ext).items():
        goal.update({j:qty*(ell-1-j) for j in range(ell-1)})
    assert total==goal
    st.update(disenos=1,celdas=sum(total.values()),longitudes_mezcladas=len(set(ext))>=3)

def main():
    st=Counter();rng=Random(1109)
    for h,q in ((5,5),(8,7),(11,11),(14,13),(17,17),(20,19),(24,23)):
        for k in range(4):
            macro=[]
            for _ in range(2*h):
                group=set(rng.sample(range(h),rng.randint(3,min(8,h))))
                if all(len(old&group)<=1 for old in macro):macro.append(group)
            for a,b in combinations(range(h),2):
                if not any(a in l and b in l for l in macro):macro.append({a,b})
            test(list(map(sorted,macro)),q,h,st)
    print(dict(st))
if __name__=='__main__':main()
