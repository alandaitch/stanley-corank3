import itertools
P=range(8)
pairs=[frozenset(p) for p in itertools.combinations(P,2)]
fus=[frozenset({e,f}) for e,f in itertools.combinations(pairs,2) if not e&f]
def canon(F):
    pts=sorted(set().union(*[x for g in F for x in g]))
    best=None
    for perm in itertools.permutations(range(len(pts))):
        m=dict(zip(pts,perm))
        G=tuple(sorted(tuple(sorted(tuple(sorted(m[x] for x in e)) for e in g)) for g in F))
        if best is None or G<best: best=G
    return len(pts),best
seen={}
for F1,F2 in itertools.combinations(fus,2):
    if F1&F2: continue  # comparten una recta
    pts=set().union(*F1,*F2)
    if len(pts)<8 and max(pts)!=len(pts)-1: continue
    c=canon([F1,F2]); seen.setdefault(c,0); seen[c]+=1
for c in sorted(seen): print(c)
print(len(seen))
