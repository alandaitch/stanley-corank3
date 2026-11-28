"""Las cajas de una base cubren exactamente los soportes generadores que la tocan."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,test_ideal

def run(n,L,w,spans,rng):
    B=[0,1,2]
    frame=set()
    for i in B:
        j,k=[a for a in B if a!=i]
        g=[set(F)-{i} for F in L if i in F]
        fst=next(F for F in g if j in F);last=next(F for F in g if k in F)
        assert fst!=last
        other=[F for F in g if F!=fst and F!=last];rng.shuffle(other)
        raw=[sum(w[p] for p in F) for F in [fst,*other,last]];W=sum(raw)
        for c in list(accumulate(raw))[:-1]:
            # La primera parte ocupa el eje j; en el eje restante k impone el máximo W−g_1.
            side=[0,0,0];side[i]=w[i];side[j]=c;side[k]=W-c
            frame.update(product(*(range(s) for s in side)))
    total=sum(w); cf=Counter({0:1})
    for F in L:cf[total-sum(w[i] for i in F)]-=1
    for i,a in enumerate(w):cf[total-a]+=sum(i in F for F in L)-1
    if spans:
        U=set(range(3,n));Q={frozenset(F&U) for F in L if len(F&U)>=2}
        # Restamos el numerador de Q, desplazado.
        cf[sum(w[:3])]-=1
        for F in Q: cf[total-sum(w[i] for i in F)]+=1
        for i in U:cf[total-w[i]]-=sum(i in F for F in Q)-1
    h=tuple(sum(d*comb(j-i+2,2) for i,d in cf.items() if i<=j) for j in range(total-2))
    test_ideal(frame,h)
    return len(frame)

def main():
    rng=Random(730462);count=Counter()
    for n in range(4,14):
        for rep in range(8):
            collinear=rep%2==0
            S=set(range(3,n))
            cores=[S] if collinear and len(S)>=2 else []
            large=cores[:]
            for _ in range(3*n):
                T=set(rng.sample(range(n),rng.randrange(3,min(n+1,7))))
                if not set((0,1,2))<=T and all(len(T&G)<=1 for G in large) and len(T)<n:
                    large.append(T)
            flats=lines(n,large)
            spans=not any(S<=G for G in flats)
            w=[rng.randrange(1,5) for _ in range(n)]
            v=run(n,flats,w,spans,rng)
            count['sistemas']+=1;count['residuo_no_generador']+=not spans;count['monomios']+=v
    print(dict(count))
if __name__=='__main__':main()
