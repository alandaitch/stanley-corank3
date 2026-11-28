"""Busca fallos al encajar los dos grupos más pesados de cada contracción."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random

from recta_con_secante import core_boxes
from tres_rectas_libres import verifica_vector


def complete(n, blocks):
    pairs = set()
    for L in blocks:
        seen = set(combinations(sorted(L), 2))
        assert pairs.isdisjoint(seen)
        pairs |= seen
    return [*blocks, *(ij for ij in combinations(range(n),2) if ij not in pairs)]


def rank_three(labels, lines):
    return len(labels) >= 3 and all(not labels.issubset(L) for L in lines)


def assemble(ws, lines, stats):
    # Los puntos de peso uno pueden formar un núcleo simple arbitrario.
    alive = {j for j,w in enumerate(ws) if w == 1}
    n = len(ws)
    order = sorted(set(range(n))-alive, key=lambda j:ws[j])
    if rank_three(alive, lines):
        base = [set(L).intersection(alive) for L in lines]
        boxes = core_boxes(len(alive), [L for L in base if len(L)>=2])
    else:
        boxes = []
    previous = None
    weights = [w if j in alive else 0 for j,w in enumerate(ws)]
    for j in order:
        w = ws[j]
        groups = [set(L).intersection(alive) for L in lines if j in L]
        groups = [g for g in groups if g]
        assert all(len(g)<=2 for g in groups)
        masses = sorted((sum(ws[i] for i in g) for g in groups), reverse=True)
        if rank_three(alive|{j}, lines):
            assert len(masses)>=2
            u = 1 if previous is None else ws[previous]
            excess = sum(z>u+1 for z in masses)
            assert excess<=2
            stats['dos_excesivos'] += excess==2
            if previous is not None and prev_cuts:
                assert masses[0] <= old_first+u and masses[1] <= old_last+u
            parts = [masses[0], *masses[2:], masses[1]]
            cuts = list(accumulate(parts))[:-1]
            N = sum(weights)
            assert all(any(X<=c<=N-Z for c in cuts) for X,_,Z in boxes)
            boxes = [(X,Y+w,Z) for X,Y,Z in boxes]+[(c,w,N-c) for c in cuts]
            old_first,old_last = parts[0],parts[-1]
            prev_cuts = cuts
        else:
            assert not boxes
            prev_cuts = []
        weights[j] = w
        alive.add(j)
        previous = j
        amount = verifica_vector(boxes, weights, lines)
        stats['monomios'] += amount
        stats['inserciones'] += 1
    stats['espacios'] += 1


def cubic(rng, size):
    # Dos ciclos con un emparejamiento transversal forman un grafo cúbico simple.
    idx = list(range(size))
    rng.shuffle(idx)
    edges = [(i, (i+1)%size) for i in range(size)]
    edges += [(i+size, (i+1)%size+size) for i in range(size)]
    edges += list(zip(range(size), (i+size for i in idx)))
    stars = [tuple(j for j,e in enumerate(edges) if i in e) for i in range(2*size)]
    n = len(edges)
    return [rng.randint(2,12) for _ in edges], complete(n, stars)


def mixed(rng):
    units = rng.randint(4,11)
    n = units+rng.randint(5,12)
    weights = [1]*units+[rng.randint(2,16) for _ in range(n-units)]
    order = sorted(range(units,n), key=lambda i:(weights[i],i))
    rank = {v:i for i,v in enumerate(order)}
    closed = Counter()
    blocks = []
    free = set(combinations(range(n),2))
    for _ in range(12):
        core = tuple(sorted(rng.sample(range(units), rng.randint(3,min(units,7)))))
        pairs = set(combinations(core,2))
        if pairs<=free:
            blocks.append(core)
            free-=pairs
    choices = list(combinations(range(n),3))
    rng.shuffle(choices)
    for T in choices:
        heavy = [x for x in T if x>=units]
        if not heavy:continue
        p = max(heavy,key=rank.get)
        es = set(combinations(T,2))
        if es<=free and (len(heavy)<3 or closed[p]<2) and rng.randrange(3)==0:
            free-=es
            blocks.append(T)
            if len(heavy)==3:closed[p]+=1
    return weights, complete(n, blocks)


if __name__ == '__main__':
    rng=Random(774301)
    stats=Counter()
    for _ in range(120):
        ws,ls=cubic(rng,rng.randint(3,6))
        assemble(ws,ls,stats)
    for _ in range(160):
        ws,ls=mixed(rng)
        assemble(ws,ls,stats)
    print(dict(stats))
