"""Verifica el sobreconjunto de proyecciones y su primer momento independiente."""
from fractions import Fraction
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path
from math import comb
from random import Random
import sys

def moment(j,k,K,e,col,H,a):
    V=k+K-6;gp=K-2*a
    if not(0<=gp<=V and k-(3-a)>4):return
    if (a==2 and col) or (a==3 and not col):return
    if (a and H>j+2) or (not a and H!=K):return
    multi=[3] if col else [2]*3
    if a>=2:multi=multi[1:]
    if any(j+2<2*t for t in multi):return
    # Cuenta incidencias posibles de rectas puras por la desigualdad cuadrática exacta.
    low=H+2*(e-1);high=min(V*e,H+(e-1)*min(H,j+2))
    while high>=low and high*(high-V)>V*e*(e-1):high-=1
    if high<low:return
    def r1(I,gs):
        pure=I-(gp if a==0 else 0)-2*(e-(a==0))
        one=3*V-a*gp-sum(t*g for t,g in zip(multi,gs))
        many=sum(2*t+g-2 for t,g in zip(multi,gs))
        return pure+one+many
    return r1(low,[j+2-2*t for t in multi]),r1(high,[0]*len(multi))

def contribution(m,z):
    c=comb(m,2)-1
    return [int(m==z),int(m<=z),(m-2)*int(m<=z),c*int(m<=z),int(m>=z),max(0,m-z+1)]

def compare(table,j,source,stats):
    grouped=defaultdict(set)
    for line in source.read_text().splitlines():
        a=line.split()
        if len(a)==6 and a[:2]==['r',str(j)]:
            k,K,e,H=map(int,a[2:])
            if e>=2:grouped[k,K,e].add(H)
    rows={}
    for line in table.read_text().splitlines():
        v=list(map(int,line.split()));key=tuple(v[1:5]);assert v[0]==j and key not in rows
        rows[key]=v[5:]
    for (k,K,e),hs in grouped.items():
        for col in (0,1):
            valid=[b for H in hs for a in range(4) if (b:=moment(j,k,K,e,col,H,a)) is not None]
            if not valid:continue
            record=rows[k,K,e,col];mx=j+2
            residual=k*K+comb(k,2)-e+1-col-(comb(mx,2)-1)
            assert residual>=0
            for z in range(3,mx+1):
                for t in range(6):
                    weighted=[Fraction(contribution(m,z)[t],comb(m,2)-1) for m in range(3,mx+1)]
                    low=min(weighted)*residual+contribution(mx,z)[t]
                    up=max(weighted)*residual+contribution(mx,z)[t]
                    lo=-((-low.numerator)//low.denominator);hi=up.numerator//up.denominator
                    if all(contribution(m,z)[t]==m-2 for m in range(3,mx+1)):
                        lo=max(lo,min(mini for mini,_ in valid));hi=min(hi,max(maxi for _,maxi in valid))
                    observed=record[(z-3)*12+2*t:(z-3)*12+2*t+2]
                    assert observed[0]<=lo and hi<=observed[1],(key,z,t,lo,hi,observed)
                    stats['proyecciones']+=1
            stats['cajas_necesarias']+=1
    stats['cajas_archivadas']+=len(rows)

def instances(stats):
    rng=Random(414205)
    for case in range(250):
        n=rng.randint(17,42);used=set()
        long=[]
        for _ in range(160):
            z=rng.choice([3,3,4,5,6,7,8,9,10]);ell=tuple(sorted(rng.sample(range(n),z)))
            p=set(combinations(ell,2))
            if not p&used:
                long.append(ell);used|=p
        lines=long+[pair for pair in combinations(range(n),2) if pair not in used]
        d=set(rng.sample(range(n),3));V=n-3
        wt=lambda g:len(g)+len(d&set(g))
        ranked=sorted(lines,key=wt,reverse=True);A=ranked[0];K=wt(A);j=wt(ranked[1])-2;k=V+6-K
        pure=[l for l in lines if not set(l)&d];e=len(pure);H=max(map(len,pure));a=len(d&set(A));col=any(d<=set(l) for l in lines)
        if k-(3-a)<=4:continue
        b=moment(j,k,K,e,col,H,a)
        R=sum(max(0,wt(l)-2) for l in ranked[1:])
        assert b is not None and b[0]<=R<=b[1]
        assert sum(comb(wt(l),2)-1 for l in ranked[1:])==K*k+comb(k,2)-e+1-col
        stats['espacios']+=1;stats['con_J_7']+=j==7

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'raiz';stats=Counter()
    compare(path/'cajas_amplias_7.dat',7,path/'rondas_con_grados.log',stats)
    instances(stats)
    print(dict(stats))
