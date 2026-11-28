"""Reconstrucción independiente del parche de Hall para dos bloques homogéneos."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,test_ideal
from obstaculo_peso import witness

def allowed(vertices,L):
    if len(vertices)<3 or any(vertices<=B for B in L):return set()
    local={frozenset(B&vertices) for B in L if len(B&vertices)>1}
    n=len(vertices);_,rows=witness(n,tuple(sorted(map(len,local),reverse=True)))
    pairs=set()
    for z,row in enumerate(rows):
        for t in list(accumulate(row))[:-1]:
            x=sum(row)-t-1;y=t-1
            pairs.add((x+1,x+y+2))
    return pairs

def run(h,s,A,b,L,rng):
    H=set(range(h));U=set(range(h,h+s));w=[A]*h+[b]*s
    hp=allowed(H,L);up=allowed(U,L)
    # Conservar los ápices internos elegidos por el ideal dilatado.
    globalpairs={(i,j) for i in range(1,h+s) for j in range(i+1,h+s)
                 if (i<h<=j or i==h) or (i<h and j<h and (i,j) in hp)
                    or (i>h and (i-h,j-h) in up)}
    drop=set();cross=0
    for a in range(h):
        g=[len(B&U) for B in L if a in B and B&U]
        assert all(v<=1+A//b for v in g) and (a<h-1 or all(v<=2 for v in g))
        assert sum(g)==s
        rng.shuffle(g)
        start=h
        for t in g:
            for z in range(1,t):
                drop.add((a+1,start+z));cross+=1
            start+=t
    assert drop<=globalpairs
    P=[0,*accumulate(w)]
    I=set()
    for i,j in globalpairs-drop:
        I.update(product(range(P[i]),range(P[j]-P[i]),range(P[-1]-P[j])))
    W=sum(w)
    num=Counter({0:1})
    for B in L:num[W-sum(w[i] for i in B)]-=1
    for i,a in enumerate(w):num[W-a]+=sum(i in B for B in L)-1
    hv=tuple(sum(d*comb(j-i+2,2) for i,d in num.items() if i<=j) for j in range(W-2))
    test_ideal(I,hv)
    return len(I),cross

def main():
    rng=Random(195731);st=Counter()
    for d in range(70):
        h=rng.randrange(1,7);s=rng.randrange(3,10);A=rng.randrange(2,8);b=rng.randrange(1,A+1)
        H=set(range(h));U=set(range(h,h+s));allbig=[]
        for a in range(h):
            tmax=2 if a==h-1 else min(s,1+A//b)
            rem=set(U)
            for _ in range(s*2):
                if len(rem)<2:break
                t=rng.randrange(2,min(tmax,len(rem))+1)
                B={a,*rng.sample(sorted(rem),t)}
                if all(len(B&C)<=1 for C in allbig):
                    allbig.append(B);rem-=B
        for V in [H,U]:
            if len(V)<3:continue
            for _ in range(2*len(V)):
                B=set(rng.sample(sorted(V),rng.randrange(3,len(V)+1)))
                if all(len(B&C)<=1 for C in allbig):allbig.append(B)
        L=lines(h+s,allbig)
        if any(len(B)==h+s for B in L):continue
        v,m=run(h,s,A,b,L,rng)
        st['casos']+=1;st['monomios']+=v;st['recortes_cruzados']+=m
        st['rectas_mixtas_con_cuatro_livianos']+=sum(bool(H&B) and len(U&B)>=4 for B in L)
    print(dict(st))
if __name__=='__main__':main()
