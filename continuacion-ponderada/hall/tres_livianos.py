"""Reconstruye el ideal ponderado al tener tres clases livianas colineales."""
from itertools import combinations,accumulate
from collections import Counter
from pathlib import Path
from random import Random
from math import comb
from dos_pesos_mixtos import hgeo,lineas_completas
from impares_22 import level,neighborhood

base=Path(__file__).parent
caps={tuple(map(int,v[:3])):int(v[-1],16) for s in (base/'pared_exacta_tres.cert').read_text().splitlines() if (v:=s.split())}
global_caps={}
for line in (base/'paredes_tres_pequeno.cert').read_text().splitlines():
    m,k,q,t,_,*rows=line.split();global_caps[int(m),int(q)]=int(rows[0],16)

def face(h,q,t,c):
    D=h-3;T=level(D);F={(3*i,D-3*i,0) for i in range(c)}
    if (h,q,c) in caps or (not c and h<=24):
        R=caps[h,q,c] if (h,q,c) in caps else global_caps[h,q];pool={p for i,p in enumerate(T) if R>>i&1};cent={p for p in level(D-1) if set(neighborhood(p))<=pool}
    else:
        cent=set([p for p in level(D-1) if p[0]%2==0 and p[2]%2==1][:q]);pool={p for p in T if p[2]%2}|F|{s for p in cent for s in neighborhood(p)}
    assert len(cent)==q;must={s for p in cent for s in neighborhood(p)}|F;rem=must|set(sorted(pool-must)[:t+3*q-len(must)])
    assert len(rem)==t+3*q and (not c or rem&{v for v in T if v[2]==0}==F)
    return {(x,x+y+1) for x,y,z in T if (x,y,z) not in rem}

def mixed(h,n,X,T,A,b,principal):
    c=(X+2)//3;d,v=divmod(n-3*c,2);loss={};guard=[];slots=[]
    for z in range(c):
        i=3*z;used=min(3,X-3*z)
        for j in range(h-1,h-1+used):loss[i,j]=2*A;loss[i+1,j]=A
        slots.extend((i,j) for j in range(h-1+used,h+2));guard.append((i+2,h-1))
    for p in range(d):
        i=3*c+2*p;slots.extend((i,j) for j in range(h-1,h+2));guard.append((i+1,h-1))
    if v:guard.append((n-1,h-1))
    if X:slots.extend(k for k in guard if k[0]<k[1]);assert len(slots)>=T
    else:assert T<=len(slots)
    for k in slots[:T]:assert k not in loss;loss[k]=A
    if principal:loss[h-1,h]=b;loss[h-1,h+1]=2*b
    return loss

def audit(L,h,A,b):
    H=set(range(h));mt=Counter((len(s&H),len(s-H)) for s in L if len(s)>2);X=mt[3,1];T=mt[2,1];P=int(mt[1,3]>0);n=h-P;q,t=mt[4,0],mt[3,0]+X
    # Cada 3H1L produce un triple del núcleo; los demás puntos de L tienen rango dos.
    I=face(h,q,t,(X+2)//3);ex=mixed(h,n,X,T,A,b,P);w=[A]*h+[b]*3;N=sum(w);prefix=list(accumulate(w));height={};num=Counter()
    for d in range(1,h+2):
        for i in range(h+2-d):
            j=i+d;keep=(i,j) in I if j<h-1 else i<h and (i,j) not in ex
            y=0 if keep else min(w[i+1]+height.get((i+1,j),0),w[j]+height.get((i,j-1),0));height[i,j]=y
            if i<h and j>=h-1:assert y==ex.get((i,j),0),(h,n,X,T,i,j,y,ex.get((i,j),0))
            sides=(w[i],prefix[j]-prefix[i]-y,w[j+1]);off=(prefix[i-1] if i else 0)+N-prefix[j+1]
            for k in range(4):
                for part in combinations(sides,k):num[off+sum(part)]+=(-1)**k
    Hvec=hgeo(L,w);assert [sum(y*comb(d-j+2,2) for j,y in num.items() if j<=d) for d in range(N-2)]==Hvec
    return sum(Hvec),X,T,P

def sample(h,r):
    principal={h,h+1,h+2};host=r.randrange(2);big=[];used=set()
    if host:principal.add(h-1)
    big.append(principal);used.update(combinations(sorted(principal),2));eligible=set(range(h-host))
    for l in range(h,h+3):
        free=set(eligible)
        for _ in range(2*h):
            k=r.choice((2,3))
            if len(free)<k:continue
            S={*r.sample(sorted(free),k),l};pairs=set(combinations(sorted(S),2))
            if used.isdisjoint(pairs):big.append(S);used|=pairs;free-=S
    for _ in range(7*h):
        k=r.choice((3,4));
        if k>h:continue
        S=set(r.sample(range(h),k));pairs=set(combinations(sorted(S),2))
        if used.isdisjoint(pairs):big.append(S);used|=pairs
    return lineas_completas(h+3,big)

def main():
    r=Random(8526);stats=Counter()
    for h in list(range(3,19))+[24,27,32]:
        for _ in range(13):
            L=sample(h,r)
            if any(set(range(h))<=l for l in L):continue
            for A,b in ((5,2),(3,2)):
                v,x,t,p=audit(L,h,A,b);stats.update(casos=1,monomios=v,HHHL=x,HHL=t,HLLL=p)
    print(dict(stats))
if __name__=='__main__':main()
