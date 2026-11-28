"""Genera rayos por complemento ortogonal y cámaras por las extensiones del orden producto."""
from fractions import Fraction as Q
from itertools import combinations,accumulate
from math import gcd,lcm
from functools import reduce
from pathlib import Path

def ray(A):
    a=[list(map(Q,r)) for r in A];piv=[];j=0
    for c in range(5):
        k=next((k for k in range(j,len(a)) if a[k][c]),None)
        if k is None:continue
        a[k],a[j]=a[j],a[k];d=a[j][c];a[j]=[v/d for v in a[j]]
        for k in range(len(a)):
            if k!=j:a[k]=[v-a[k][c]*u for v,u in zip(a[k],a[j])]
        piv.append(c);j+=1
        if j==4:break
    if len(piv)!=4:return None
    free=next(iter(set(range(5))-set(piv)));v=[0]*5;v[free]=1
    for row,c in zip(a,piv):v[c]=-row[free]
    if min(v)<0:return None
    den=lcm(*(Q(x).denominator for x in v));z=[int(den*x) for x in v];g=reduce(gcd,z);return tuple(accumulate([0]+[t//g for t in z]))

def main():
    pairs=list(combinations(range(6),2));hs={tuple(int(i==j) for i in range(5)) for j in range(5)}
    for a,b,c,d in combinations(range(6),4):
        hs.add(tuple(int(a<=i<b)-int(c<=i<d) for i in range(5)))
    rays=sorted(set(filter(None,(ray(A) for A in combinations(hs,4)))))
    ch=[]
    def dfs(order,rest):
        if not rest:ch.append(order);return
        for a,b in rest:
            if not any((u,v)!=(a,b) and u<=a and v<=b for u,v in rest):
                dfs(order+[(a,b)],rest-{(a,b)})
    dfs([],set(pairs));print(len(rays),len(ch))
    for w in rays:print(*w)
    for c in ch:
        valid=[i for i,w in enumerate(rays) if (s:=[w[a]+w[b] for a,b in c])==sorted(s)]
        print(len(valid),*valid)
if __name__=='__main__':main()
