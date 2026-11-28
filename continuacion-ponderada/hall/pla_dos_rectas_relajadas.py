"""Ensaya el corolario crítico en planos afines de orden primo con dos horizontales relajadas."""
from random import Random
from collections import Counter
from math import comb
from franjas_con_ordinarias import probar, S


def main():
    rng=Random(191239);stats=Counter()
    for q in (5,7,11,13,17,19,23,29):
        for _ in range(2):
            removed={x:rng.randrange(2,q) for x in range(q) if rng.random()<.65}
            removed.pop(0,None);removed[1]=q-1
            sizes=[q-(x in removed) for x in range(q)]
            ext=Counter()
            for slope in range(q):
                for y0 in range(q):
                    n=sum(removed.get(x)!= (slope*x+y0)%q for x in range(q))
                    if slope==0 and y0 in (0,1):
                        assert n==q;ext[2]+=comb(q,2)
                    elif n>=2:ext[n]+=1
            assert ext[2]>=S(q-1)+S(q)+comb(q,2)
            probar(sizes,ext,stats)
    print(dict(stats))
if __name__=='__main__':main()
