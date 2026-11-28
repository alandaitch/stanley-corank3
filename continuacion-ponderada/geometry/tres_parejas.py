"""Ensaya tres paredes sobre el núcleo uniforme con pesos individuales."""
from random import Random
from itertools import permutations,accumulate,combinations
from collections import Counter
from math import gcd

def solve(w,colors):
    n=len(w);N,M=sorted(range(n),key=w.__getitem__)[-2:]
    g=0
    for i,a in enumerate(w):
        if i not in (M,N):g=gcd(g,a)
    def mate(c,u):
        return next((v if x==u else x for x,v in colors[c] if u in (x,v)),None)
    def part(c,u):
        z=mate(c,u);return [u] if z is None else [u,z]
    def pairs(c):
        match=[list(e) for e in colors[c]];used={v for e in match for v in e}
        return match+[[u] for u in range(n) if u not in used]
    for A,B,C in permutations(range(3)):
        start=part(A,N);end=part(A,M)
        if M in start:continue
        middle=[p for p in pairs(A) if N not in p and M not in p]
        order=start+sum(middle,[])+end[::-1]
        def montar(c,small,big,prev,step):
            # pequeña: primera clase del orden; grande: última clase.
            initial=part(c,small);last=part(c,big)
            midd=[p for p in pairs(c) if small not in p and big not in p]
            if any(sum(w[v] for v in p)>step+g for p in midd):return []
            if big in initial:return [initial]+midd
            if len(last)>1 and w[last[-1]]>w[prev]:return []
            return [initial]+midd+[last]
        b=montar(B,N,M,order[-2],w[M]);c=montar(C,M,N,order[1],w[N])
        if not b or not c:continue
        P=[0]+list(accumulate(w[v] for v in order));W=P[-1]
        XZ=set(accumulate(sum(w[v] for v in ss) for ss in [start]+middle+[end]))-{W}
        XY=set(accumulate(sum(w[v] for v in ss) for ss in b))-{W}
        YZ=set(accumulate(sum(w[v] for v in ss) for ss in c))-{W}
        for i,j in combinations(range(1,n),2):
            X,Y,Z=P[i],P[j]-P[i],W-P[j]
            assert any(X<=t<=W-Z for t in XZ)
            assert any(X<=t<=W-Y for t in XY)
            assert any(Z<=t<=W-Y for t in YZ)
        return [A,B,C],M in part(B,N) or M in part(C,N)
    return None

def main():
    R=Random(8146);st=Counter()
    for n in range(3,39):
        for _ in range(100):
            edges=set();c=[]
            for j in range(3):
                v=list(range(n));R.shuffle(v);t=set()
                for k in range(0,n-1,2):
                    s=tuple(sorted(v[k:k+2]))
                    if s not in edges and R.randrange(7):t.add(s);edges.add(s)
                c.append(t)
            w=[R.randint(1,25) for x in range(n-2)]
            lim=sum(sorted(w)[-2:]);N=R.randrange(lim,lim+11);M=R.randrange(N,N+14)
            w.extend((N,M));R.shuffle(w)
            if _%5==0:w=[R.randint(2,8)]*n
            if _%5==1:
                b=R.randrange(3,33)
                w=[b]*(n-2)+[R.randrange(b,2*b),R.randrange(b,2*b)]
                R.shuffle(w)
            if _%5==2:
                b=R.randrange(3,12);low=[R.randrange(1,9)*b for i in range(n-2)]
                lim=max(max(low),sum(sorted(low)[-2:])-b)
                w=low+[R.randrange(lim,lim+b+1),R.randrange(lim,lim+b+1)];R.shuffle(w)
            ans=solve(w,c)
            assert ans,(w,c)
            st['casos']+=1;st['rama_dos_mayores_juntos']+=ans[1];st['cajas']+=(n-1)*(n-2)//2
    print(dict(st))
if __name__=='__main__':main()
