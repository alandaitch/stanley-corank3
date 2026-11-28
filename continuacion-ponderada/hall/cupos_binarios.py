"""Capacidades simultáneas de las dos paridades de ápices uniformes."""
from collections import Counter
from itertools import combinations,product
from math import comb


def capacidades(palabra):
    n=len(palabra)
    cap=[[0]*4 for i in range(2)]
    for i,j in combinations(range(n-1),2):
        k=palabra[i]+palabra[j+1]+palabra[i+1]*palabra[j]
        cap[(i+j)%2][k]+=1
    return cap


def palabras(n,h):
    for hi in combinations(range(n),h):
        s=set(hi)
        yield tuple(int(i in s) for i in range(n))


def frontera(caps):
    F=[]
    for v in sorted(set(map(tuple,caps)),reverse=True):
        if not any(all(b>=a for a,b in zip(v,z)) for z in F):
            F.append(v)
    return F


def demandas(n,h):
    l=n-h;c0=comb(l,2);c1=comb(h,2);mix=l*h//2
    for t0 in range(c0//3+1):
        for t3 in range(c1//3+1):
            b0=c0-3*t0;b1=c1-3*t3
            for t1 in range(min(b0,mix)+1):
                t2=min(b1,mix-t1)
                yield t0,t1,t2,t3


def cub(f,d):
    return any(all(a<=b for a,b in zip(d,v)) for v in f)


def main():
    for n in range(3,14):
        for h in range(n+1):
            F=frontera(c for w in palabras(n,h) for c in capacidades(w))
            bad=[d for d in frontera(demandas(n,h)) if not cub(F,d)]
            if bad:
                print(n,h,'pendientes',len(bad),bad[:8],flush=True)


if __name__=='__main__':main()
