"""Control de rectas colgantes, independiente del autor del procedimiento."""
from random import Random
from itertools import combinations,accumulate
from collections import Counter
from pesos import independent_h,lines,base_ideal,test_ideal,join

def run():
    rng=Random(532566)
    stats=Counter()
    for _ in range(55):
        n=rng.randrange(4,7)
        blocks=[]
        for t in range(8):
            group=set(rng.sample(range(n),rng.randrange(2,min(n,5))))
            if len(group)>=3 and all(len(group&s)<=1 for s in blocks):
                blocks.append(group)
        weights=[1]*n
        old=base_ideal(independent_h(weights,lines(n,blocks)))
        previous=None
        for _ in range(2):
            start=len(weights)
            count=rng.randrange(1,4)
            anchor=rng.randrange(start)
            weights.extend(rng.choices([1,2,3,5],k=count))
            order=list(range(start))
            if previous is None:
                rng.shuffle(order)
            else:
                y,prev_groups=previous
                perm=[list(v) for v in prev_groups]
                for g in perm:
                    rng.shuffle(g)
                order=[y]+[v for g in perm for v in g]
            added=[]
            for x in range(start,start+count):
                parts=[[v] if v!=anchor else [anchor,*added] for v in order]
                w=[sum(weights[i] for i in part) for part in parts]
                if previous is not None:
                    y,gg=previous
                    prev=[sum(weights[v] for v in group) for group in gg]
                    lc=list(accumulate(w))[:-1]
                    lup=list(accumulate(prev))[:-1]
                    assert all(any(t<=s<=t+weights[y] for s in lc) for t in lup)
                old=join(old,w,weights[x])
                added.append(x)
                if len(added)==1:
                    stats['ramas']+=1
                stats['puntos_adjuntos']+=1
                previous=(x,parts)
            if count>=2:
                blocks.append({anchor,*added})
        full=lines(len(weights),blocks)
        test_ideal(old,independent_h(weights,full))
        stats['bosques']+=1
        stats['monomios']+=len(old)
    print(dict(stats))
if __name__=='__main__':
    run()
