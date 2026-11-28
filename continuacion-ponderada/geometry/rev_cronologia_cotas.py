"""Propagación entera de límites por ronda. El programa de origen sólo suministra las cotas LP."""
from itertools import accumulate
from collections import Counter
from pathlib import Path
from math import comb
import sys
from random import Random
from bisect import bisect_left


def permits(k,K,J,U,q,lo,hi):
    n=K+k-1
    low=[q]+[1]*(U-1)
    high=[q]*U
    while True:
        prior=(list(low),list(high))
        # Usar al menos low rondas en orden futuro y a lo sumo high en el pasado.
        future=list(reversed(list(accumulate(v+1 for v in reversed(low)))))
        if future[0]>n:return False
        before_lo=before_hi=0
        mincost=[0]*J;maxcost=[0]*J
        for t in range(U):
            for i in range(1,J+1):
                largest=min(k,max(1,n-before_lo-i))
                maxcost[i-1]+=largest
                if maxcost[i-1]<=lo[i-1]:low[t]=max(i,low[t])
            if low[t]>high[t]:return False
            for i in range(1,J+1):
                available=max(future[t],n-before_hi-J+max(i,low[t]))
                smallest=min(k,max(1,available-i))
                mincost[i-1]+=smallest
                if mincost[i-1]>hi[i-1]:high[t]=min(high[t],i-1)
            if low[t]>high[t]:return False
            before_hi+=1+high[t];before_lo+=1+low[t]
        for i in reversed(range(U-1)):low[i]=max(low[i],low[i+1])
        for i in range(1,U):high[i]=min(high[i],high[i-1])
        if any(l>u for l,u in zip(low,high)):return False
        if prior==(low,high):return True


def trace(K,k,needs):
    rows=list(range(1,k))+[k]*K
    pending=list(needs);offers=[];counts=[]
    while any(pending):
        while pending and not pending[-1]:pending.pop()
        p=len(pending)
        if len(rows)<=p:break
        base=rows[-p-1];h=[min(k,base+p-1-i) for i in range(p)]
        q=next((i for i in range(p) if pending[i]<h[i]),p)
        if not q:break
        offers.append(h[0]);counts.append(q)
        del rows[-q-1:]
        for j in range(q,p):
            for t in range(1+(j==0)):
                idx=bisect_left(rows,pending[j])
                if idx==len(rows):return counts,offers
                rows.pop(idx)
        pending=[pending[j]-h[j] for j in range(q)]
    return counts,offers


def controls():
    rng=Random(981244);stat=Counter()
    for _ in range(2500):
        J=rng.randrange(2,14);K=rng.randint(J+2,3*J)
        k=rng.randint(J+1,12*J);nums=[rng.randrange(3) for j in range(J)]
        nums[-1]+=1
        R=[sum((j+1)*n for j,n in enumerate(nums[i:])) for i in range(J)]
        hist,offers=trace(K,k,R)
        if len(hist)<2:continue
        q=hist[0];expect=sum(v>=k-J for v in R[q:])
        if K-q-1>=expect+2:
            assert offers[1]==k
            stat['segundas ofertas completas']+=1
        assert permits(k,K,J,len(hist),q,R,R)
        stat['trazas aritméticas']+=1
    return stat


def verify():
    import numpy as np
    folder=Path(__file__).resolve().parent.parent/'raiz'
    sys.path.insert(0,str(folder))
    from relajacion_tres_lapices import setup
    from grados_sin_dobles import test
    stat=controls()
    for line in (folder/'rondas_con_grados.log').read_text().splitlines():
        if not line.startswith('r 11 '):continue
        J,k,K,e,H=map(int,line.split()[1:])
        stat['tuplas J11']+=1
        for a in range(4):
            for col in range(2):
                if not any(test(J,k,K,e,H,a,b,c) for b in range(4) for c in (0,1)
                           if not (b==2 and col or b==3 and not col)):continue
                relax=setup(J,k,K,e,H,a,col)
                if relax is None:continue
                lp,R,_=relax
                if lp.dual(np.zeros_like(R[0]))<0:continue
                lo=[-lp.dual(-r) for r in R];hi=[lp.dual(r) for r in R]
                for q in range(1,J+1):
                    if hi[q-1]<k or (q<J and lo[q]>=k):continue
                    need=max(0,e+col-comb(J,2)+comb(J-q,2))
                    assert need
                    if need>k//2:continue
                    B=K-q-1;high=sum(x>=k-J for x in hi[q:])
                    upfront=1+(B>=high+2)
                    stat['historias examinadas']+=1
                    stat['segunda garantizada']+=upfront==2
                    assert not permits(k,K,J,need+upfront,q,lo,hi),(k,K,e,H,a,col,q)
    print(dict(stat))
if __name__=='__main__':verify()
