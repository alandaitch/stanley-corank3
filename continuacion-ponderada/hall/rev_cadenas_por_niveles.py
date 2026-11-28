"""Compara el criterio voraz de capacidades fijadas con pilas enumeradas."""
from itertools import combinations_with_replacement,product
from collections import Counter
from random import Random


def f(x,k):return x+int(0<x<k)
def g(x,k):return x-int(0<x<k)


def greedy(C,R,k):
    if min(R)<0:return None
    U=[C[0]]
    for c in C[1:]:U.append([min(b,g(a,k)) for a,b in zip(U[-1],c)])
    sig=[0]*len(C[0]);usada=[]
    for u,t in zip(reversed(U),reversed(R)):
        s=[f(x,k) for x in sig];extra=t-sum(s)
        if extra<0:return None
        for i in range(len(s)):
            if s[i]>u[i]:return None
            add=min(extra,u[i]-s[i]);s[i]+=add;extra-=add
        if extra:return None
        assert s==sorted(s,reverse=True)
        sig=s;usada.append(tuple(s))
    return tuple(reversed(usada))


def main():
    rng=Random(220417);st=Counter()
    for _ in range(1000):
        k=rng.randrange(2,7);n=rng.randrange(1,5);p=rng.randrange(1,5)
        C=[sorted((rng.randrange(k+1) for _ in range(n)),reverse=True) for _ in range(p)]
        V=[tuple(reversed(x)) for x in combinations_with_replacement(range(k+1),n)]
        actual={((),tuple([k]*n))}
        for row in C:
            viable=set()
            for seq,prev in actual:
                for v in V:
                    if all(a<=c and f(a,k)<=b for a,b,c in zip(v,prev,row)):
                        viable.add((seq+(sum(v),),v))
            actual=viable
        res={z for z,_ in actual}
        for _ in range(100):
            R=tuple(rng.randint(0,sum(c)+1) for c in C)
            assert (greedy(C,R,k) is not None)==(R in res)
            st['demandas puntuales']+=1
        for _ in range(100):
            lo=rng.choice(tuple(res))
            hi=tuple(x+rng.randint(0,2) for x in lo)
            test=greedy(C,hi,k)
            ok=test is not None and all(sum(f(v,k) for v in test[j+1])<=lo[j] for j in range(p-1))
            assert ok==all(R in res for R in product(*(range(a,b+1) for a,b in zip(lo,hi))))
            st['cajas de demandas']+=1
    print(dict(st))


if __name__=='__main__':main()
