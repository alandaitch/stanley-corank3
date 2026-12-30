"""Control de ODP1 y ODP2 por comparación de numeradores."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from control_sectores_con_exteriores_grandes import Test


stats = Counter()
rng = Random(301220267)


def verify(board, profile):
    hist = Counter()
    ages = [10**9]*(max(profile)+2)
    for x in reversed(range(1, board.K+1)):
        col = set(board.marks[x])
        assert len(col) == len(board.marks[x])
        assert all(0 < y <= profile[x-1] for y in col)
        for y in reversed(range(1, profile[x-1]+1)):
            ages[y] = 0 if y in col else min(ages[y+1], ages[y])+1
            assert ages[y] < 10**9
            hist[ages[y]] += 1
    for j, n in hist.items():
        board.want[j] -= n
        board.want[j+1] += 2*n
        board.want[j+2] -= n
    assert not any(board.want.values()), board.want
    stats["celdas"] += sum(profile)


def odp1(e, twin, unused):
    b = sorted([rng.randint(1,10) for _ in range(e)], reverse=True)
    if twin:
        b[0], b[1] = b[1], b[0]
        for i in range(unused):
            b[i+2] += 20
    board = Test(b, 1)
    X = list(accumulate(b))
    D = 0
    if not twin:
        for d in [1, 3, 31]:
            board.ordinary(d)
            D += d
    Y = [D]*e
    steps = []
    for j in range(2 if twin else 1, e):
        extra = []
        if twin:
            if b[j] > b[1]:
                extra = [[0, 1]]
                stats["simultáneos"] += 1
            else:
                extra = [[0], [1]]
        for idx in [[i] for i in reversed(range(2 if twin else 0, j))]+extra:
            allowed = not any(2 <= k < unused+2 for k in idx+[j])
            d = rng.choice([0,1,3,90]) if allowed else 0
            if j == e-1 and idx == [0]:
                d = 5
            steps.append((idx,j,d))
    for idx,j,d in steps:
        if d:
            assert len(idx) == 1
            board.line([b[idx[0]], b[j], d])
            for k in range(e):
                if k not in (idx[0],j):
                    board.line([b[k], d])
        else:
            for i in idx:
                board.line([b[i], b[j]])
        for i in range(e):
            delta = d+(b[j] if i in idx else 0)
            if delta:
                Y[i] += delta
                board.mark(X[i],Y[i])
        assert all(0 <= Y[i]-Y[i+1] <= b[i+1] for i in range(e-1))
        D += d
    final = [D+sum(b[i+1:]) for i in range(e)]
    if twin:
        final[0] = final[1]
    assert final == Y
    verify(board,[v for v,w in zip(final,b) for _ in range(w)])
    stats["ODP1 doble" if twin else "ODP1 simple"] += 1


class Local(Test):
    def bridge(self, goal):
        assert self.order == goal

    def __init__(self, b, c):
        if len(b)>1:
            super().__init__(b,c)
        else:
            self.e = self.h = 1
            self.order = [0]
            self.top = self.layers = 0
            self.K = b[0]
            self.c, self.b = c,b
            self.marks = [[] for _ in range(self.K+1)]
            self.want = Counter()
            self.left = set()

    def ordinary(self, d=None, mark=True):
        self.spent.append(d)
        super().ordinary(d,mark)


def odp2(r,n,c):
    b = sorted([c+rng.randint(1, 8) for _ in range(r)], reverse=True)
    b.extend(rng.randint(1,c) for _ in range(n))
    board = Test(b,c)
    board.ordinary(33)
    if n:
        d = 5
        sectors = board.prepare(d, [[0,r]], False)
        board.build(d,sectors,False)
        board.bridge(list(range(r+n)))
    X = list(accumulate(b))
    H = [0]*r
    light = [list(range(1,n+1))]
    last = list(range(n+1))
    for j in range(1,r):
        for i in reversed(range(j)):
            d = rng.choice([0,1,3,31])
            if i==0 and j==1:
                d = 32
            if d:
                loc = Local(b[r-1:], c)
                loc.hi = b[r-1]
                loc.spent = []
                groups = light if n>=2 and light else []
                if groups:
                    board.left.difference_update(combinations(range(r, r+n), 2))
                    light = []
                sectors = loc.prepare(d, groups, False)
                last = sum(sectors[0],[])
                loc.order = last[:]
                loc.build(d, sectors, False)
                base = board.top
                offset = X[r-2]
                for x in range(1,loc.K+1):
                    for y in loc.marks[x]:
                        board.mark(offset+x,base+y)
                board.want.update(loc.want)
                board.layers += loc.layers
                board.line([b[i],b[j],d])
                if j==r-1:
                    board.want[0] -= 1
                    board.want[b[j]+d] -= 1
                    board.want[b[j]] += 1
                    board.want[d] += 1
                for k in range(r-1):
                    if k not in (i,j):
                        board.line([b[k],d])
                    for h in loc.spent:
                        board.line([b[k],h])
                    level = base+H[k]
                    for h in loc.spent[:1]+[d+(b[j] if k==i else 0)]+loc.spent[1:]:
                        level += h
                        board.mark(X[k], level)
                board.top += loc.top
                stats["tramos derechos"] += 1
            else:
                board.mark(X[i], board.top+H[i]+b[j])
            board.left.remove((i,j))
            H[i] += b[j]
            if not d:
                board.line([b[i],b[j]])
    for i,j in board.left:
        board.line([b[i], b[j]])
    order = list(range(r-1))+[i+r-1 for i in last]
    w = [b[i] for i in order]
    x = list(accumulate(w))
    for k in range(r+n):
        y = board.top+H[k] if k<r else board.top
        for j in reversed(range(max(r,k+1), r+n)):
            y += w[j]
            board.mark(x[k],y)
    profile = [board.top+board.K-p for p,t in zip(x,w) for _ in range(t)]
    verify(board,profile)
    stats["ODP2"] += 1


if __name__ == "__main__":
    for e in range(3,11):
        for _ in range(3):
            odp1(e,False,0)
            for u in range(e-2):
                odp1(e,True,u)
    for r in range(2,7):
        for n in range(5):
            for c in (1,3,5):
                odp2(r,n,c)
    print(dict(stats))
