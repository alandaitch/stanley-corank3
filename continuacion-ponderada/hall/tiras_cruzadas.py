"""Empaca rectas 3H1L y 1H3L en tiras ajustadas a sus dos paredes."""
from itertools import combinations,accumulate
from collections import Counter
from pathlib import Path
from math import comb
from random import Random
from dos_pesos_mixtos import hgeo,lineas_completas
from impares_22 import level,neighborhood

def layout(h,l,X,Y,A,b):
    u=h//3;v,s=divmod(l,3);cols=[0]*u;left=X
    for i in range(u):cols[i]=min(s,left);left-=cols[i]
    for i in range(u):t=min(left,l-cols[i]);cols[i]+=t;left-=t
    assert not left and cols==sorted(cols,reverse=True);loss={};FH=set();FL=set()
    for j,d in enumerate(cols):
        if d:FH.add((3*j,h-3-3*j,0))
        for i in range(d):loss[3*j,h-1+i]=2*A;loss[3*j+1,h-1+i]=A
    left=Y
    for j in reversed(range(v)):
        col=s+3*j;height=3*sum(t>col for t in cols);n=min(left,h-height);left-=n
        if n:FL.add((0,col,l-3-col))
        for i in range(h-n,h):
            for d in (1,2):
                assert (i,h-1+col+d) not in loss
                loss[i,h-1+col+d]=d*b
    return loss,FH,FL,left

BASE=Path(__file__).parent
small={}
for ln in (BASE/'paredes_tres_pequeno.cert').read_text().splitlines():
    m,k,q,t,_,*masks=ln.split();small[int(m),int(q)]=[int(w,16) for w in masks]

def core(m,counts,F):
    if m<3 or counts.get(m,0)>0:return set()
    q,t=counts.get(4,0),counts.get(3,0);D=m-3;T=level(D)
    if m<=24:
        need=sum(1<<i for i,p in enumerate(T) if p in F)
        R=next(k for k in small[m,q] if k&need==need);pool={v for i,v in enumerate(T) if R>>i&1};C={p for p in level(D-1) if set(neighborhood(p))<=pool}
    else:
        C=set([p for p in level(D-1) if min(p)>0 and p[0]%2 and p[2]%2][:q]);pool=F|{v for v in T if min(v)>0 and v[2]%2}|{s for p in C for s in neighborhood(p)}
    must=F|{x for c in C for x in neighborhood(c)};R=must|set(sorted(pool-must)[:t+3*q-len(must)]);assert len(R)==t+3*q
    return {(x,x+y+1) for x,y,z in T if (x,y,z) not in R}

def check(h,l,L,A,b):
    H=set(range(h));S=[(len(g&H),len(g-H)) for g in L];types=Counter(S);X,Y=types[3,1],types[1,3];vals,F,G,k=layout(h,l,X,Y,A,b)
    if k:return None
    hc=Counter(a for a,z in S if a>=2);lc=Counter(z for a,z in S if z>=2);I=core(h,hc,F);J=core(l,lc,G)
    w=[A]*h+[b]*l;W=sum(w);P=list(accumulate(w));dm={};num=Counter()
    for d in range(1,h+l-1):
        for i in range(h+l-1-d):
            j=i+d;keep=(i,j) in I if j<h-1 else (i-h,j-h) in J if i>=h else (i,j) not in vals
            z=0 if keep else min(w[i+1]+dm.get((i+1,j),0),w[j]+dm.get((i,j-1),0));dm[i,j]=z
            if i<h and j>=h-1:assert z==vals.get((i,j),0),(h,l,X,Y,i,j,z,vals.get((i,j),0))
            sides=(w[i],P[j]-P[i]-z,w[j+1]);start=(P[i-1] if i else 0)+W-P[j+1]
            for n in range(4):
                for xs in combinations(sides,n):num[start+sum(xs)]+=(-1)**n
    Hvec=hgeo(L,w);assert Hvec==[sum(v*comb(d-k+2,2) for k,v in num.items() if d>=k) for d in range(W-2)];return sum(Hvec),X,Y

def main():
    rng=Random(394);st=Counter()
    for k in range(180):
        h,l=[rng.randrange(4,19) for _ in range(2)];heavy=list(range(h));light=list(range(h,h+l));used=set();big=[]
        for _ in range(20*(h+l)):
            a=rng.choice((1,3));g=set(rng.sample(heavy,a)+rng.sample(light,4-a));pairs=set(combinations(sorted(g),2))
            if used.isdisjoint(pairs):used|=pairs;big.append(g)
        for _ in range(3*(h+l)):
            g=rng.sample(rng.choice((heavy,light)),rng.choice((3,4)));pairs=set(combinations(sorted(g),2))
            if used.isdisjoint(pairs):used|=pairs;big.append(set(g))
        res=check(h,l,lineas_completas(h+l,big),7,3)
        if res:st.update(geometrías=1,monomios=res[0],HHHL=res[1],HLLL=res[2]);st['ambos']+=int(res[1]>0 and res[2]>0)
        else:st['sin tira']+=1
    print(dict(st))
if __name__=='__main__':main()
