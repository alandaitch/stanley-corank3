"""Ensayo para dos anclas dobles. Recortes de los huecos de pesos por el lema de inserción."""
from itertools import combinations,chain,permutations
from functools import lru_cache
from matching_intervalos import consecutive
from collections import Counter
import sys
def blocks(n):
    return list((tuple((z for z in B))) for B in combinations(combinations(range(n),2),2) if not set(B[0])&set(B[1]))
def core_case(h,b,occupied,first):
    # Doblar los índices permite una clase ordinaria entre índices sucesivos.
    nominal=[2*i for i in range(h)]
    uses=[sorted(tuple(sorted((2*i,2*j))) for i,j in C) for C in b]
    reg=[2*i-1 for i in range(h) if occupied>>i&1]
    full=[2*first]+[x for x in sorted(nominal+reg) if x!=2*first]
    order=[i for i in full if i%2==0];look={v:i for i,v in enumerate(full)}
    keep=set(nominal)
    for C in uses:
        l=[]
        for edge in C:l.append(min(edge,key=lambda v:look[v]))
        a,d=sorted(l,key=lambda v:look[v]);j=order.index(a)
        if j+1<len(order) and order[j+1]==d:
            r=[v for v in full[look[a]+1:look[d]] if v%2]
            if r:keep.add(r[0])
    core=[v for v in full if v in keep];loc={v:i for i,v in enumerate(core)}
    trans=tuple(sorted(tuple(sorted(tuple(sorted((loc[a],loc[d]))) for a,d in C)) for C in uses))
    return len(core),trans
@lru_cache(None)
def fast(n,b):
    return consecutive(n,b) is not None or consecutive(n,b[::-1]) is not None
def run(h,cap):
    stat=Counter();failure=None
    for a,b in combinations(blocks(h),2):
        if set(a)&set(b) or set(range(h))!={v for e in a+b for v in e}:continue
        for occupied in range(1<<h):
            ok=any(fast(*core_case(h,(a,b),occupied,f)) for f in range(h))
            stat[ok]+=1
            if not ok and failure is None:failure=(a,b,occupied)
            if sum(stat.values())>=cap:break
        if sum(stat.values())>=cap:break
    print(h,dict(stat),'primer sin prueba consecutiva',failure, 'pruebas no repetidas',fast.cache_info().currsize,flush=True)
if __name__=='__main__':
    cap=int(sys.argv[1]) if len(sys.argv)>1 else 100000
    for h in range(4,8):run(h,cap)
