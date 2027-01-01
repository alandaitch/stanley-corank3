"""Control de las cuentas y de los contactos para RPC1."""
from collections import Counter
from itertools import accumulate, product
from math import lcm


stats = Counter()


def rect(w, h, count=1):
    return Counter({j: count*min(j+1, w, h, w+h-1-j) for j in range(w+h-1)})


def split(n):
    assert n >= 2
    return [2]*((n-3*(n%2))//2)+[3]*(n%2)


def partition(a, K):
    return [1]*K if a == 1 else split(K)


class Board:
    def __init__(self, width, height, a):
        self.w, self.h, self.a = width, height, a
        self.marks = set()

    def add(self, x, y):
        assert 0 <= x < self.w and 0 <= y < self.h
        self.marks.add((x, y))

    def ordinary(self, x, y, widths, d):
        for end in accumulate(widths):
            self.add(x+end-1, y+d-1)

    def fill(self, x, y, w, h):
        i = x
        for r in partition(self.a, w):
            j = y
            for s in partition(self.a, h):
                self.add(i+r-1, j+s-1)
                if r == s == 3:
                    self.add(i+1, j+1)
                j += s
            i += r

    def hist(self, y0=0, height=None):
        if height is None:
            height = self.h-y0
        top = [10**7]*(self.w+1)
        q = Counter()
        for y in reversed(range(self.h)):
            for x in reversed(range(self.w)):
                v = 0 if (x, y) in self.marks else 1+min(top[x], top[x+1])
                assert v <= self.w+self.h
                top[x] = v
                if y0 <= y < y0+height:
                    q[v] += 1
        stats["celdas"] += self.h*self.w
        return q


def same_high(a, q, p, B, deficit=0):
    if a == 2:
        assert 2*q[0]-q[1] == deficit
    assert all(q[j] == p[j] for j in set(q) | set(p) if j > B), (q, p, B)


def island(board, start, width, l):
    if board.a == 1:
        for x in range(width):
            for y in range(max(0, l-x), board.h):
                board.add(start+x, y)
    else:
        x0 = 1+width%2
        H = l-x0+1
        for x in range(x0, width, 2):
            for y in range(l-x, H, 2):
                board.add(start+x, y)
        board.fill(start, H, width, board.h-H)


def islands(bs, c):
    a, b, K = min(bs), max(bs), sum(bs)
    B = max(c, b)+a-2
    for cuts in product((0, 1), repeat=len(bs)-1):
        idx = [0]+[i+1 for i, flag in enumerate(cuts) if flag]+[len(bs)]
        groups = [bs[i:j] for i, j in zip(idx, idx[1:])]
        for d in (0, 1, 2, 10, 300):
            x = 0
            q = Counter()
            target = Counter()
            together = a == 1 or d >= 2
            if together:
                block = Board(K, d+K, a)
            for group in groups:
                w = sum(group)
                l = w+d-2
                H = d
                for b0 in group:
                    if H:
                        target.update(rect(H, b0))
                    H += b0
                if together:
                    island(block, x, w, l)
                    x += w
                elif l > B:
                    block = Board(K, K+2, a)
                    W = max(2, l-B)
                    island(block, K-W, W, l)
                    block.fill(0, 0, K-W, K+2)
                    q.update(block.hist())
                if a == 2 and d == 1:
                    block = Board(K, 2, a)
                    block.add(1, 1)
                    block.add(2, 1)
                    block.fill(3, 0, K-3, 2)
                    q.update(block.hist())
            if together:
                q = block.hist()
            same_high(a, q, target, B, len(groups) if d == 1 else 0)
            stats["listas de grupos"] += 1


def transform(a, c, b):
    assert b > c
    D = c+a-2
    K = max(12, b+2, 2*c+2)
    q = rect(a, b)
    if c-a == 1 and a == 2:
        p = rect(c, b, 2)
        F = b+1
        H = F+4+(F%2)
        board = Board(K, H, a)
        board.fill(0, 0, K-6, H)
        for x, y in [(2, 3), (3, 1), (5, 2), (5, F+1), (3, H-1), (5, H-1)]:
            board.add(K-6+x, y)
        for y in range(1, H, 2):
            if y != 3:
                board.add(K-5, y)
        q.update(board.hist())
    else:
        p = rect(c, b)
        if c != a:
            B = b+a
            board = Board(K, B+c+1-a, a)
            board.ordinary(0, B, partition(a, K), c+1-a)
            board.ordinary(K-c+a, 0, [c-a], B)
            board.fill(0, 0, K-c+a, B)
            q.update(board.hist())
    same_high(a, q, p, D)
    stats["conversiones"] += 1


def stages(bs, c, first, other, margin):
    a, b, K = min(bs), max(bs), sum(bs)
    L = max(c, b)
    for active, config in ((True, first), (False, other)):
        P = sum(bs[i] for i in config)
        W = K-P
        m = W//c
        s = margin if active else 0
        A = W-s
        M = A//a
        t = 2*c*L*a if active else 0
        h = 2*c*K+t
        X = L+1-a
        board = Board(K, h+X, a)
        board.ordinary(0, h, partition(a, K), X)
        q = Counter()
        for y in range(0, h, c):
            board.ordinary(0, y, [bs[i] for i in config], c)
            for i in config:
                q.update(rect(bs[i], c))
        y = t
        for _ in range(2*c):
            for size in bs:
                board.ordinary(P, y, [c]*m, size)
                q.update(rect(c, size, m))
                y += size
        assert y == h
        if active:
            assert not P or s >= c
            assert W == A+s and s%c == 0 and A == M*a
            for y in range(0, t, a):
                board.ordinary(P, y, [c]*(s//c), a)
                q.update(rect(a, c, s//c))
            y = 0
            for d in ([c]*(L*a)+[L]*(c*a)):
                board.ordinary(P+s, y, [a]*M, d)
                q.update(rect(a, d, M))
                y += d
            assert y == t
        assert board.hist(0, h) == q
        stats["tramos"] += 1


def allocation(bs, c, first, other, s):
    a, b, K = min(bs), max(bs), sum(bs)
    L = max(c, b)
    W, V = [K-sum(bs[i] for i in row) for row in (first, other)]
    m, n = W//c, V//c
    A = W-s
    M = A//a
    assert W == m*c and V == n*c and M*a == A and s%c == 0
    assert all((first+other).count(i) <= 2 for i in range(len(bs)))
    assert (first+other).count(0) < 2 and bs[0] == a
    assert A >= (L+1 if a == 1 else max(8, L+2, 2*c+2 if c%2 else 0))
    Q = lcm(*(d*k for k in (m, n) if k for d in bs))
    step = 2*a*c*M*Q
    for factor in range(1, 61):
        gamma = factor*step if b > c else 0
        beta = gamma*(2 if a == 2 and c == 3 else 1)
        lam = 10*factor*K*step
        U = 100*m*K*lam
        R = U+lam
        T = U//(4*m)
        assert m*T*2 < a*U
        Z = (m*T+lam*K-beta*b)//a
        alpha = (A*T-a*gamma*L)//(a*c)
        assert Z >= 0 and alpha > 0 and alpha%M == gamma%M == 0
        assert a*Z == m*T+lam*K-beta*b
        assert A*T == a*(alpha*c+gamma*L)
        assert (Z-alpha)*a*c-s*T == (lam*K-beta*b)*c+a*gamma*L
        remaining = [R-(first+other).count(i)*(U//2) for i in range(len(bs))]
        remaining[0] -= Z
        remaining[-1] -= beta
        capacity = (U*c//2-T)*m+U*c//2*n
        assert sum(d*k for d, k in zip(bs, remaining)) == capacity
        assert all(k >= 0 and k%Q == 0 for k in remaining)
        assert T%Q == (U*c//2)%Q == 0 and T%(a*c) == 0
        stats["asignaciones"] += 1


if __name__ == "__main__":
    for a in (1, 2):
        for c in range(2, 12):
            for b in range(c+1, 24):
                transform(a, c, b)
    cases = [
        ([1, 2, 2, 5], 3, [0], [1, 2], 3),
        ([2, 3, 3, 6], 4, [0], [1, 2], 4),
        ([2, 3, 4, 8], 3, [0], [2, 2], 3),
        ([2, 3, 3, 4], 2, [], [], 0),
        ([2, 2, 3, 4, 4, 5], 5, [], [], 0),
        ([2, 3, 3, 7], 3, [], [], 3),
        ([1, 2, 4, 5], 2, [], [], 0),
        ([2, 3, 3], 4, [], [], 0),
        ([1, 1, 1, 1], 2, [], [], 0),
        ([1, 2, 3, 7], 4, [0], [1, 2], 4),
    ]
    for args in cases:
        islands(*args[:2])
        stages(*args)
        allocation(*args)
    print(dict(stats))
