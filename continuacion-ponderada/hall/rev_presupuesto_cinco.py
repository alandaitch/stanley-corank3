"""Control del tope de rondas por longitud del prefijo, con centro de peso cinco."""
from itertools import combinations
from collections import Counter
from random import Random
from math import comb,isqrt
from bisect import bisect_left
from dos_pesos_mixtos import lineas_completas

def caso(W,ls,p,st):
    rayos=[len(L)-1 for L in ls if p in L]
    ex=[len(L) for L in ls if p not in L]
    m=[len(L)+4*(p in L) for L in ls];K=max(m);m.remove(K);J=max(m)-2;k=W+5-K
    if J>=k:return
    d={j:sum(t>=j+2 for t in ex) for j in (1,2,3)}
    R=[sum(max(v-j-1,0) for v in m)-(len(rayos)-1)*max(4-j,0) for j in range(1,J+1)]
    need=R[:];free=list(range(1,k))+[k]*K;reg=Counter()
    while any(need):
        while need and not need[-1]:need.pop()
        n=len(need)
        if len(free)<=n:return
        low=free[-1-n]
        off=[min(k,low+n-i) for i in range(n+1)]
        j=next((i for i in range(n) if need[i]<off[i+1]),n)
        if j and off[0]>off[1]:reg[j]+=1
        if j:del free[-j-1:]
        for b in range(j,n):
            for _ in range(1+(b==0)):
                ix=bisect_left(free,need[b])
                if ix==len(free):return
                free.pop(ix)
        need=[x-z for x,z in zip(need[:j],off[1:])]
    T=sum(reg.values());hs={}
    for j in d:
        v=0
        while v+1+(j+1)*comb(v+1,2)<=d[j]:v+=1
        hs[j]=v
        assert reg[j]<=1+v
    for M in (3,4,5):assert M*T<=k+sum((M-j-1)*(1+hs[j]) for j in range(1,M-1))
    assert 2*T<=k and 3*T<=k+1+isqrt(d[1])
    G=sorted(rayos,reverse=True)
    if len(G)>=3 and G[2]>=3:
        H=max(ex);Q=max(H,G[0]);arr=G[1:]+[G[0]]
        def D(x):return sum(max(y-x+1,0) for y in ex+G)-max(0,Q-x+1)
        efrac=0;cum=1
        for x in arr:
            if x>=3 and cum<=W-Q and D(x)<cum:efrac+=1
            cum+=x
        if efrac:
            assert any(D(x)<min(W-Q,1+sum(z for z in G if z>=x)-G[0]-x) for x in set(G) if 3<=x<=G[2])
        st['paredes']+=1
    st.update(espacios=1,rondas=T,prefijos_uno=reg[1],prefijos_dos=reg[2],prefijos_tres=reg[3])
def main():
    r=Random(7585);st=Counter()
    for p in (5,7,11,13):
        pt=[(x,y) for x in range(p) for y in range(p)]
        ll=[frozenset(i for i,(a,b) in enumerate(pt) if b==(m*a+t)%p)
            for m in range(p) for t in range(p)]
        ll += [frozenset(i for i,(a,b) in enumerate(pt) if a==v) for v in range(p)]
        for _ in range(25):
            F={0}|set(r.sample(range(1,len(pt)),r.randint(3*p-1,len(pt)-1)))
            idx={x:i for i,x in enumerate(sorted(F))}
            ef=[{idx[x] for x in L&F} for L in ll if len(L&F)>=3 and r.random()<.97]
            caso(len(F)-1,lineas_completas(len(F),ef),0,st)
    for it in range(80):
        W=r.randint(12,55);tmp=set()
        lines=[]
        for _ in range(3*W):
            l=set(r.sample(range(W+1),r.randint(3,9)))
            ps=set(combinations(sorted(l),2))
            if tmp.isdisjoint(ps):lines.append(l);tmp|=ps
        caso(W,lineas_completas(W+1,lines),0,st)
    for i,dm in [(2,4),(3,3),(4,2)]:
        for v in range(dm,2000):
            assert i*comb(v,2)+(i-1)*v+5>10
            assert (i-1)*comb(v+1,2)+i*v+7-2*i>15
    print(dict(st))
if __name__=='__main__':main()
