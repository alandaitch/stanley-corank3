"""Compone las dos paredes, reconstruye el ideal y contrasta los grados por incidencias."""
from collections import Counter
from itertools import accumulate, combinations
from math import comb
from random import Random


def decompose(vertices, edges, weights):
    neighbor = {v: [None, None] for v in vertices}
    for anchor, x, y in edges:
        assert neighbor[x][anchor] is None and neighbor[y][anchor] is None
        neighbor[x][anchor], neighbor[y][anchor] = y, x
    cycles = []
    unseen = set(vertices)
    while unseen:
        root = next(iter(unseen))
        todo = [root]
        part = {root}
        while todo:
            x = todo.pop()
            for y in neighbor[x]:
                if y is not None and y not in part:
                    todo.append(y)
                    part.add(y)
        unseen -= part
        missing = [(x, c) for x in part for c in (0, 1) if neighbor[x][c] is None]
        if missing:
            (u, a), (v, b) = missing
            if a == b:
                neighbor[u][a], neighbor[v][a] = v, u
            else:
                dummy = -len(cycles)-1
                weights[dummy] = 0
                part.add(dummy)
                neighbor[dummy] = [None, None]
                neighbor[u][a] = neighbor[v][b] = dummy
                neighbor[dummy][a], neighbor[dummy][b] = u, v
        last = max(part, key=lambda x: (weights[x], x))
        sequence = []
        x = last
        color = 0
        while True:
            x = neighbor[x][color]
            sequence.append(x)
            color ^= 1
            if x == last:
                break
        assert len(sequence) == len(part) and len(sequence)%2 == 0
        cycles.append(sequence)
    return sorted(cycles, key=lambda cycle: weights[cycle[-1]])


def wall(cycles, matching, color):
    real = {frozenset((a,b)) for c,a,b in matching if c==color}
    groups = []
    for block in cycles:
        pairs = list(zip(block[::2],block[1::2]))
        if color == 0:
            pairs = [(block[-1],block[0]),*zip(block[1:-1:2],block[2:-1:2])]
        for pair in pairs:
            if frozenset(pair) in real:
                groups.append(pair)
            else:
                groups.extend((v,) for v in pair if v>=0)
    return groups


def test(weights, anchors, matching, stats, nuevos=()):
    n = len(weights)
    vertices = range(n)
    w = dict(enumerate(weights))
    W = sum(weights)
    cycles = decompose(vertices,matching,w)
    seq = [v for block in cycles for v in block if v>=0]
    assert sorted(seq)==list(vertices)
    p, q = n, n+1
    walls=[]
    for color in (0,1):
        groups=wall(cycles,matching,color)
        assert sorted(v for f in groups for v in f)==list(vertices)
        cuts=list(accumulate(sum(w[v] for v in g) for g in groups))[:-1]
        assert all(0<c<W for c in cuts)
        walls.append(cuts)
    P=list(accumulate(w[v] for v in seq))[:-1]
    for a,b in combinations(P,2):
        assert any(a<=c<=W-b+a for c in walls[0])
        assert any(a<=c<=b for c in walls[1])
    # Las dos clases especiales corresponden a Z (p) e Y (q).
    a_p,a_q=anchors
    boxes=[(a,a_q+b-a,a_p+W-b) for a,b in combinations(P,2)]
    boxes += [(c,a_q+W-c,a_p) for c in walls[0]]
    boxes += [(c,a_q,a_p+W-c) for c in walls[1]]
    boxes += [(W,a_q,a_p)]
    anteriores = sum(anchors)+sum(weights)
    for z in nuevos:
        ordered = [v for g in wall(cycles,matching,0) for v in g]
        cs = list(accumulate(w[j] for j in ordered))
        assert all(any(x<=c and y<=anteriores-c for c in cs) for x,y,h in boxes)
        boxes = [(x,y,h+z) for x,y,h in boxes] + [(c,anteriores-c,z) for c in cs]
        anteriores += z
    total=W+a_p+a_q+sum(nuevos)
    assert all(x+y+z==total for x,y,z in boxes)
    # Altura real máxima de cada columna del ideal generado por esas cajas.
    height = {}
    for x,y,z in boxes:
        for i in range(x):
            for j in range(y):
                height[i,j]=max(z,height.get((i,j),0))
    diff=Counter()
    for (i,j),h in height.items():
        diff[i+j]+=1
        diff[i+j+h]-=1
    actual=list(accumulate(diff[i] for i in range(total-2)))
    pts=list(range(n+2+len(nuevos)));unused=set(combinations(pts,2));lines=[]
    if nuevos:
        recta=list(range(p,len(pts)))
        lines.append(recta);unused-=set(combinations(recta,2))
    for color,x,y in matching:
        triple=tuple(sorted((p+color,x,y)))
        pairs=set(combinations(triple,2))
        assert pairs<=unused
        unused-=pairs
        lines.append(triple)
    lines.extend(unused)
    allw=[*weights,a_p,a_q,*nuevos]
    # Numerador de los estratos de rango 0, 1 y 2.
    numer=Counter({0:1})
    for l in lines:numer[total-sum(allw[v] for v in l)]-=1
    for v in pts:numer[total-allw[v]]+=sum(v in l for l in lines)-1
    for d,h in enumerate(actual):
        assert h==sum(v*comb(d-i+2,2) for i,v in numer.items() if i<=d)
    stats['espacios']+=1;stats['componentes']+=len(cycles);stats['monomios']+=sum(actual)
    stats['paredes']+=sum(map(len,walls));stats['grados']+=len(actual)
    if nuevos:stats['en_la_recta']+=1;stats['puntos_agregados']+=len(nuevos)


def main():
    rng=Random(96214)
    s=Counter()
    for n in range(2,23):
        for r in range(7):
            w=[rng.randint(1,6) for _ in range(n)]
            E=[];used=set()
            for c in (0,1):
                order=list(range(n));rng.shuffle(order)
                for a,b in zip(order[::2],order[1::2]):
                    pair=frozenset((a,b))
                    if pair not in used and rng.randrange(9)!=1:
                        used.add(pair);E.append((c,a,b))
            if n==2 and E:continue  # Q rango dos y una contracción concentrada en una parte
            test(w,[rng.randint(1,11),rng.randint(1,11)],E,s)
    for n in (4,6,10,22,30):
        E=[(i%2,i,(i+1)%n) for i in range(n)]
        test([rng.randint(1,9) for _ in range(n)],[3,8],E,s)
    print('Sin otras clases sobre pq',dict(s))
    s=Counter()
    for n in range(3,19):
        for j in range(4):
            perm=list(range(n));rng.shuffle(perm)
            Es=[(i%2,x,y) for i,(x,y) in enumerate(zip(perm,perm[1:]))]
            if n%2==0 and j%2==0:Es.append((1,perm[-1],perm[0]))
            otros=[rng.randint(1,9) for _ in range(j+1)]+[1]
            test([rng.randint(1,9) for _ in range(n)],[rng.randint(1,9),rng.randint(1,9)],Es,s,otros)
    print('Recta pq de cualquier longitud',dict(s))

if __name__=='__main__':
    main()
