"""Reparto con anchos heterogéneos. Comprueba distancias y geometrías racionales."""
from collections import Counter
from itertools import combinations
from math import comb,gcd
from random import Random


def S(w):return comb(w,2)//2


def rowboard(w,b):
    mass=sum(j*n for j,n in b.items());assert mass%w==0
    if not mass:return []
    if w==1:return [(1,)]*mass
    if w==3:
        assert b[1]>=b[2]
        n=b[1]-b[2];assert n%3==0
        return [(3,)]*b[3]+[(1,3)]*b[2]+[(1,2,3)]*(n//3)
    m=w//2;f=w-m;B=b.copy();R=[(w,)]*B[w];B[w]=0
    for i in range(1,m+(w%2)):
        n=B[w-i];assert B[i]>=n
        R.extend([(i,w)]*n);B[i]-=n;B[w-i]=0
    if w%2:
        H=mass//w-len(R)
        options=[]
        for shift in range(w):
            x=Counter({j:(m*B[j]+shift)//w for j in range(2,m+1)})
            x[1]=m*H-sum(j*v for j,v in x.items());y=B-x
            if 0<=x[1]<=B[1] and (m<5 or x[1]-x[2]>=S(m)) and (f<5 or y[1]-y[2]>=S(f)) and (m==2 or x[1]>=x[2]) and (f==2 or y[1]>=y[2]):
                options.append(x);break
        assert options,(w,B)
        x=options[0]
        L=rowboard(m,x);D=rowboard(f,B-x)
    else:
        r=rowboard(m,B);k=len(r)//2;L,D=r[:k],r[k:]
    assert len(L)==len(D)
    R.extend(tuple(l)+tuple(c+m for c in h) for l,h in zip(L,D))
    return R


def split(rest,b,D):
    # Conservamos una reserva de ordinarias para cada rama, incluso con área pequeña.
    if len(rest)==1:return [b]
    w,A=rest[0];B=sum(v for _,v in rest[1:]);left=S(w)
    right=sum(S(u) for u,_ in rest[1:])+(len(rest)-1)*comb(D+1,2)
    if A<=left:
        x=Counter({1:A})
    elif B<=right:
        x=b-Counter({1:B})
    else:
        den=A+B-left-right;num=A-left
        x=Counter({j:num*b[j]//den for j in range(2,D+1)})
        x[1]=A-sum(j*n for j,n in x.items())
    assert all(0<=x[j]<=b[j] for j in set(x)|set(b))
    if B<=right and A>left:
        return [x]+[Counter({1:area}) for wid,area in rest[1:]]
    return [x]+split(rest[1:],b-x,D)


def probar(sizes,esp,stats):
    W=sum(sizes);D=max(esp)-1;areas=Counter();strips=[];start=0
    for i,g in enumerate(sizes):
        h=W-start-g
        if h:areas[g]+=g*h;strips.append((start,g,h))
        start+=g
    assert min(areas)>=D
    demand=Counter({j:sum(v for l,v in esp.items() if l>j) for j in range(1,D+1)})
    assert sum(j*n for j,n in demand.items())==sum(areas.values())
    req=sum(S(w) for w in areas)+(len(areas)-1)*comb(D+1,2)
    if esp[2]<req:return
    A=sorted(areas.items());p=split(A,demand,D);E=set();U=set();seq={};at=Counter()
    for (w,area),profile in zip(A,p):
        rows=rowboard(w,profile);assert len(rows)*w==area;seq[w]=rows
    for x,w,h in strips:
        for y in reversed(range(h)):
            cuts=seq[w][at[w]];at[w]+=1
            E.update((x+i,y) for i in range(w));U.update((x+c-1,y) for c in cuts)
    dist={}
    for q in sorted(E,key=sum,reverse=True):
        if q in U:dist[q]=0;continue
        x,y=q;dist[q]=1+min(dist[r] for r in ((x+1,y),(x,y+1)) if r in E)
    h=Counter(dist.values());want=Counter({z:sum((l-z-1)*n for l,n in esp.items() if l>z+1) for z in range(D)})
    assert h==want;stats['espacios']+=1;stats['casillas']+=len(E);stats['varios_anchos']+=len(A)>1
    stats['mcd_uno']+=gcd(*areas.keys())==1


def main():
    r=Random(858319);stats=Counter()
    for _ in range(140):
        s=r.randint(4,12);d=r.randint(max(s-1,8),21);sizes=[d+r.randrange(5) for i in range(s)]
        rays=[];start=0
        for g in sizes:rays.append(list(range(start,start+g)));start+=g
        used=set();esp=Counter()
        for i in range(350):
            line=sorted(r.choice(q) for q in r.sample(rays,r.randint(3,s)))
            pairs=set(combinations(line,2))
            if not pairs&used:used|=pairs;esp[len(line)]+=1
        esp[2]=sum(a*b for a,b in combinations(sizes,2))-len(used)
        probar(sizes,esp,stats)
    print(dict(stats))
if __name__=='__main__':main()
