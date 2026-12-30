"""Controles de PET1 y PET2 sobre bandas y tableros completos."""
from collections import Counter
from itertools import combinations
from random import Random

rng = Random(20261230)
inf = 10**12
cells = 0


class Board:
    def __init__(self, width):
        self.K = width
        self.prev = [inf] * width
        self.q = Counter()

    def step(self, marks):
        global cells
        width = len(marks)
        cells += width
        row = [inf] * self.K
        age = inf
        for i in reversed(range(width)):
            age = 0 if marks[i] else 1 + min(age, self.prev[i])
            assert age < inf
            row[i] = age
            self.q[age] += 1
        self.prev = row

    def regular(self, h):
        for t in range(h):
            self.step([not t] * self.K)

    def pulse(self, c, d, j, sign=1):
        assert 1 <= j <= min(c-1, d-1, self.K-2)
        before = self.q.copy()
        for t in range(c+d):
            marks = [t in (0, c)] * self.K
            marks[j] = t in (c-1, c)
            for i in range(1, j+1):
                if sign == 1:
                    marks[j-i] = t in (c+d-i, c+d-1)
                else:
                    marks[j-i] = t in (c-i-1, c) or (i == 1 and t == c-1)
            self.step(marks)
        for h in range(max(c, d)):
            before[h] += self.K * ((h < c)+(h < d))
        before[j] += sign
        before[0] -= sign
        assert self.q == before

    def rectangles(self, widths, h):
        assert sum(widths) == self.K
        for t in range(h):
            self.step([not t and i == w-1 for w in widths for i in range(w)])

    def islands(self, widths, u):
        for y in reversed(range(u+self.K)):
            self.step([True]*(self.K-sum(widths)) +
                      [x+y >= w+u-2 for w in widths for x in range(w)])


def check_pulses():
    count = 0
    for c in range(2, 20):
        for d in range(2, 20):
            for j in range(1, min(c, d)):
                for sign in (+1, -1):
                    b = Board(j+2+(c+d) % 3)
                    if sign == 1:
                        b.regular(1)
                    elif (c+d+j) % 2:
                        b.regular(j+1)
                    b.pulse(c, d, j, sign)
                    count += 1
    print("PET2. Pulsos", count, "celdas", cells)


def T(weights):
    w = sum(weights)
    q = Counter()
    for j in range(w-1):
        q[j] = (len(weights)-1)*(j+1) - sum(max(0,j+1-u) for u in weights)
    return q


def setup(weights):
    e = len(weights)
    remaining = set(combinations(range(e), 2))
    exceptional = []
    free = []
    while remaining:
        i, j = rng.choice(sorted(remaining))
        group = [i, j]
        for t in range(e):
            if rng.randrange(3) == 0 and all(tuple(sorted((t, s))) in remaining for s in group):
                group.append(t)
        group.sort()
        remaining.difference_update(combinations(group, 2))
        if rng.randrange(2) == 0:
            free.append(group)
            continue
        u = rng.randint(1, 49)
        groups = [group] + [[i] for i in range(e) if i not in group]
        rng.shuffle(groups)
        exceptional.append((u, groups))

    board = Board(sum(weights))
    total = 0
    for inc, width in zip(weights, weights[1:]):
        total += inc
        for _ in range(width):
            board.step([True]*total)
    q = Counter()
    for u, groups in exceptional + [(0, free)]:
        for group in groups:
            q.update(T([weights[i] for i in group] + ([u] if u else [])))
    return board, q, exceptional, free


def add_simple(q, weights, u, n=1):
    for x in weights:
        for j, v in T([x, u]).items():
            q[j] += n*v


def large(K):
    weights = [1]*K
    board, q, exceptional, free = setup(weights)
    z = Counter()
    for group in free + [g for _, groups in exceptional for g in groups]:
        z.update(T([1]*len(group)))
    for j in reversed(range(1, K-1)):
        for _ in range(z[j]):
            c, d = [K-1+rng.randrange(10) for _ in range(2)]
            board.pulse(c, d, j)
            add_simple(q, weights, c)
            add_simple(q, weights, d)
    for u, groups in exceptional:
        d = K-1+rng.randrange(20)
        board.regular(d)
        add_simple(q, weights, d)
        board.rectangles([len(g) for g in groups], u)
    assert board.q == q


def small(weights, s, mixed):
    K = sum(weights)
    board, q, exceptional, free = setup(weights)
    for u, groups in exceptional:
        board.islands([sum(weights[i] for i in g) for g in groups], u)
    for group in free:
        board.islands([sum(weights[i] for i in group)], 0)
    cost = K*(len(exceptional)+len(free))
    f = s - cost % s
    assert (f+cost) % s == 0 and 1 <= f <= s
    for _ in range(f):
        board.regular(1)
    r = (f+cost)//s
    changes = []
    for j in reversed(range(1, s)):
        delta = q[j] + K*r - board.q[j]
        loss = sum(max(0, x-j-1) for x in weights)*len(exceptional)
        loss += sum(max(0, weights[i]-j-1) for g in free for i in g)
        assert delta == K*r-loss >= 0
        changes.extend([j]*delta)
    assert len(changes) <= K**4
    reserve = r + 2*len(changes) + 1
    assert reserve <= 4*K**4
    for j in changes:
        board.pulse(s, s, j)
    board.regular(s)
    for u in (2, 1, 39):
        board.rectangles(weights, u)
        add_simple(q, weights, u)
    if mixed:
        add_simple(q, weights, 1, K*reserve)
        others = list(weights)
        others.remove(s)
        for h in others:
            for _ in range(reserve):
                board.regular(h)
    else:
        add_simple(q, weights, s, reserve)
    assert board.q == q


if __name__ == '__main__':
    check_pulses()
    n = 0
    for _ in range(5):
        for e in range(2, 9):
            large(e)
            n += 1
            for s in range(1, e-1):
                small([1]*e, s, False)
                n += 1
        for e in range(2, 6):
            weights = [rng.randint(1, 4) for _ in range(e)]
            small(weights, max(weights), True)
            n += 1
    print("PET1. Tableros", n, "celdas acumuladas", cells)
