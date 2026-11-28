"""Cotas exteriores independientes para las historias y los saldos de cada nivel."""
from collections import Counter
from itertools import accumulate
from math import comb
from pathlib import Path
from random import Random
import sys
from rev_cronologia_cotas import trace

def extended(k,K,J,U,q,lo,hi,area,deltas,force,last=()):
    n=K+k-1
    P=[q]+[1]*(U-1);Q=[q]*U
    for i,fixed in enumerate(last):P[i]=Q[i]=fixed
    L=lo.copy();H=hi.copy();reserve=0
    while True:
        state=(tuple(P),tuple(Q),tuple(L),tuple(H),reserve)
        if any(u>v for u,v in zip(P,Q)) or any(u>v for u,v in zip(L,H)):return False
        w=[2]+[1]*(J-1)
        total_lo=sum(v*t for v,t in zip(L,w));total_hi=sum(v*t for v,t in zip(H,w))
        if not total_lo<=area<=total_hi:return False
        oldL=L.copy();oldH=H.copy()
        for j in range(J):
            others_lo=total_lo-w[j]*oldL[j];others_hi=total_hi-w[j]*oldH[j]
            L[j]=max(L[j],-((others_hi-area)//w[j]));H[j]=min(H[j],(area-others_lo)//w[j])
        for j in reversed(range(J-1)):
            d,f=deltas[j]
            L[j]=max(L[j],L[j+1]+d);H[j]=min(H[j],H[j+1]+f)
            L[j+1]=max(L[j+1],L[j]-f);H[j+1]=min(H[j+1],H[j]-d)
        remaining=list(reversed(list(accumulate((p+1 for p in reversed(P))))))
        if remaining[0]+J-q+reserve>n:return False
        spent_min=list(accumulate((p+1 for p in P),initial=0))
        spent_max=list(accumulate((p+1 for p in Q),initial=0))
        for i in range(1,J+1):
            total_under=total_over=0
            for r in range(U):
                min_rows=max(remaining[r]+reserve,n-spent_max[r]-(J-max(i,P[r])))
                total_under+=max(1,min(k,min_rows-i))
                total_over+=max(1,min(k,n-spent_min[r]-i))
                if P[r]>=i:L[i-1]=max(L[i-1],total_under)
                if Q[r]<i:H[i-1]=min(H[i-1],total_over-1)
                if L[i-1]>=total_over:P[r]=max(P[r],i)
                if H[i-1]<total_under:Q[r]=min(Q[r],i-1)
            # Una oferta posterior todavía puede fallar por falta de filas.
        P=list(reversed(list(accumulate(reversed(P),max))))
        Q=list(accumulate(Q,min))
        if state==(tuple(P),tuple(Q),tuple(L),tuple(H),reserve):return P,Q,L,H

def sanity():
    rng=Random(77713);stat=Counter()
    for _ in range(10000):
        J=rng.randint(2,12);K=rng.randint(J+2,2*J+4);k=rng.randint(J+1,10*J)
        z=[rng.randrange(8) for i in range(J)];z[-1]+=1
        R=[sum((j-i+1)*z[j] for j in range(i,J)) for i in range(J)]
        profile,offers=trace(K,k,R)
        if len(profile)<2:continue
        U=rng.randint(1,len(profile));px=tuple(profile[:rng.randint(0,min(U,3))])
        lo=[max(1,r-rng.randrange(10)) for r in R];hi=[r+rng.randrange(10) for r in R]
        delta=[(max(0,a-b-rng.randrange(3)),a-b+rng.randrange(3)) for a,b in zip(R,R[1:])]
        out=extended(k,K,J,U,profile[0],lo,hi,R[0]+sum(R),delta,0,px)
        # Sólo se garantizan filas posteriores si éste fue un cobro completo.
        # Una traza censurada en un fallo puede perder dichas filas.
        assert out,(K,k,J,R,profile,U)
        p,c,l,h=out
        assert all(a<=b<=d for a,b,d in zip(p,profile[:U],c)),(k,K,J,R,profile,offers,U,px,out,lo,hi,delta)
        assert all(a<=b<=d for a,b,d in zip(l,R,h))
        stat['trazas conservadas']+=1
    return stat

def main():
    folder=Path(__file__).resolve().parent.parent/'raiz'
    sys.path.insert(0,str(folder))
    import cronologia_acoplada as geom
    geom.history=extended
    stat=sanity()
    source=Path(sys.argv[1]) if len(sys.argv)>1 else folder/'cronologia_y_grados_10.log'
    passes=int(sys.argv[2]) if len(sys.argv)>2 else 1
    for row in source.read_text().splitlines():
        if not row.startswith('r '):continue
        j,k,K,e,H=map(int,row.split()[1:])
        stat['escenarios']+=1
        if geom.possible(j,k,K,e,H,stat,passes,True):
            print(row,flush=True);stat['restantes']+=1
    print(dict(stat))
if __name__=='__main__':main()
