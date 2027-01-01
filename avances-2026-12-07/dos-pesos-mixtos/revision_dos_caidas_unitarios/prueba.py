"""Control independiente con conjuntos de celdas y el numerador completo."""
from itertools import combinations, product
from collections import Counter
from random import Random

rng = Random(20261229)
stats = Counter()


def shadow(C):
    return C | {(x-1,y) for x,y in C if x} | {(x,y-1) for x,y in C if y}


def data(a,lines):
    n = sum(a.values())
    f = Counter(x for L in lines for x in L)
    w = {L:sum(a[i] for i in L) for L in lines}
    u = [0]*(n+1)
    u[0] = 1
    for L,v in w.items():
        u[n-v] -= 1
    for x,v in a.items():
        u[n-v] += f[x]-1
    u[n] -= 1-len(a)+sum(len(L)-1 for L in lines)
    for _ in range(3):
        for i in range(1,n+1):
            u[i] += u[i-1]
    assert u[-3:]==[0]*3
    return w,u[:-3]


def make(a,lines,A):
    n = sum(a.values())
    w,h = data(a,lines)
    assert h[-4]<=h[-3]>=h[-2]>=h[-1]
    d = h[-3]-h[-2]
    F = 3*h[-1]-h[-2]
    W = n-4
    k = n-w[A]
    if F>=2*(min(W,k)+W):
        stats['directos'] += 1
        final = max(0,w[A]-4)
        # Separar los tramos de longitud uno que no son cortes.
        pieces = [(v,True) for L,v in ((L,w[L]-4) for L in lines) if v>0 and L!=A]
        pieces.extend([(1,False)]*(W-sum(v for v,_ in pieces)-final))
        rng.shuffle(pieces)
        heights = []
        for width,hole in pieces:
            t = W-len(heights)
            heights.extend([t-width*hole]*width)
        B = {(x,y) for x,l in enumerate(heights) for y in range(l)}
        Q = sorted((x,y) for x,y in B if x%2==y%2==1)
        assert len(Q)>=d
        S = set(Q[:d])
        rest = B - shadow(shadow(S))
        options = []
        for c in range(3):
            marks = {(x,y) for x,y in rest if (x-y)%3==c}
            options.append(marks | (rest-shadow(marks)))
        S |= min(options,key=len)
        assert len(S)<=h[-1]
        S.update(sorted(rest-S)[:h[-1]-len(S)])
    else:
        stats['retiros'] += 1
        q = next(x for x in sorted(A) if a[x]==2 and
                 all(len(L)==2 for L in lines if x in L and L!=A))
        AA = A-{q}
        ap = dict(a)
        del ap[q]
        R = [L for L in lines if q not in L]+[AA]
        small = make(ap,R,AA)
        S = {(x,y+2) for x,y in small}
        x = 0
        widths = [a[i] for i in sorted(set(a)-A)]
        rng.shuffle(widths)
        for z in widths:
            x += z
            S.add((x-1,1))
        assert x==k
    t = shadow(S)
    assert len(t)==h[-2] and len(S)==h[-1]
    B = shadow(t)
    assert shadow(B)==B
    deg = Counter(x+y for x,y in B)
    assert all(sum(deg[j] for j in range(i+1))==hi for i,hi in enumerate(h[:-2]))
    assert max(deg)<=n-5
    stats['instancias con sombras verificadas'] += 1
    return S


def examples():
    for s,v,b in product((4,6,10),range(4),[3,22,45]):
        a = {x:1 if x<40 or 40+b<=x<40+b+v else 2 for x in range(40+b+s)}
        A = frozenset(range(40+b))
        L = [A]+[frozenset((x,y)) for x,y in combinations(a,2) if x not in A or y not in A]
        yield a,L,A
    for _ in range(45):
        a = {x:1 if x<40 else 2 for x in range(rng.randint(52,65))}
        unused = set(combinations(a,2))
        L = []
        budget = sum(a.values())-4
        for _ in range(30):
            R = sorted(rng.sample(list(a),rng.randint(3,7)))
            cost = max(0,sum(a[x] for x in R)-4)
            if cost<=budget and all(e in unused for e in combinations(R,2)):
                unused.difference_update(combinations(R,2))
                L.append(frozenset(R))
                budget -= cost
        L.extend(frozenset(e) for e in sorted(unused))
        A = max(L,key=lambda R:sum(a[x]==1 for x in R))
        yield a,L,A


if __name__=='__main__':
    assert __debug__
    for a,L,A in examples():
        assert min(len(a)-len(R) for R in L)>=4
        assert Counter(e for R in L for e in combinations(sorted(R),2))==Counter(combinations(a,2))
        w,h = data(a,L)
        if h[-4]<=h[-3]>=h[-2]:
            stats['ejemplos iniciales'] += 1
            make(a,L,A)
    for s,x in sorted(stats.items()):
        print(s,x)
