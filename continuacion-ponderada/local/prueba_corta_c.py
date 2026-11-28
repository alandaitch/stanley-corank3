"""Refuta una pila por borrado prescrito usando sólo filtros necesarios entre dos filas."""
from itertools import permutations,accumulate,product
from collections import Counter
sizes=[(10,4,6,1),(9,3,5,3),(7,3,7,2),(7,5,5,1),(7,3,5,1)]
weights=(1,1,1,1,2)
cuts=[list({tuple(accumulate(p))[:-1] for p in permutations(b)}) for b in sizes]
volume=[sum(b) for b in sizes]
side=[tuple(i for i in range(3) if i!=d) for d in range(3)]

def matches(s,t,g,h,axes):
    a,b=axes[s],axes[t];V,W=volume[s],volume[t]
    shift=[sum(weights[j] for j in range(s+1,t) if axes[j]==c) for c in range(3)]
    if a==b:
        x,y=side[a]
        return all(any(d+shift[y]<=c and W-d+shift[x]<=V-c for c in g) for d in h)
    k=3-a-b
    cap=lambda p,q,v: v-p[0] if side[q][0]==k else p[-1]
    return cap(g,a,V)>=cap(h,b,W)+shift[k]

def audit(patterns):
    rejected=Counter();rest={}
    for axes in patterns:
        domains=[set(row) for row in cuts]
        pairs={(s,t):{(g,h) for g in cuts[s] for h in cuts[t] if matches(s,t,g,h,axes)}
            for s in range(4) for t in range(s+1,5)}
        empty=[p for p,r in pairs.items() if not r]
        if empty:rejected['par sin testigo']+=1;continue
        initial=[len(d) for d in domains];sizes_by_round=[initial]
        while min(map(len,domains))>0:
            before=[domain.copy() for domain in domains]
            for (s,t),r in pairs.items():
                valid={(g,h) for g,h in r if g in before[s] and h in before[t]}
                domains[s]&={g for g,h in valid};domains[t]&={h for g,h in valid}
            assert domains!=before
            sizes_by_round.append(list(map(len,domains)))
        rest[''.join(str(a) for a in axes)]=sizes_by_round
        rejected['eliminación por soporte']+=1
    return rejected,rest
if __name__=='__main__':
    patterns=[a for a in product(range(3),repeat=5)
              if a[0]==0 and all(x<=1+max(a[:i]) for i,x in enumerate(a) if i)]
    counts,last=audit(patterns); assert sum(counts.values())==41
    print('Patrones',len(patterns),dict(counts))
    for a,r in last.items():print(a,r)
