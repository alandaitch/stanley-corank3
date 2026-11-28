"""Paletas para longitudes mezcladas y barrido con anchura creciente."""

from collections import Counter, defaultdict
from math import comb
from random import Random
from tiras_alternas import verificar_distancias


def mezcla(lengths, maximum):
    """Retorna rectángulos (anchura,altura,borde alternado) y rectas reservadas."""
    batch = 32 * maximum
    assert len(lengths) == batch and lengths == sorted(lengths)
    a, b = lengths[0], lengths[-1]
    saved = []
    while True:
        forbidden = [j for j in range(a, b)
                     if sum(length > j for length in lengths) < 2*(b-j)-1]
        if not forbidden:
            break
        cut = min(forbidden)
        saved.extend(length for length in lengths if length > cut)
        lengths = [length for length in lengths if length <= cut]
        b = lengths[-1]
    n = len(lengths)
    N = n // 2
    assert n >= 30*maximum
    widths = range(a-2, 0, -2)

    def loss(v):
        return sum(v * max(0, width-v)+(v//2)*(width >= v) for width in widths)

    shapes = [(w, 2*N, True) for w in widths]
    for j in range(2, b):
        count = sum(length > j for length in lengths)
        h = count - N*(j < a) + 3*j-2*b+1+loss(j-1)-2*loss(j)+loss(j+1)
        assert j <= h <= 40*maximum
        shapes.append((j, h, False))
    area = sum(w*h for w, h, _ in shapes)
    full_area = sum(comb(length, 2) for length in lengths)
    assert 2*maximum*(full_area-area)+16*maximum**2*(b-a) >= full_area
    return shapes, saved


def chequear_inventario(lengths, maximum, geometric):
    batch = 32 * maximum
    count = len(lengths)
    saved = []
    pending = Counter()
    analytic = Counter()
    orig = sorted(lengths)
    for i in range(0, count-count%batch, batch):
        part = orig[i:i+batch]
        shapes, discarded = mezcla(part, maximum)
        assert len(discarded) <= 2*(part[-1]-part[0])
        saved.extend(discarded)
        for shape in shapes:
            pending[shape] += 1
    assert len(saved) <= 2*maximum
    saved.extend(orig[count-count%batch:])
    assert len(saved) < 34*maximum
    for width, height, alt in pending:
        repeat = pending[width, height, alt]
        if geometric:
            hist = verificar_distancias(width, height, alt)
            for v in range(1, maximum):
                analytic[v] += repeat*sum(n for j, n in hist.items() if j>=v)
        else:
            for v in range(1, width+1):
                allowed = max(0, height-v)
                shift = (height//2-v//2) if 0 < v <= height else 0
                # Top row has opposite parity to its nearest sparse predecessor.
                analytic[v] += repeat*((width-v)*allowed+(shift if alt else 0))
    for length in saved:
        for v in range(1, length):
            analytic[v] += comb(length-v, 2)
    for v in range(1, maximum):
        assert analytic[v] == sum(comb(max(0, l-v), 2)*n for l, n in Counter(orig).items())
    area = sum(w*h*num for (w,h,_), num in pending.items()) + sum((l-1)**2 for l in saved)
    target = sum(comb(l, 2)*n for l, n in Counter(orig).items())
    assert 2*maximum*area <= (2*maximum-1)*target+100*maximum**4
    return pending, Counter(saved)


def barrer(n, t, stock, remaining):
    wlim = n*t
    bywidth = defaultdict(Counter)
    for (w, h, _), count in stock.items():
        bywidth[w][h] += count
    for l, count in remaining.items():
        bywidth[l-1][l-1] += count
    x = y = rects = opened = 0
    for w, entries in sorted(bywidth.items()):
        for h, count in sorted(entries.items()):
            while count:
                last = x+w-1
                assert last < wlim
                ceiling = t * (n-1-last//t)
                bottom = 0
                for edge in (0, n-1):
                    first = max(x, edge)
                    if first <= last and first < edge+n-1:
                        bottom = max(bottom, n-1-first+edge)
                y = max(y, bottom)
                fit = min(count, max(0, ceiling-y)//h)
                y += fit*h
                rects += fit
                count -= fit
                if count:
                    x += w
                    y = 0
                    opened += 1
    return rects, opened+1


def main():
    rng = Random(20261128)
    checked = removed = 0
    for m in range(6, 26):
        full = 32*m
        cases = [[rng.randint(3, m-1) for _ in range(full*3-1)] for _ in range(2)]
        cases += [[3]*(full-m)+[m-1]*m, [3]*(full-1)+[m-1]]
        for example in cases:
            _, leftover = chequear_inventario(example, m, True)
            checked += 1
            removed += sum(leftover.values())
    print(f'inventarios por distancias {checked}, rectas individuales {removed}')
    for t, n in ((5,1999),(7,3001),(9,4001),(11,12007)):
        sizes = []
        for layer in range(t-2):
            l = t-1-layer%(t-3)
            points = [1<<j for j in range(l)]
            assert len({(i-j)%n for i in points for j in points if i!=j}) == l*(l-1)
            sizes.extend([l]*n)
        stock, remaining = chequear_inventario(sizes, 2*t, False)
        rects, stripes = barrer(n, t, stock, remaining)
        print(f'puntos {n*t+1}, exteriores cortas no ordinarias {len(sizes)}, rectángulos {rects}, franjas usadas {stripes}')


if __name__ == '__main__':
    main()
