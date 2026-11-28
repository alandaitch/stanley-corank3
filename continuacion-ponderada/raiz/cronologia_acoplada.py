"""Propaga intervalos de prefijos y de demandas dentro de un área conocida."""
from collections import Counter
from itertools import accumulate
from functools import cache
from math import comb
from pathlib import Path
from argparse import ArgumentParser
import numpy as np
from relajacion_tres_lapices import setup,C
from rectas_compatibles import restrict,alternatives

def history(k,K,J,U,q,lo,hi,physical,deltas,force,last=()):
    n=k+K-1;w=[2]+[1]*(J-1)
    pref=[q]+[1]*(U-1);cap=[q]*U
    for i,v in enumerate(last):pref[i]=cap[i]=v
    l=lo.copy();h=hi.copy()
    while True:
        old=(tuple(pref),tuple(cap),tuple(l),tuple(h))
        if any(a>b for a,b in zip(pref,cap)) or any(a>b for a,b in zip(l,h)):return False
        mixed=sum(x*y for x,y in zip(l,w));total=sum(x*y for x,y in zip(h,w))
        if not mixed<=physical<=total:return False
        for i in range(J):
            l[i]=max(l[i],h[i]+(physical-total+w[i]-1)//w[i])
            h[i]=min(h[i],old[2][i]+(physical-mixed)//w[i])
        for i,(dl,dh) in enumerate(deltas):
            l[i]=max(l[i],l[i+1]+dl);h[i]=min(h[i],h[i+1]+dh)
            l[i+1]=max(l[i+1],l[i]-dh);h[i+1]=min(h[i+1],h[i]-dl)
        fut=list(reversed(list(accumulate(z+1 for z in reversed(pref)))))
        if fut[0]+J-q>n:return False
        beforelo=beforehi=0;costlo=[0]*J;costhi=[0]*J
        for t in range(U):
            for i in range(1,J+1):
                u=min(k,max(1,n-beforelo-i));costhi[i-1]+=u
                if costhi[i-1]<=l[i-1]:pref[t]=max(i,pref[t])
                if i>cap[t]:h[i-1]=min(h[i-1],costhi[i-1]-1)
                avail=max(fut[t],n-beforehi-J+max(i,pref[t]))
                v=min(k,max(1,avail-i));costlo[i-1]+=v
                if costlo[i-1]>h[i-1]:cap[t]=min(cap[t],i-1)
                if i<=pref[t]:l[i-1]=max(l[i-1],costlo[i-1])
            if pref[t]>cap[t]:return False
            beforelo+=pref[t]+1;beforehi+=cap[t]+1
        for i in range(U-2,-1,-1):pref[i]=max(pref[i],pref[i+1])
        for i in range(1,U):cap[i]=min(cap[i],cap[i-1])
        if old==(tuple(pref),tuple(cap),tuple(l),tuple(h)):return pref,cap,l,h

def assess(J,k,K,e,H,a,col,groups,iterations=0,fix2=False):
    fam=setup(J,k,K,e,H,a,col)
    if not fam:return False
    s,R,D=fam;restrict(J,k,K,e,H,a,col,s,groups)
    zero=np.zeros_like(R[0])
    if s.dual(zero)<0:return False
    hi=[s.dual(v) for v in R];lo=[-s.dual(-v) for v in R]
    physical=k*K+comb(k,2)-e+1-col
    for q in range(1,J+1):
        if hi[q-1]<k or (q<J and lo[q]>=k):continue
        need=max(0,e+col-comb(J,2)+comb(J-q,2))
        if not need:return True
        if need>k//2:continue
        offset=len(s.rows)
        s.le(-R[q-1],-k)
        if q<J:s.le(R[q],k-1)
        survives=False
        if s.dual(zero)>=0:
            l=[-s.dual(-v) for v in R];h=[s.dual(v) for v in R]
            diff=[(-s.dual(-v),s.dual(v)) for v in D[:-1]]
            high=sum(v>=k-J for v in h[q:]);U=need+1+int(K-q-1>=high+2)
            def test(last):
                count=len(s.rows);L=l;Hh=h;result=False
                for it in range(iterations+1):
                    good=history(k,K,J,U,q,L,Hh,physical,diff,0,last)
                    if not good:break
                    pref,cap,low,up=good
                    if it==iterations:result=True;break
                    for i,row in enumerate(R):
                        if low[i]>L[i]:s.le(-row,-low[i])
                        if up[i]<Hh[i]:s.le(row,up[i])
                    if s.dual(zero)<0:break
                    L=[-s.dual(-r) for r in R];Hh=[s.dual(r) for r in R]
                    if L==low and Hh==up:result=True;break
                del s.rows[count:];del s.rhs[count:]
                if hasattr(s,'matrix'):del s.matrix
                return result
            if test(()) and (not fix2 or any(test((q,b)) for b in range(1,q+1))):survives=True
        del s.rows[offset:];del s.rhs[offset:]
        if hasattr(s,'matrix'):del s.matrix
        if survives:return True
    return False

def possible(J,k,K,e,H,stats,n,fix):
    if not H:return True
    for a in range(4):
        for c in range(2):
            for groups in alternatives(J,k,K,e,H,a,c):
                stats['testigos']+=1
                if assess(J,k,K,e,H,a,c,groups,n,fix):return True
    return False
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('src',type=Path);p.add_argument('J',type=int);p.add_argument('--minv',type=int,default=0);p.add_argument('--iter',type=int,default=0);p.add_argument('--segunda',action='store_true');opt=p.parse_args();stats=Counter()
    for line in opt.src.read_text().splitlines():
        if not line.startswith(f'r {opt.J} '):continue
        J,k,K,e,H=map(int,line.split()[1:])
        if k+K-6<opt.minv:continue
        stats['considerados']+=1
        if possible(J,k,K,e,H,stats,opt.iter,opt.segunda):print(line,flush=True);stats['pendientes']+=1
    print(dict(stats))
