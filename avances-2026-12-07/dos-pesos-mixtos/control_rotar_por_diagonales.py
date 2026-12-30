"""Control de Rotar por diagonales. Python 3.12."""
from collections import Counter
from itertools import permutations
from math import gcd
from random import Random
from control_puentes_de_pesos_divisibles import lines


rng = Random(20261230)


def move(weights, start, heights):
    # El peso en la posición start pasa al final.
    a, y, xs = weights[:start], weights[start], weights[start+1:]
    H, K = sum(heights), sum(weights)
    assert H-heights[-1] < y <= H
    marks = {(K, H)}
    L = 0
    for c in heights:
        x = 0
        for w in a:
            x += w
            marks.add((x, H-L))
        x += L
        if L:
            marks.add((x, H-L))
        for w in xs:
            x += w
            marks.add((x, H-L))
        L += c
    return marks


def verify_bridge():
    count = cells = 0
    for a in permutations([1, 2, 3, 5, 7]):
        for j in range(len(a)):
            for seed in range(8):
                heights = []
                while sum(heights) < a[j]:
                    heights.append(1 if not seed else rng.randint(1, 6))
                b = a[:j]+a[j+1:]+a[j:j+1]
                H = sum(heights)
                m = move(a, j, heights)
                ea = [sum(a[:i+1]) for i, w in enumerate(a) for _ in range(w)]
                eb = [sum(b[:i+1]) for i, w in enumerate(b) for _ in range(w)]
                hist = Counter()
                for x in range(1, sum(a)+1):
                    for z in range(1, H+1):
                        f = min(p+q for p, q in m if p >= x and q >= z)
                        assert ea[x-1] <= f <= H+eb[x-1]
                        hist[f-x-z] += 1
                assert hist == Counter(i+j for w in a for h in heights
                                       for i in range(w) for j in range(h))
                count += 1
                cells += H*sum(a)
    print("Movimientos aislados y celdas", count, cells)


def example(b, S, W):
    e, K = len(b), sum(b)
    u, g = min(S), gcd(*S)
    assert u-g <= min(b) and all(x % g == 0 for x in b[1:])
    m = (sum(W)+g)//u
    assert m*u == sum(W)+g and set(W) <= set(S)
    rhs = Counter()

    def add(a):
        rhs[0] += len(a)-1
        for x in a:
            rhs[x] -= 1
        rhs[sum(a)] += 1

    def simple(s):
        for x in b:
            add((x, s))

    bands = []
    hsum = 0
    for d, groups in lines(e):
        t = [0]*e
        for q in groups:
            add([b[i] for i in q]+([d] if d else []))
            for i in q:
                t[i] = sum(b[j] for j in q if j > i)//g
        hsum += max(t)
        order = sorted(range(e), key=lambda i: (t[i], -i))
        stacks = [[d+g*r]+[u]*(m*(max(t)-r))+W*r for r in t]
        bands.append((order, stacks))
    E = [sum(b[i+1:])//g for i in range(e)]
    for s in [u]*(m*hsum)+W*E[0]:
        simple(s)
    bands.append((list(range(e)), [W*(E[0]-r)+[u]*(m*r) for r in E]))
    marks = set()
    seq = list(reversed(range(e)))
    Y = steps = 0
    for k, (order, stacks) in enumerate(bands):
        for it in order[1:]:
            j = seq.index(it)
            if j == e-1:
                continue
            cls = []
            while sum(cls) < b[it]:
                c = rng.randint(1, 9)
                cls.append(c)
                simple(c)
            M = move([b[i] for i in seq], j, cls)
            marks.update((x, y+Y) for x, y in M)
            steps += 1
            Y += sum(cls)
            seq.append(seq.pop(j))
        assert order == seq
        x, up = 0, []
        for i in order:
            x += b[i]
            y = Y
            for h in stacks[i]:
                if h:
                    y += h
                    marks.add((x, y))
            up.extend([y]*b[i])
        if k < len(bands)-1:
            assert len(set(up)) == 1
            Y = up[0]
    assert all(up[sum(b[:i])]-up[-1] == g*E[i] for i in range(e))
    above = [10**9]*(up[0]+2)
    lhs = Counter()
    for x in range(K, 0, -1):
        for y in range(up[x-1], 0, -1):
            d = 0 if (x, y) in marks else 1+min(above[y], above[y+1])
            assert d < 10**9
            above[y] = d
            lhs[d] += 1
            lhs[d+1] -= 2
            lhs[d+2] += 1
    assert lhs == rhs
    return steps, len(marks), sum(up)


if __name__ == "__main__":
    verify_bridge()
    out = []
    for e in range(2, 9):
        for S, W in [([2], []), ([4], []), ([5], []), ([4, 6], [6]),
                     ([6, 9], [9]), ([3, 4], [4, 4]), ([2, 7], [7])]:
            g = gcd(*S)
            for it in range(3):
                b = [max(min(S)-g, 1)+it]
                b.extend(g*rng.randint(max(1, min(S)//g-1), 4) for _ in range(e-1))
                out.append(example(b, S, W))
    print("Tableros, movimientos, marcas y celdas")
    print(len(out), *(sum(z) for z in zip(*out)))
