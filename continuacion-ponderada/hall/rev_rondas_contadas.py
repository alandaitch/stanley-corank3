"""Comprueba las cotas de prefijos directamente en geometrías sobre cuerpos primos."""
from math import comb,isqrt
from random import Random
from itertools import combinations
from collections import Counter
from ofertas_por_nivel import posible


def affine(field,points):
    lines=[]
    for x in range(field):
        line=[z for z in points if z[0]==x]
        if len(line)>1:lines.append(line)
    for a in range(field):
        for b in range(field):
            line=[z for z in points if (z[1]-a*z[0]-b)%field==0]
            if len(line)>1:lines.append(line)
    assert sum(comb(len(l),2) for l in lines)==comb(len(points),2)
    return lines


def check(sizes,k,K,st):
    J=max(sizes)-2;D=[sum(x>=i+2 for x in sizes) for i in range(1,J+1)]
    R=[sum(D[i:]) for i in range(J)]
    inventory=[k]*K+list(range(k-1,0,-1));rounds=[];states=[]
    while R and any(R):
        n=len(R)
        if len(inventory)<=n:break
        offers=[min(k,inventory[n]+n-i) for i in range(n+1)]
        q=next((i for i in range(n) if R[i]<offers[i+1]),n)
        if q:del inventory[:q+1]
        valid=True
        for i,r in enumerate(R[q:],q):
            if r:
                for _ in range(1+(i==0)):
                    idx=next((j for j in reversed(range(len(inventory))) if inventory[j]>=r),None)
                    if idx is None:valid=False;break
                    inventory.pop(idx)
            if not valid:break
        if not valid:break
        R=[a-b for a,b in zip(R[:q],offers[1:])];states.append((q,R[0] if R else 0));
        if q and offers[0]>offers[1]:rounds.append(q)
    n=len(rounds)
    cap=[]
    for j,d in enumerate(D,1):
        v=0
        while v+1+(j+1)*comb(v+1,2)<=d:v+=1
        cap.append(v+1)
    for t in {0,n,n//2}:
        assert posible(k,J,D,[sum(D[:j]) for j in range(1,J+1)],cap,t)
        if t:st['secuencias_por_nivel']+=1
    st['rondas_contadas']+=n;st['maximo_por_caso']=max(st['maximo_por_caso'],n)
    debt=0
    for j in range(1,J+1):
        first=next((s for q,s in states if q<=j),0);cap=sum(D[:j]);assert first<=cap
        X=sum(p<=j for p in rounds);assert X<=1+isqrt(cap)
        debt+=X;assert (j+2)*n<=k+debt
        st['indices']+=1


def main():
    rng=Random(24255);st=Counter()
    for i in range(700):
        q=(3,5,7,11)[i%4];points=[(x,y) for x in range(q) for y in range(q)];rng.shuffle(points)
        pts=points[:rng.randint(q+2,len(points))];lines=affine(q,pts);double=set(rng.sample(pts,3))
        lens=sorted([len(l)+sum(v in double for v in l) for l in lines],reverse=True)
        K,*sizes=lens;k=len(pts)+3-K
        if k>max(sizes)-2:check(sizes,k,K,st)
        st['matroides']+=1
    print(dict(st))
if __name__=='__main__':main()
