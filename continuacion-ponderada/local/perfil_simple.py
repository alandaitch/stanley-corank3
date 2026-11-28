"""Sustituye perfiles firmados por espacios simples construidos explícitamente."""
from collections import Counter
from fractions import Fraction
from itertools import combinations,permutations,product
from math import comb,gcd
from random import Random


def incidence(m,blocks):
    taken=[e for L in blocks for e in combinations(sorted(L),2)]
    assert len(taken)==len(set(taken))
    return list(blocks)+list(set(combinations(range(m),2))-set(taken))


def numerator(ws,lines,z):
    total=sum(ws)+z;P=Counter({0:1});num_lines=len(lines)+z*len(ws)+comb(z,2)
    for L in lines:P[total-sum(ws[i] for i in L)]-=1
    for i,x in enumerate(ws):
        P[total-x-1]-=z;degree=sum(i in L for L in lines)+z
        P[total-x]+=degree-1
    P[total-2]-=comb(z,2);P[total-1]+=z*(len(ws)+z-2)
    P[total]=-sum(P.values());return P


def profile(ws,space):
    avg=Counter()
    for L in space:avg[sum(ws[p] for p in L)]+=1
    for p,w in enumerate(ws):avg[w]-=sum(p in L for L in space)-1
    return avg


def construct(ws,space,rng):
    C=sum(ws);c=Counter(ws);delta=profile(ws,space)
    K=max(max(delta),max(c)+1)
    def inventory(z):
        return {k:delta[k]+z*(c[k-1]-c[k]) for k in range(3,K+1)}
    z=0
    while True:
        a=inventory(z);n=C+z;free=comb(n,2);count=0
        for k,g in sorted(a.items(),reverse=True):
            if g<0:break
            if not g:continue
            b=comb(k,2);prior=count+(g-1)*b
            if prior*b>=free:break
            count+=b*g
        else:break
        z+=max(1,z//9)
        if z>20000:raise ArithmeticError((ws,z))
    pairs=set();Lprime=[]
    for k,g in sorted(a.items(),reverse=True):
        for _ in range(g):
            while True:
                block=tuple(sorted(rng.sample(range(n),k)));es=set(combinations(block,2))
                if not pairs&es:break
            pairs.update(es);Lprime.append(block)
    old=numerator(ws,space,z);new=Counter({0:1});e2=comb(n,2)-len(pairs)
    new[n-2]-=e2
    for b in Lprime:new[n-len(b)]-=1
    new[n-1]+=2*e2+sum(map(len,Lprime))-n
    new[n]=-sum(new.values())
    assert old==new
    if n<=90:
        complete=incidence(n,Lprime)
        assert numerator([1]*n,complete,0)==old
    return z,len(Lprime)


def choose_values(k):
    P=[0,1]
    while len(P)<k:
        a=P[-1]+1
        while True:
            Q=P+[a];r=[Fraction(y-x,z-x) for x,y,z in permutations(Q,3)]
            if len(set(r))==len(r):break
            a+=1
        P.append(a)
    return P


def gcdline(a,b):
    x,y=b[1]-a[1],a[0]-b[0];z=-x*a[0]-y*a[1];g=gcd(x,y)
    if x<0 or (x==0 and y<0):g=-g
    return x//g,y//g,z//g


def grid(k,d,rng):
    P=choose_values(k);coords=list(product(P,repeat=d));target=(k+1)**d-k**d
    while True:
        x=[rng.randint(-10**7,10**7) for j in range(d)]
        y=[rng.randint(-10**7,10**7) for j in range(d)]
        pts=[(sum(a*b for a,b in zip(v,x)),sum(a*b for a,b in zip(v,y))) for v in coords]
        if len(set(pts))<len(pts):continue
        hist=Counter(gcdline(u,v) for u,v in combinations(pts,2));out=Counter(hist.values())
        if set(out)=={1,comb(k,2)} and out[comb(k,2)]==target:break
    return len(pts),target


if __name__=='__main__':
    rng=Random(159753);maximum=synth=total=0
    for case in range(64):
        m=rng.randint(4,8);coords=list(range(m));rng.shuffle(coords)
        blocks=[tuple(sorted(coords[:rng.randrange(3,m)]))] if m>=5 else []
        space=incidence(m,blocks)
        if case<45:ws=[rng.randint(1,2) for i in range(m)]
        else:ws=[3 if i==0 else 2 if i<=2 else 1 for i in range(m)]
        if max(ws)==1:ws[0]=2
        z,L=construct(ws,space,rng)
        maximum=max(maximum,z);synth+=L;total+=1
    print('Espacios ponderados',total,'mayor cantidad de genéricos',maximum,'rectas largas sustitutas',synth)
    for k,d in ((3,2),(3,3),(3,4),(4,2),(4,3),(5,2),(5,3),(6,2),(7,2)):
        N,L=grid(k,d,rng);print('Plantilla racional k,d=',(k,d),'puntos',N,'rectas de tamaño k',L)
