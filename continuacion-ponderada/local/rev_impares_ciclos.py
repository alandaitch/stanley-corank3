"""Construye ejemplos cíclicos por cubrimiento de diferencias, sin usar un diseño prefijado."""
from rev_impares_quad import check, lines, Counter, combinations,rng

def build(n):
    opt={i:[] for i in range(1,n)}
    def cl(x):return min(x%n,-x%n)
    for a in range(1,(n+1)//2):
        for b,c in combinations([x for x in range(1,n) if x!=a],2):
            d=frozenset((b,c,(b-a)%n,(c-a)%n))
            if len(d)<4 or 0 in d:continue
            v=(a,cl(c-b),b,c,d)
            for j in d:opt[j].append(v)
    def search(todo,h,l):
        if not todo:return []
        pool=min(([v for v in opt[j] if v[0] not in h and v[1] not in l and v[-1]<=todo] for j in todo),key=len)
        for a,e,b,c,d in pool:
            other=search(todo-d,h|{a},l|{e})
            if other is not None:return [(a,b,c)]+other
    seeds=search(set(range(1,n)),set(),set())
    if seeds is None:return None
    return [{i,(i+a)%n,n+(i+b)%n,n+(i+c)%n} for i in range(n) for a,b,c in seeds]

def main():
    stats=Counter()
    for n in [5,9,13,17,21]:
        blocks=build(n)
        if blocks is None:continue
        for remove in range(min(3,(n-1)//4)):
            core=blocks[:];rng.shuffle(core);core=core[remove:]
            used=set(v for B in core for v in combinations(sorted(B),2))
            assert len(used)==6*len(core)
            H=set(range(n))
            for h,s in [(4,4),(0,3),(3,3),(1,3),(2,3)]:
                candidates=[set(x) for x in combinations(range(2*n),s) if len(set(x)&H)==h]
                rng.shuffle(candidates)
                for F in candidates:
                    ps=set(combinations(sorted(F),2))
                    if not used&ps:core.append(F);used|=ps
            L=lines(2*n,core)
            for A,b in [(2,1),(4,3)]:check(n,n,L,A,b,stats)
        print(n,'verificado',flush=True)
    print(dict(stats))
if __name__=='__main__':main()
