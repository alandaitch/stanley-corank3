"""Agrega centros libres a una geometría genuina con dos pesos interiores."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations
from random import Random
from dos_pesos_mixtos import hgeo,lineas_completas
from sonda_modulos_pares import seq

def bridge(k,m,P,Q,B,C):
    t,bb,cc=P;u=min(k-1,m);r=max(0,2*((u-1)//2));M=B+C
    real=min(r,2*(t//2));realHigh=min(r,2*(Q[0]//2));parts=[]
    for j in range(r//2):
        if 2*j<real:parts += [M,M];continue
        bparts=[2*B] if bb else [B,B];bb-=int(bb>0)
        cparts=[2*C] if cc else [C,C];cc-=int(cc>0)
        parts+=bparts+cparts if 2*j<realHigh else cparts+bparts
    up=[a-r*M for a in seq(k-1,m,Q,B,C) if a>r*M]
    t-=real;k-=r;m-=r
    start=(bb,t,cc,k-t-2*bb,m-t-2*cc);weights=(2*B,M,2*C,B,C)
    @lru_cache(None)
    def complete(count):
        if not any(count):return ()
        x=sum((a-b)*w for a,b,w in zip(start,count,weights));idx=bisect_right(up,x)
        for i,(amount,w) in enumerate(zip(count,weights)):
            if not amount or idx<len(up) and x+w>up[idx]+B:continue
            n=list(count);n[i]-=1;tail=complete(tuple(n))
            if tail is not None:return (w,)+tail
        return None
    tail=complete(start);assert tail is not None
    return parts+list(tail)
def check(lines,H,B,C,w,order):
    beta=w[min(B)];gamma=w[min(C)];alive=set(range(len(w)));prev=[];corners=[];height=0;st=0
    def match(p,A):
        gs=[L&A for L in lines if p in L and L&A]
        data=(sum(bool(S&B) and bool(S&C) for S in gs),sum(len(S)==2 and S<=B for S in gs),sum(len(S)==2 and S<=C for S in gs))
        return gs,data
    while not any(alive<=L for L in lines):
        hs=H&alive
        if hs:p=next(i for i in order if i in alive)
        elif B&alive:p=max(B&alive,key=lambda x:match(x,alive-{x})[1][0])
        else:p=min(C&alive)
        alive.remove(p);gs,P=match(p,alive);k=len(B&alive);m=len(C&alive);V=sum(w[i] for i in alive)
        if p in H:
            if hs=={p} and k and not any(alive<=L for L in lines):
                q=max(B&alive,key=lambda x:match(x,alive-{x})[1][0]);Q=match(q,alive-{q})[1]
                parts=bridge(k,m,P,Q,beta,gamma)
            else:
                parts=[sum(w[i] for i in T) for T in gs if T&(B|C)]
                parts += [w[i] for i in reversed(order) if i in alive]
            cuts=list(accumulate(parts))[:-1]
        elif p in B:cuts=list(seq(k,m,P,beta,gamma))
        else:cuts=list(accumulate(sum(w[i] for i in g) for g in gs))[:-1]
        assert Counter(y-x for x,y in zip([0]+cuts,cuts+[V]))==Counter(sum(w[i] for i in g) for g in gs)
        if st:assert all(any(c<=a<=c+w[p] for a in prev) for c in cuts)
        prev=cuts;st+=1;height+=w[p];corners.extend((c,V-c,height) for c in cuts)
    heights={};d=Counter();N=sum(w)
    for X,Y,Z in corners:
        assert min(X,Y,Z)>0 and X+Y+Z==N
        for x in range(X):
            for y in range(Y):heights[x,y]=max(heights.get((x,y),0),Z)
    for (x,y),z in heights.items():d[x+y]+=1;d[x+y+z]-=1
    h=list(accumulate(d[t] for t in range(N-2)));assert h==hgeo(lines,w)
    return st,sum(h)
def main():
    rng=Random(89534);stats=Counter()
    for j in range(180):
        h=1 if j%2 else rng.randint(2,5);k=rng.randint(2,9);m=rng.randint(2,9)
        H=set(range(h));B=set(range(h,h+k));C=set(range(h+k,h+k+m))
        beta,gamma=sorted(rng.choices(range(1,8),k=2),reverse=True)
        w=[rng.randint(1,8)]+[rng.randrange(2*beta,2*beta+5) for _ in range(h-1)]+[beta]*k+[gamma]*m
        alltr=list(combinations(range(len(w)),3));rng.shuffle(alltr);used=set();tr=[]
        for t in alltr:
            e=set(combinations(t,2))
            if len(set(t)&H)<=1 and e.isdisjoint(used) and rng.randrange(4):
                tr.append(t);used|=e
        s,v=check(lineas_completas(len(w),tr),H,B,C,w,sorted(H))
        stats.update(espacios=1,monomios=v,pisos=s,un_centro=int(h==1),con_HBB=int(any(len(set(t)&B)==2 and set(t)&H for t in tr)))
    print(dict(stats))
if __name__=='__main__':main()
