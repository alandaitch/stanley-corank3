"""Controles auxiliares del ajuste CPDO1. Python 3.12."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from random import Random


random = Random(3012202615)
stats = Counter()


def indices(bs):
    I = list(range(len(bs)))
    if sum(t % 2 for t in bs) < 2:
        return None
    lo, hi = 0, len(I)-1
    if sum(bs) % 2:
        I.remove(next(i for i in I if i not in (lo, hi) and bs[i] % 2))
    W = sum(bs[i] for i in I)
    assert W % 2 == 0 and len(I) >= 5
    assert bs[lo] == min(bs) and bs[hi] == max(bs)
    if bs[lo] == 1:
        assert W-(2 if len(I) < len(bs) else 0) >= max(2, max(bs))+1
    else:
        assert W >= max(8, 2*bs[lo]+2, max(bs)+2)
    return I


def parts(n):
    assert n >= 2
    return [2]*((n-3*(n % 2))//2)+[3]*(n % 2)


class Strip:
    def __init__(self, bs):
        self.width = sum(bs)
        self.height = 0
        self.heights = []
        self.marks = set()

    def add(self, x, y):
        assert 0 < x <= self.width and y > 0
        self.marks.add((x, y))

    def band(self, widths, h):
        x = 0
        self.height += h
        for t in widths:
            x += t
            self.add(x, self.height)
        assert x == self.width

    def fill(self, u, v, w, h):
        x = u
        for a in parts(w):
            y = v
            for d in parts(h):
                self.add(x+a, y+d)
                if d == a == 3:
                    self.add(x+2, y+2)
                y += d
            x += a

    def diagonal(self, u, w, l, h):
        start = 2+w % 2
        H = l+2-start
        for x in range(start, w+1, 2):
            for y in range(l+2-x, H+1, 2):
                self.add(u+x, self.height+y)
        self.fill(u, self.height+H, w, h-H)

    def hist(self):
        q = Counter()
        bound = [10**9]*(max(self.heights)+2)
        for x in reversed(range(1, self.width+1)):
            for y in reversed(range(1, 1+self.heights[x-1])):
                bound[y] = min(bound[y], bound[y+1],
                               x+y if (x, y) in self.marks else 10**9)
                t = bound[y]-x-y
                assert 0 <= t < 10**9//2
                q[t] += 1
        stats['celdas'] += sum(q.values())
        return q


def residual(bs, I, U, exceptional, simple):
    K, b = sum(bs), max(bs)
    W = sum(bs[j] for j in I)
    M = W//2
    kept = K-W
    board = Strip(bs)
    num = Counter()

    def line(weights, n=1):
        num[0] += (len(weights)-1)*n
        for t in weights:
            num[t] -= n
        num[sum(weights)] += n

    for d in simple:
        board.band(bs, d)
        for t in bs:
            line([t, d])

    def protect():
        board.band(parts(K), b-1)

    protect()
    y0 = board.height
    for j in I:
        for _ in range(U//M):
            board.height += bs[j]
            for x in range(kept+2, K+1, 2):
                board.add(x, board.height)
    assert board.height == y0+2*U
    if kept:
        for k in range(1, U+1):
            board.add(kept, y0+2*k)
    protect()
    # El relleno se inserta antes de las excepciones.
    extra = 2*(b-1)
    for d, groups in exceptional:
        if d >= 2:
            extra += K
        else:
            extra -= d
            for G in groups:
                w = sum(bs[i] for i in G)
                extra += (K+2)*(w+d-2 > b)+2*d
    lam = (extra+3)//2
    board.fill(0, board.height, K, 2*lam-extra)
    board.height += 2*lam-extra
    for t in bs:
        line([2, t], U+lam)
    for d, groups in exceptional:
        x = 0
        for G in groups:
            widths = [bs[j] for j in G]
            line(widths+([d] if d else []))
            w = sum(widths)
            l = w+d-2
            if d >= 2:
                board.diagonal(x, w, l, K+d)
                x += w
            else:
                if l > b:
                    small = max(2, l-b)
                    board.diagonal(K-small, small, l, K+2)
                    board.fill(0, board.height, K-small, K+2)
                    board.height += K+2
                if d == 1:
                    for p in [2, 3]:
                        board.add(p, board.height+2)
                    board.fill(3, board.height, K-3, 2)
                    board.height += 2
        if d >= 2:
            assert x == K
            board.height += K+d
    assert board.height == sum(simple)+2*(U+lam)+sum(d for d, _ in exceptional)
    x = 0
    for i, t in enumerate(bs):
        y = board.height
        for r in bs[i+1:]:
            board.fill(x, y, t, r)
            y += r
        x += t
        board.heights += [y]*t

    target = Counter()
    val = diff = 0
    for j in range(max(num)+1):
        diff += num[j]
        val += diff
        target[j] = val
    assert val == diff == 0
    target.subtract(board.hist())
    assert sum(target.values()) == 0 and target[1] == 2*target[0]
    assert all(not v or j <= b for j, v in target.items())
    return target


def case(bs):
    I = indices(bs)
    if not I or bs[0] < 2:
        return
    Q = list(range(len(bs)))
    unused = set(combinations(Q, 2))
    exceptional = []
    for d in [1, random.randint(2, 240), 2, 0, random.randint(3, 17)]:
        points = set(Q)
        groups = []
        for i, j in random.sample(sorted(unused), len(unused)):
            if i in points and j in points:
                G = [i, j]
                points -= {i, j}
                for z in sorted(points):
                    if set(combinations(sorted(G+[z]), 2)) <= unused and random.random() < .35:
                        G.append(z)
                        points.remove(z)
                unused -= set(combinations(sorted(G), 2))
                groups.append(G)
        if groups:
            exceptional.append((d, groups+([[p] for p in sorted(points)] if d else [])))
    exceptional += [(0, [[x, y]]) for x, y in sorted(unused)]
    M = sum(bs[i] for i in I)//2
    simple = [1, 7, 30]
    small = residual(bs, I, M, exceptional, simple)
    large = residual(bs, I, 5*M, exceptional, simple)
    assert small == large
    stats['geometrías'] += 1
    stats['con índice apartado'] += len(I) < len(bs)
    stats['sin exterior de peso dos'] += bs[0] > 2


if __name__ == '__main__':
    for e in range(6, 10):
        for bs in combinations_with_replacement(range(1, 13), e):
            indices(bs)
            stats['listas'] += 1
    for e in range(6, 10):
        for _ in range(40):
            case(sorted(random.randint(random.choice([2, 3, 5]), 11) for _ in range(e)))
    case([3]*7)
    case([2, 3, 3, 3, 4, 91])
    for k, v in stats.items():
        print(k, v)
