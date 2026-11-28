"""Contrasta el criterio gráfico mediante asignaciones directas de copias por recta."""
from collections import Counter
from itertools import product,combinations
from random import Random

def profiles(vs,pop):
    d={x:max(0,sum(v.count(x) for v in vs)-n) for x,n in pop.items()}
    n=len(vs)
    for mask in range(1<<len(d)):
        colors=[x for i,x in enumerate(d) if mask>>i&1]
        groups=[{i} for i in range(n)]
        for x in colors:
            idx={i for i,v in enumerate(vs) if x in v}
            if not idx:continue
            selected=[g for g in groups if g&idx]
            groups=[g for g in groups if not g&idx]+[set.union(*selected)]
        if sum(d[x] for x in colors)>n-len(groups):return False
    return True

def direct(vs,w):
    # Cada estado conserva los conjuntos de clases conectados por rectas previas.
    colors=sorted(set(w));pool={x:[i for i,y in enumerate(w) if y==x] for x in colors}
    partitions={tuple(1<<i for i in range(len(w)))}
    for v in vs:
        opts=[list(combinations(pool[x],v.count(x))) for x in colors]
        after=set()
        for parts in partitions:
            for seq in product(*opts):
                mask=sum(1<<i for q in seq for i in q)
                overlaps=[g for g in parts if g&mask]
                if len(overlaps)!=len(v):continue
                after.add(tuple(sorted([g for g in parts if not g&mask]+[sum(overlaps)])))
        partitions=after
        if not partitions:return False
    return True

def run():
    r=Random(521);st=Counter()
    for _ in range(300):
        n=r.randint(5,9);w=r.choices([1,2,3,5],k=n);pairs=set();ls=[]
        for a in range(18):
            L=tuple(sorted(r.sample(range(n),r.randint(3,min(4,n-1)))))
            ps=set(combinations(L,2))
            if not ps & pairs:pairs|=ps;ls.append([w[i] for i in L])
        expected=direct(ls,w);assert profiles(ls,Counter(w))==expected
        st['inventarios']+=1;st['bosques']+=expected;st['obstruidos']+=not expected
    print(dict(st))
if __name__=='__main__':run()
