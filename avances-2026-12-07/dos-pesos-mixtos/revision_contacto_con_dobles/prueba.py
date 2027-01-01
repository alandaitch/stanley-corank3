"""Controles independientes de Contacto con dobles."""
from random import Random
from itertools import combinations, product
from collections import Counter


def order(g):
    even = [i for i,x in enumerate(g) if x%2==0]
    odd = sorted([i for i,x in enumerate(g) if x%2], key=g.__getitem__)
    if len(odd)%2==0:
        return even+odd if 0 in even else [0]+[i for i in odd if i]+even
    first = 0 if 0 in odd else odd[-1]
    odd.remove(first)
    alt = [first]
    while odd:
        alt.extend([odd.pop(0),odd.pop()])
    return alt+even if first==0 else even+alt


def units(g,q=0,t=0):
    """Agrupar celdas por paridad tras prescribir el primer rayo."""
    h = sum(g)
    x = 0
    buckets = {}
    for k in order(g):
        h -= g[k]
        for i in range(x,x+g[k]):
            for j in range(h):
                buckets.setdefault((i//2,j//2),set()).add((i,j))
        x += g[k]
    squares,doms = [],[]
    for cells in buckets.values():
        if len(cells)==4:
            squares.append(cells)
        elif len(cells)>=2:
            doms.append(set(sorted(cells)[:2]))
    board = set().union(*buckets.values())
    assert len(board)==sum(a*b for a,b in combinations(g,2))
    odd = sum(x%2 for x in g)
    lost = len(board)-4*len(squares)
    assert lost<=sum(g)+odd//2-1
    assert lost-2*len(doms)==odd//2
    assert len(squares)>=len(board)//6 or len(g)<4
    for i,square in enumerate(squares):
        if i<q:
            board -= square
            board.add(max(square))
        else:
            doms.extend(map(set,(sorted(square)[:2],sorted(square)[2:])))
    assert len(squares)>=q and len(doms)>=t
    for edge in doms[:t]:
        board.remove(min(edge))
    return board


def pairs(v):
    return set(combinations(sorted(v),2))


def generate(mode,seed):
    rng = Random(seed)
    a = rng.randint(1,3)
    w = {-1:rng.randint(1,6)}
    r = []
    for i in range(2+seed%5):
        group = []
        for _ in range(rng.randint(1,3)):
            x = len(w)-1
            group.append(x)
            if not i:
                w[x] = rng.randint(1,7) if mode==3 else rng.randint(a,3*a)
            else:
                w[x] = a+(rng.choice([0,0,0,1,3]) if mode==3 else 0)
        r.append(group)
    free = pairs(set(w)-{-1})
    for v in r:
        free -= pairs(v)
    ls = []
    candidates = []
    for k in [3,4]:
        for line in combinations(sorted(set(w)-{-1}),k):
            if not pairs(line)<=free:
                continue
            if mode==3:
                if k==3 and line[0] in r[0] and w[line[1]]==w[line[2]]==a:
                    candidates.append(line)
            elif sum(w[x] for x in line)<=4*a:
                candidates.append(line)
    rng.shuffle(candidates)
    for line in candidates:
        if pairs(line)<=free and rng.random()<0.55:
            ls.append(line)
            free -= pairs(line)
    ls.extend(sorted(free))
    return w,r,ls,a


def tops(x,width,parts):
    y = 0
    for d in parts:
        y += d
        yield x+width-1,y-1


def fusion(w,r,ls,a):
    stars = set()
    x = 0
    if len(r)>2:
        i = max(range(1,len(r)),key=lambda i:max(w[z] for z in r[i]))
        r[2],r[i] = r[i],r[2]
        r[2].sort(key=w.__getitem__,reverse=True)
    f = {z:sum(z in l and len(l)==3 for l in ls) for z in r[0]}
    pr = [w[z] for group in r[2:] for z in group if w[z]!=a]
    sf = [w[z] for z in r[1] if w[z]!=a]
    c = sum(w[z]==a for group in r[1:] for z in group)
    for i,group in enumerate(r):
        if not i:
            group.sort(key=f.__getitem__)
        for z in group:
            if not i:
                parts = pr+[2*a]*f[z]+[a]*(c-2*f[z])+sf
            elif i==1:
                parts = pr+[a]*(c-sum(w[y]==a for y in r[1]))
            else:
                parts = [w[y] for later in reversed(r[i+1:]) for y in later]
            stars.update(tops(x,w[z],parts))
            x += w[z]
    return stars


def dilate(w,r,ls,b):
    removed = {z for z in r[0] if w[z]>b}
    ns = [len(g) for g in r]
    ns[0] -= len(removed)
    if not ns[0]:
        ns = ns[1:]
    sizes = Counter(len(set(l)-removed) for l in ls)
    base = units(ns,sizes[4],sizes[3])
    stars = set()
    x = 0
    for z in sorted(removed,reverse=True):
        parts = [sum(w[y] for y in l if y!=z) for l in ls if z in l]
        stars.update(tops(x,w[z],parts))
        x += w[z]
    stars.update((x+b*i+b-1,b*j+b-1) for i,j in base)
    return stars


def verify(w,r,ls,stars):
    """Generar directamente el ideal desde sus maximales."""
    lines = [(-1,*g) for g in r]+ls
    assert sum(len(pairs(l)) for l in lines)==len(pairs(w))
    assert set().union(*(pairs(l) for l in lines))==pairs(w)
    n = sum(w.values())
    target = Counter({0:1})
    for line in lines:
        target[n-sum(w[z] for z in line)] -= 1
    for z in w:
        target[n-w[z]] += sum(z in l for l in lines)-1
    target[n] -= 1-len(w)+sum(len(l)-1 for l in lines)
    assert len(stars)==-target[n]
    layer = {(x,y,n-3-x-y) for x,y in stars}
    assert all(min(v)>=0 for v in layer)
    result = Counter()
    count = 0
    for d in range(n-3,-1,-1):
        count += len(layer)
        for j,k in enumerate((1,-3,3,-1)):
            result[d+j] += k*len(layer)
        layer = ({(x-1,y,z) for x,y,z in layer if x} |
                 {(x,y-1,z) for x,y,z in layer if y} |
                 {(x,y,z-1) for x,y,z in layer if z})
    assert result == target
    return count


def main():
    assert __debug__
    count = 0
    for l in range(1,7):
        for g in product(range(1,5),repeat=l):
            units(g)
            count += 1
    print("Órdenes con primer rayo prescrito",count)
    for mode,method in ((3,fusion),(4,dilate)):
        checked = Counter()
        for seed in range(300):
            w,r,ls,a = generate(mode,seed)
            stars = method(w,r,ls,a)
            checked['monomios'] += verify(w,r,ls,stars)
            checked['geometrías'] += 1
            checked['maximales'] += len(stars)
            checked['ternas'] += sum(len(l)==3 for l in ls)
            checked['cuaternas'] += sum(len(l)==4 for l in ls)
            if mode==4:
                kept = sum(w[z]==a for z in r[0])
                checked['retiro total del primer rayo'] += int(not kept)
                checked['retiro parcial'] += int(0<kept<len(r[0]))
        print("Apartado",mode,dict(checked))


if __name__=='__main__':
    main()
