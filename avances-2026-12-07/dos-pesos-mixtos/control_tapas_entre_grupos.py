"""Control por edades de TEG1, con pesos de capa variables."""
from collections import Counter
from itertools import combinations
from random import Random


stats = Counter()
rng = Random(301220265)


def pairs(points):
    return set(combinations(sorted(points), 2))


def lists(e):
    """Particiones compatibles. Las parejas libres restantes van en dos puntos."""
    available = pairs(range(e))
    out = []
    if e == 8:
        out.append((1, [[1, 2, 3], [4, 5], [6, 7]]))
        for group in out[-1][1]:
            available.difference_update(pairs(group))
    for j in range(2*e):
        if not available:
            break
        d = rng.choice([0, 0, 1, 2, 25, 133])
        groups = []
        remaining = set(range(e))
        while remaining:
            active = sorted(pairs(remaining) & available)
            if not active:
                break
            g = list(rng.choice(active))
            for v in sorted(remaining-set(g)):
                if rng.randrange(2) and pairs(g+[v]) <= available:
                    g.append(v)
            if d == 0 and len(g) == 2:
                break
            groups.append(g)
            available -= pairs(g)
            remaining -= set(g)
            if not d or rng.randrange(4) == 0:
                break
        if groups:
            out.append((d, groups))
    rng.shuffle(out)
    return out


class Board:
    def __init__(self, b):
        self.e = len(b)
        self.K = sum(b)
        self.b = b
        self.second = max(b[1:])
        self.top = 0
        self.marks = [[] for _ in range(self.K+1)]
        self.order = list(range(self.e))
        self.layers = 0
        self.want = Counter()
        self.left = pairs(self.order)

    def mark(self, x, y):
        self.marks[x].append(y)

    def line(self, sizes):
        self.want[0] += len(sizes)-1
        self.want[sum(sizes)] += 1
        for s in sizes:
            self.want[s] -= 1

    def ordinary(self, d=None, mark=True):
        if d is None:
            d = self.second+rng.choice([0, 0, 0, 1, 3])
            self.layers += 1
            if d < self.b[0]:
                stats["capas menores que máximo"] += 1
        self.top += d
        x = 0
        for i in self.order:
            x += self.b[i]
            self.line([self.b[i], d])
            if mark:
                self.mark(x, self.top)

    def add_list(self, d, given):
        b = self.b
        outside = sorted(set(self.order)-set(sum(given, [])))
        groups = given.copy()
        if 0 in outside:
            groups.append([0])
            outside.remove(0)
        rng.shuffle(outside)
        rng.shuffle(groups)
        groups.sort(key=lambda g: 0 not in g)
        for g in groups:
            rng.shuffle(g)
            g.sort(key=lambda t: t != 0)
            self.line([b[i] for i in g]+([d] if d else []))
            assert pairs(g) <= self.left
            self.left -= pairs(g)
        for i in outside:
            if d:
                self.line([b[i], d])
        S = sum(groups, [])
        self.order = S+outside
        assert self.order[0] == 0
        self.ordinary()
        # Escalera y tapas.
        x = 0
        self.top += d
        H = {}
        for k, g in enumerate(groups):
            H0 = sum(b[i] for i in g)
            for i in g:
                x += b[i]
                H0 -= b[i]
                H[i] = H0
                if d+H[i]:
                    self.mark(x, self.top+H[i])
                for h in groups[k+1:]:
                    for j in h:
                        H[i] += b[j]
                        self.mark(x, self.top+H[i])
                        stats["tapas"] += 1
        for i in outside:
            x += b[i]
            H[i] = 0
            if d:
                self.mark(x, self.top)
        # Intercambios.
        for r in range(1, len(S)):
            pivot = S[r]
            order = self.order[:]
            for j in reversed(range(r)):
                other = order[j]
                assert order[j+1] == pivot
                assert H[other] == H[pivot]+b[pivot]
                H[other] = H[pivot]
                self.ordinary(mark=False)
                x = 0
                for i in order:
                    x += b[i]
                    if i != other:
                        self.mark(x, self.top+H[i])
                order[j], order[j+1] = order[j+1], order[j]
                stats["intercambios"] += 1
        assert not any(H.values())
        self.ordinary()
        stats["listas"] += 1
        if d == 0:
            stats["libres de al menos tres"] += 1

    def check(self):
        e = self.e
        assert self.layers <= (e+2)*e*(e-1)//2
        for i, j in self.left:
            self.line([self.b[i], self.b[j]])
        profile = []
        x = 0
        for pos, i in enumerate(self.order):
            x += self.b[i]
            y = self.top
            for j in reversed(self.order[pos+1:]):
                y += self.b[j]
                self.mark(x, y)
            profile += [y]*self.b[i]
        hist = Counter()
        age = [10**9]*(max(profile)+2)
        for x in reversed(range(1, self.K+1)):
            marks = set(self.marks[x])
            assert len(marks) == len(self.marks[x])
            assert all(1 <= y <= profile[x-1] for y in marks)
            for y in reversed(range(1, profile[x-1]+1)):
                age[y] = 0 if y in marks else 1+min(age[y], age[y+1])
                assert age[y] < 10**9
                hist[age[y]] += 1
        for j, count in hist.items():
            self.want[j] -= count
            self.want[j+1] += 2*count
            self.want[j+2] -= count
        assert not any(self.want.values())
        stats["tableros"] += 1
        stats["celdas"] += sum(profile)


if __name__ == "__main__":
    for e in range(2, 10):
        for i in range(21):
            b = [rng.randrange(1, 6) for _ in range(e)]
            b[0] = max(b)+(0 if i%3 == 0 else rng.choice([5, 90]))
            board = Board(b)
            for d in (1, 33):
                board.ordinary(d)
            for d, groups in lists(e):
                board.add_list(d, groups)
            board.check()
    print(dict(stats))
