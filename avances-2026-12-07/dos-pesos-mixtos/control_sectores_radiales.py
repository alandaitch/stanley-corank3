"""Control de las identidades por divisores, con prioridad x, y, z."""
from itertools import product
from functools import cache
from random import Random


@cache
def layer(l):
    return frozenset((x, y, l-x-y) for x in range(l+1) for y in range(l+1-x))


def add(t, i, w=1):
    m = list(t)
    m[i] += w
    return tuple(m)


@cache
def up(t):
    return {add(t, i) for i in range(3)}


def ideal(top, n):
    out = [None]*n+[top]
    for l in range(n-1, -1, -1):
        out[l] = {m for m in layer(l) if not up(m).isdisjoint(out[l+1])}
    return out


def test(d, alpha, top):
    s = sum(alpha)

    def outside(t):
        return any(x < y for x, y in zip(t, alpha))

    def color(t):
        return max(range(3), key=lambda i: t[i]-alpha[i])

    def lift(t, a=1):
        return add(t, color(t), a)

    old = ideal(top, d)
    f = [{t for t in layer(l)-old[l] if outside(t)} for l in range(d+1)]
    coherent = all(len({color(t) for t in up(v) if outside(t)}) == 1
                   for v in f[d-1])
    for a in (3, 1):
        nt = {t for t in layer(d+a) if outside(t)} - {lift(t, a) for t in f[d]}
        new = ideal(nt, d+a)
        for l in range(d+a+1):
            assert all(map(outside, new[l]))
            lost = {t for t in layer(l)-new[l] if outside(t)}
            exact = set()
            if l >= a:
                for t in f[l-a]:
                    colors = {color(tuple(x+y for x, y in zip(t, w)))
                              for w in layer(d+a-l)
                              if outside(tuple(x+y for x, y in zip(t, w)))}
                    if len(colors) == 1:
                        exact.add(lift(t, a))
            assert lost == exact
    assert coherent == ([len(v) for v in new] ==
                        [min(l+1, s)+(len(old[l-1]) if l else 0) for l in range(d+2)])
    if not coherent:
        return 0, 0
    cover = ideal({lift(t) for t in nt}, d+2)
    c1 = all(lift(t) in cover[l+1] for l in range(d+2) for t in new[l])
    assert c1 == all(not (up(v) & nt) or any(color(t) == color(v) for t in up(v) & nt)
                     for v in f[d])
    excluded = set()
    for k in range(3):
        if alpha[k]:
            j, i = [a for a in range(3) if a != k]
            h, p = divmod(d-s, 2)
            excluded.add(add(add(add(alpha, k, -1), i, h+1), j, h+p))
    assert c1 == (excluded <= top)
    if c1:
        for w in (2, 4):
            inflated = ideal({lift(t, w-1) for t in nt}, d+w)
            assert list(map(len, inflated)) == [
                (len(old[l-w]) if l >= w else 0)
                + sum(min(l-i+1, s) for i in range(w) if 0 <= l-i <= d+1)
                for l in range(d+w+1)]
    return 1, int(c1)


gen = Random(303)
for d in range(1, 10):
    count = ok = good = 0
    for s in range(1, d+1):
        for alpha in sorted(layer(s)):
            ext = sorted(t for t in layer(d) if any(x < y for x, y in zip(t, alpha)))
            masks = (product((0, 1), repeat=len(ext)) if d <= 3
                     else ([gen.randrange(2) for t in ext] for j in range(3)))
            for mask in masks:
                top = {v for v, bit in zip(ext, mask) if bit}
                if not top:
                    continue
                a, b = test(d, alpha, top)
                count += 1
                ok += a
                good += b
    print('d =', d, 'casos =', count, 'coherentes =', ok, 'con inflado =', good)
