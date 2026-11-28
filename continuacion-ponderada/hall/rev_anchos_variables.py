"""Evalúa cada ancho saturando franjas y contrasta con el resto triangular cerrado."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def claim(D,sizes,ext):
    W=sum(sizes);j=D;bad={};traces={};given=Counter()
    for i,g in enumerate(sizes):
        h=sum(sizes[:i]);given[D]+=h*(g//D)
        for pow in (1<<u for u in range(D.bit_length()-1)):
            if g&pow:given[pow]+=h
    demand=Counter({i:sum(v for l,v in ext.items() if l>i) for i in range(1,D+1)})
    h=0
    while j>=2:
        h+=given[j]
        ask=demand[j]+sum(demand[k] for k in range(j//2+1,j))
        demand[j]=0
        for i in range(1,j//2):
            assert demand[i]>=demand[j-i]
            demand[i]-=demand[j-i];demand[j-i]=0
        h-=ask
        unavailable=sum(sum(sizes[:k])*(g%j) for k,g in enumerate(sizes))
        available=sum(i*q for i,q in demand.items())
        assert available-unavailable==h*j
        def F(a):
            s=a%j;u=min(s,j-1-s);U=comb(u+1,2)
            return U+(comb(a+1,2)-U)%j
        assert available==sum(F(l-1)*v for l,v in ext.items())
        bad[j]=h<0;traces[j]=h*j
        h*=2;j//=2
    return bad,traces


def main():
    rng=Random(642657);st=Counter()
    for z in range(600):
        n=rng.randint(4,18);D=1<<(n-2).bit_length()
        sizes=[rng.randint(1,25) for _ in range(n)]
        rays=[];x=0
        for g in sizes:rays.append(list(range(x,x+g)));x+=g
        used=set();ext=Counter()
        for _ in range(4*x):
            q=sorted(rng.choice(r) for r in rng.sample(rays,rng.randint(3,n)))
            pairs=set(combinations(q,2))
            if not used&pairs:used|=pairs;ext[len(q)]+=1
        ext[2]=sum(a*b for a,b in combinations(sizes,2))-len(used)
        failures,slack=claim(D,sizes,ext)
        st['espacios']+=1;st['condiciones']+=len(failures)
        st['aceptados']+=not any(failures.values())
    # En PG(2,3) sobre F3, cuatro rayos de tres y nueve exteriores de cuatro.
    failures,_=claim(4,[3]*4,{4:9})
    assert failures[2]
    print(dict(st),'rechazo correcto de PG(2,3)')
if __name__=='__main__':main()
