"""Control de las secciones 2 a 5 de Puentes de pesos divisibles."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random

rng = Random(30122026)


def lines(e):
    # Cada pareja de Q se asigna a un grupo o a una recta sin centro.
    available = set(combinations(range(e), 2))
    while available:
        taken = set()
        groups = []
        while True:
            choices = [q for q in sorted(available) if not taken.intersection(q)]
            if not choices:
                break
            q = list(rng.choice(choices))
            for x in range(e):
                if x in taken or x in q or rng.random() > .35:
                    continue
                if all(tuple(sorted((x, y))) in available for y in q):
                    q.append(x)
            q.sort()
            groups.append(q)
            taken.update(q)
            available.difference_update(combinations(q, 2))
        if rng.random() < .5:
            for q in groups:
                yield 0, [q]
        else:
            yield rng.randint(1, 18), groups+[[x] for x in range(e) if x not in taken]


def test(b, S, W, R):
    e, K = len(b), sum(b)
    u, v, g = min(S), max(S), gcd(*S)
    assert u <= min(b)+1 and all(x % g == 0 for x in b)
    assert all(x in S for x in W+R)
    assert sum(R) == K if R else v >= max(b)-1
    m, left = divmod(sum(W)+g, u)
    assert left == 0

    # Los términos se calculan con numeradores simétricos.
    rhs = Counter()

    def add(q):
        rhs[0] += len(q)-1
        for x in q:
            rhs[x] -= 1
        rhs[sum(q)] += 1

    tasks = []
    for d, groups in lines(e):
        t = [0]*e
        for l in groups:
            add(([d] if d else [])+[b[i] for i in l])
            for i in l:
                t[i] = sum(b[j] for j in l if j > i)//g
        tasks.append((d, t))
    E = [sum(b[j] for j in range(i+1, e))//g for i in range(e)]
    T, H = E[0], sum(max(t) for d, t in tasks)
    assert E == [sum(t[i] for d, t in tasks) for i in range(e)]
    spare = [rng.randint(1, 25) for _ in range(rng.randint(0, 4))]
    simple = [u]*(m*H)+W*T+(R+[v])*(len(tasks)+1)+spare
    P = e*(e-1)//2
    for x in S:
        assert simple.count(x)-spare.count(x) <= (
            P*max(b)//g*m*(x == u)+T*W.count(x)+(P+1)*(R.count(x)+(x == v)))
    for s in simple:
        for x in b:
            add([s, x])
    D = sum(simple)+sum(d for d, t in tasks)

    Y = [0]*K
    rows = [[] for _ in Y]
    marks = set()

    def band(widths, parts):
        a = 0
        assert sum(widths) == K and len(widths) == len(parts)
        for w, heights in zip(widths, parts):
            for h in heights:
                if h == 0:
                    continue
                assert h > 0
                y = Y[a]+h
                assert (a+w, y) not in marks
                marks.add((a+w, y))
                for x in range(a, a+w):
                    rows[x].extend([a+w+y]*h)
                    Y[x] += h
            a += w

    def simple_band(widths, d):
        band(widths, [[d]]*len(widths))

    def bridge(widths):
        if R:
            for x in sorted(b, reverse=True):
                simple_band(R, x)
        simple_band(widths, v)

    for x in spare:
        simple_band(b, x)
    for d, t in tasks:
        perm = sorted(range(e), key=t.__getitem__)
        widths = [b[i] for i in perm]
        bridge(widths)
        parts = [[d+g*t[i]]+[u]*(m*(max(t)-t[i]))+W*t[i] for i in perm]
        band(widths, parts)
        assert len(set(Y)) == 1
    bridge(b)
    band(b, [W*(T-r)+[u]*(m*r) for r in E])
    assert Y == [D+g*r for x, r in zip(b, E) for _ in range(x)]

    next_col = [10**9]*(max(Y)+1)
    lhs = Counter()
    for x in reversed(range(K)):
        for y in reversed(range(Y[x])):
            value = 0 if (x+1, y+1) in marks else 1+min(next_col[y], next_col[y+1])
            next_col[y] = value
            assert rows[x][y] == x+y+2+value
            lhs[value] += 1
            lhs[value+1] -= 2
            lhs[value+2] += 1
    assert lhs == rhs
    return len(tasks), len(marks), sum(Y)

def examples():
    for e in range(2, 9):
        for c in range(1, 5):
            for _ in range(3):
                b = [c*rng.randint(1, 3) for i in range(e)]
                yield b, [c], [], [c]*(sum(b)//c)
        for _ in range(5):
            b = [rng.randint(1, 8) for i in range(e)]
            yield b, [2, 7], [7], []
        for S, W in [([3, 5], [5]), ([4, 6], [6]), ([3, 4], [4, 4])]:
            for _ in range(3):
                R = [rng.choice(S) for i in range(e+1)]
                b = R[:-1]
                b[0] += R[-1]
                rng.shuffle(b)
                yield b, S, W, R


if __name__ == "__main__":
    out = [test(*z) for z in examples()]
    print("Geometrías, listas, marcas, celdas")
    print(len(out), *(sum(s) for s in zip(*out)))
