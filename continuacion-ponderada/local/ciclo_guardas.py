"""Barrido de un ciclo par, con las dos guardas en la misma clase bipartita."""
from itertools import combinations
from random import Random


def arc_seed(path, start):
    """Arcos impares anidados. Al tocar un extremo crecen por el lado libre."""
    l = r = path.index(start)
    while True:
        yield tuple(path[l:r+1])
        if l == 0 and r == len(path)-1:
            return
        if l == 0:
            r += 2
        elif r == len(path)-1:
            l -= 2
        else:
            l -= 1
            r += 1


def witness(weights, guard_m, guard_n, first):
    n = len(weights)
    assert n % 2 == 0 and (guard_n - guard_m) % 2 == 0
    assert guard_n != guard_m and first not in (guard_m, guard_n)
    assert weights[guard_m] >= weights[guard_n] >= max(
        w for i, w in enumerate(weights) if i not in (guard_m, guard_n))
    forward = [(guard_m + j) % n for j in range(1, (guard_n-guard_m)%n)]
    backward = [(guard_n + j) % n for j in range(1, (guard_m-guard_n)%n)]
    primary, secondary = (forward, backward) if first in forward else (backward, forward)
    start, end = (primary[0]-1)%n, (primary[-1]+1)%n
    # El color de la arista (i,i+1) es i módulo dos.
    margin = {start%2:start, primary[-1]%2:end}
    order = [first]
    cuts = {color:[] for color in (0, 1)}
    for arc in arc_seed(primary, first):
        since, until = arc[0], arc[-1]
        neighbours = ((since-1)%n, (until+1)%n)
        color = (since-1)%2
        for side,g in enumerate(neighbours):
            cuts[color^side].append(frozenset((*arc, g)))
        if len(arc) == len(primary):
            break
        left,right = neighbours
        if left in (guard_m,guard_n):
            order += [right,(right+1)%n]
        elif right in (guard_m,guard_n):
            order += [left,(left-1)%n]
        else:
            order += sorted(neighbours,key=lambda x:weights[x])
    # El corte de la frontera sirve también para el primer sitio del segundo arco.
    centre = secondary[len(secondary)//2]
    order.append(centre)
    for half in range(1,len(secondary)//2+1):
        r=len(secondary)//2
        v=secondary[r-half:r+half+1];left,right=v[0],v[-1]
        order += sorted((left,right),key=lambda x:weights[x],reverse=True)
        # Sin extremo izquierdo, la primera arista de v[1:] tiene color (left+1) mod 2.
        color=(left+1)%2
        for c,sub in ((color,v[1:]),(color^1,v[:-1])):
            cuts[c].append(frozenset((*primary,margin[c],*sub)))
    return order, cuts, margin


def audit(w,m,n,f):
    order,cuts,margin=witness(w,m,n,f)
    size=len(w)
    assert len(set(order))==len(order)==size-2 and {m,n}.isdisjoint(order)
    checks=0
    for color,levels in cuts.items():
        old=frozenset()
        for j,cut in enumerate(levels):
            delta=cut-old
            assert len(cut)==len(old)+2 and len(delta)==2
            assert any({a,(a+1)%size}==delta and a%2==color for a in delta)
            low=order[:2*j+2];high=order[:2*j+1]+[margin[color]]
            # Comprobamos todos los umbrales del cono de pesos creciente.
            for a in w:
                count=lambda seq: sum(w[x]>=a for x in seq)
                assert count(low)<=count(cut)<=count(high),(w,m,n,f,color,j)
            old=cut;checks+=2
    return checks

if __name__=='__main__':
    rng=Random(50519); cases=checks=0
    for size in range(4,38,2):
        for _ in range(48):
            m,n=rng.sample(range(0,size,2),2)
            w=list(range(1,size-1));rng.shuffle(w)
            w=[size if i==m else size-1 if i==n else w.pop() for i in range(size)]
            for f in range(size):
                if f not in (m,n):
                    checks+=audit(w,m,n,f);cases+=1
    print('Sistemas con inicio fijado',cases,'desigualdades simbólicas',checks)
