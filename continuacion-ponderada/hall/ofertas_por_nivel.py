"""Relajación de prefijos que cobra cada oferta y las brechas ya consumidas."""
import rev_prefijos_tres_dobles as base
from collections import defaultdict
from itertools import accumulate
from pathlib import Path


def posible(k,q,D,prefix,cap,t):
    if t<=0:return True
    if t>k//2:return False
    seq=[];d0=[0]+list(accumulate(D))
    for j in range(1,q+1):
        max_x=min(t,len(seq)+cap[j-1]);seq=seq+[j]*(max_x-len(seq))
        budgets=[min(d0[j]-d0[i-1],prefix[j-1]-(i-1)) for i in range(1,j+1)]
        mass=0;paid=[0]*j;best=0
        for pos,height in enumerate(seq,1):
            mass+=height+1
            if mass>k:break
            if all(p+(j-i)*(t-pos)<=b for i,(p,b) in enumerate(zip(paid,budgets))):best=pos
            for i in range(height):paid[i]+=mass-i-1
        seq=seq[:best]
    return len(seq)==t


def main():
    base.feasible_extra=posible;rs=defaultdict(lambda:[0,0,0]);f=Path(__file__).resolve().parents[1]/'raiz/tres_dobles_alturas.dat'
    for row in f.read_text().splitlines():
        J,k,K,e,*hs=map(int,row.split());z=rs[J];n=sum(base.survives(J,k,K,e,h) for h in hs)
        z[0]+=bool(n);z[1]+=n
        if n:z[2]=max(z[2],k+K-6)
    for j,v in sorted(rs.items()):print(j,*v)
if __name__=='__main__':main()
