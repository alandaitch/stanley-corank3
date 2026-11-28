"""Clasificación reproducible por cubrimiento de K9 menos seis parejas."""
from itertools import combinations,permutations
from collections import Counter

def canon(mask):
    return tuple(i for i in range(9) if mask>>i&1)

def resolver(base):
    al=tuple(combinations(range(9),2))
    ls=[set(canon(x)) for x in base]
    miss=[p for p in al if not any(set(p)<=L for L in ls)]
    available={p:i for i,p in enumerate(al) if p not in miss}
    alles=sum(1<<v for v in available.values())
    tr={}
    for t in combinations(range(9),3):
        pairs=list(combinations(t,2))
        if all(v in available for v in pairs):tr[sum(1<<available[p] for p in pairs)]=sum(1<<v for v in t)
    by={v:[b for b in tr if b>>v&1] for v in available.values()}
    solutions=set()
    def cover(mask,ls):
        if not mask:solutions.add(tuple(sorted(ls)));return
        v=(mask&-mask).bit_length()-1
        for b in by[v]:
            if b&mask==b:cover(mask^b,ls+[tr[b]])
    cover(alles,[])
    deg=Counter(x for p in miss for x in p)
    def isauto(g):
        if any(deg[i]!=deg[g[i]] for i in range(9)):return False
        return set(tuple(sorted((g[x],g[y]))) for x,y in miss)==set(miss)
    auto=[g for g in permutations(range(9)) if isauto(g)]
    reps=[];unseen=solutions.copy()
    while unseen:
        sig=min(unseen);r={tuple(sorted(sum(1<<g[i] for i in canon(l)) for l in sig)) for g in auto}
        assert solutions>=r;unseen-=r;reps.append((len(r),sig))
    print('Ausentes',miss,'soluciones para esas parejas',len(solutions),'grupos de órbitas',[(s,z) for s,z in reps],flush=True)
    return reps

def main():
    for b in [[265,145,97,138,82,290,76,276,164,448],[265,145,97,262,138,82,76,164,304,448],
              [273,193,262,146,98,140,84,56,328,416]]:resolver(b)

if __name__=='__main__':main()
