"""Busca los tres cubos simultáneamente mediante recorridos por subconjuntos."""
from itertools import permutations,accumulate,combinations
from functools import cache
def covers(windows,parts):
    opts={0}
    for size in range(len(parts)-1):
        nxt=set()
        for mask in opts:
            old=sum(u for j,u in enumerate(parts) if mask>>j&1)
            for j,v in enumerate(parts):
                if mask>>j&1:continue
                total=old+v
                if any(old<l and h<total for l,h in windows):continue
                nxt.add(mask|1<<j)
        opts=nxt
    return any(all(lo<=sum(v for j,v in enumerate(parts) if mask>>j&1) for lo,hi in windows) for mask in opts)
def check(w):
    edges=[[(0,1),(2,4),(3,5)],[(0,2),(1,3),(4,5)],[(0,4),(1,5),(2,3)]]
    groups=[tuple(w[i]+w[j] for i,j in pairs) for pairs in edges];sol=n=0
    for seq in set(permutations(w)):
        P=list(accumulate(seq));W=P[-1];m=len(seq)
        sets=[list(zip(P[:-2],P[1:-1])),[(a,a+seq[-1]) for a in P[:-2]],[(W-u,W-u+seq[0]) for u in P[1:-1]]]
        ans=[[covers(ws,p) for p in groups] for ws in sets];n+=1
        sol+=sum(all(ans[k][j] for k,j in enumerate(pm)) for pm in permutations(range(3)))
    assert not sol;return n
if __name__=='__main__':
    print('órdenes por testigo y ninguna permutación de paredes exitosa',check((17,25,29,31,32,32)),check((2,2,3,3,4,4)))
