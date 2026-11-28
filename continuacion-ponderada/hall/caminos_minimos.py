"""Control por columnas de los caminos residuales. Ejecutar con Python 3."""
from random import Random
from itertools import pairwise
from collections import Counter
from rev_minimo_triple import audit,mixto

def build(w,H,C,paths,tr):
    H=sorted(H);C=sorted(C);edges={frozenset(set(t)-set(H)) for t in tr};rest={frozenset((a,b)) for path in paths for a,b in pairwise(path)}
    assert rest=={e for e in edges if not set(C)&e}
    if not any(len(p)>2 for p in paths):return mixto(w,set(H),set(C),tr)
    assert len(H)>=len(C)+3
    prefix=[x for ch in zip(C,H) for x in ch];hs=H[len(C):len(C)+3]
    outgoing={a:i%2 for path in paths for i,(a,b) in enumerate(pairwise(path))}
    g=[max((v for v in outgoing if outgoing[v]==c),key=lambda v:w[v]) for c in (0,1)]
    order=prefix+[hs[0],g[0],hs[1],g[1],hs[2]]
    order.extend(v for path in paths for v in path if v not in g)
    order.extend(v for v in range(len(w)) if v not in set(order))
    loc={v:i for i,v in enumerate(order)};cells={}
    for a,b in map(tuple,edges-rest):
        a,b=sorted((a,b),key=loc.get);assert a in C;cells[loc[a],loc[b]-1]=min(w)
    for path in paths:
        for a,b in pairwise(path):
            if a in g or b in g:
                x,y=sorted((a,b),key=loc.get);cells[loc[x],loc[y]-1]=min(w)
            else:cells[loc[hs[outgoing[a]]],loc[b]-1]=w[a]
    return audit(w,tr,order,cells)

def main():
    r=Random(26845);s=Counter()
    for _ in range(160):
        h=r.randrange(3,8);n=r.randrange(5,26);H=set(range(h));C=set(range(h,h+r.randrange(h-2)));O=[i for i in range(h,h+n) if i not in C];r.shuffle(O)
        paths=[];tr=[];seen=set();taken={p:set() for p in H}
        while O:
            k=min(len(O),r.randrange(1,10));p,O=O[:k],O[k:];paths.append(p)
            for i,(a,b) in enumerate(pairwise(p)):
                c=i%2;tr.append((c,a,b));taken[c].update((a,b));seen.add(frozenset((a,b)))
        for c in sorted(H):
            free=list(set(range(h,h+n))-taken[c]);r.shuffle(free)
            for a,b in zip(free[::2],free[1::2]):
                e=frozenset((a,b))
                if e&C and e not in seen:tr.append((c,a,b));seen.add(e)
        b=r.randrange(1,6);w=[b]*h+r.choices(range(b+1,b+13),k=n);v=build(w,H,C,paths,tr);s.update(espacios=1,monomios=v,triples=len(tr),componentes_largas=sum(len(path)>=4 for path in paths))
    print(dict(s))
if __name__=='__main__':main()
