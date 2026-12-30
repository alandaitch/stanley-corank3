"""Comprobación por divisores de CDUG1 y de los tramos de CDUG2."""
from collections import Counter
from itertools import accumulate, combinations, product
from random import Random

rng = Random(3012202614)
totals = Counter()


def inverse(a, c, tail):
    # Punto x de ancho a, seguido de los anchos de B.
    w = sum(tail)
    assert 0 < w <= c
    for p in accumulate([0]+tail[:-1]):
        yield a, w-p
    for p in accumulate(tail):
        yield a+p, w-p or c


def isolate():
    for c in range(1, 9):
        for mask in range(1 << (c-1)):
            ends = [0]+[j for j in range(1, c) if mask >> (j-1) & 1]+[c]
            full = [y-x for x, y in zip(ends, ends[1:])]
            for tail in (full, full[:-1]):
                if not tail:
                    continue
                for a in range(1, c+1):
                    b = [a]+tail
                    marks = set(inverse(a, c, tail))
                    marks.update((x, 2*c) for x in accumulate(b))
                    q = Counter(min(u+v-x-y for u, v in marks if u >= x and v >= y)
                                for x in range(1, sum(b)+1) for y in range(1, c+1))
                    expect = Counter(i+j for w in b for i in range(w) for j in range(c))
                    expect.subtract(i+j for i in range(a) for j in range(sum(tail)))
                    expect.update(i+j for i in range(a) for w in tail for j in range(w))
                    assert q == expect
                    totals['piezas aisladas'] += 1


def experiment(b, c, pencils, free):
    # Cada haz contiene peso del centro, grupo distinguido y otros grupos por bloques.
    Q = list(range(len(b)))
    K = sum(b)
    assert max(b) <= c
    marks = set()
    base = layers = 0
    order = Q[:]

    def mass(g):
        return sum(b[i] for i in g)

    def mark(x, y):
        assert x > 0 and y > 0 and (x, y) not in marks
        marks.add((x, y))

    def row(left, B, y):
        for i in B:
            left += b[i]
            mark(left, y)

    def standard(seq):
        nonlocal order, layers, base
        assert sorted(seq) == Q
        order = seq[:]
        layers += 1
        base += c
        row(0, seq, base)

    def main_block(G, d, groups):
        nonlocal base, layers
        seq = G[:]
        H = {i: mass(G[j+1:]) for j, i in enumerate(G)}
        right = []
        rest = set(Q)-set(G)
        for blocks in groups:
            for i, B in enumerate(blocks):
                B.sort(key=b.__getitem__, reverse=True)
                assert (set(B) <= rest and B and
                        (mass(B) == c if i else mass(B)-b[B[0]] <= c))
                rest -= set(B)
                right += B
        groups = groups+[[[v]] for v in sorted(rest)]
        standard(G+right+sorted(rest))
        base += d
        for x, i in zip(accumulate(map(b.__getitem__, G)), G):
            if d+H[i]:
                mark(x, base+H[i])
        n = max([len(G)*(len(G)-1)//2]+[len(t)-1 for t in groups])
        left = mass(G)
        for blocks in groups:
            for h, B in enumerate(reversed(blocks)):
                front = sum(mass(T) for T in blocks[:len(blocks)-h-1])
                if d+h:
                    mark(left+front+mass(B), base+h*c)
                for j in range(h+1, n+1):
                    row(left+front, B, base+j*c)
            left += sum(map(mass, blocks))
        assert left == K
        done = 0
        for k, pivot in enumerate(G[1:], 1):
            seq = G[:]
            for j in reversed(range(k)):
                i = seq[j]
                assert H[i]-H[pivot] == b[pivot]
                H[i] = H[pivot]
                done += 1
                for pos, v in enumerate(seq):
                    if pos != j:
                        mark(mass(seq[:pos+1]), base+c*done+H[v])
                seq[j:j+2] = [pivot, i]
        for j in range(done+1, n+1):
            row(0, G, base+j*c)
        layers += n
        base += n*c
        standard(order)

    def change(B):
        if len(B) > 2:
            main_block(B, 0, [])
            totals['cambios C'] += 1

    def opposite(B):
        nonlocal layers, base
        for pos in range(2, len(B)):
            x, L = B[pos], B[:pos]
            rest = [i for i in Q if i != x and i not in L]
            standard([x]+L+rest)
            for u, v in inverse(b[x], c, [b[i] for i in L]):
                mark(u, base+v)
            layers += 1
            base += c
            row(mass(L)+b[x], rest, base)
            standard(order)
            totals['cambios inversos'] += 1

    # Rectas de al menos tres puntos antes de agregar A.
    weight = b[:]
    lines = free[:]
    for d in [rng.randrange(1, 2*c+1) for _ in range(2)]:
        weight.append(d)
        base += d
        row(0, order, base)
    for d, G, groups in pencils:
        center = len(weight)
        weight.append(d)
        lines.append([center]+G)
        main_block(G, d, groups)
        for blocks in groups:
            B = sum(blocks, [])
            if len(B) >= 2:
                lines.append([center]+B)
            if mass(B)-max(map(b.__getitem__, B)) > c:
                totals['grupos adicionales con rho mayor'] += 1
            for j, U in enumerate(blocks):
                change(U)
                for x in sum(blocks[:j], []):
                    change([x]+U)
                    opposite(U)
    for G in free:
        change(G)

    weight.extend([c]*layers+[c])
    assert base == sum(weight[len(b):-1])
    P = len(b)*(len(b)-1)//2
    assert layers <= P*((len(b)+1)*(2+P)+len(b)**2*(2+P+3*len(b)))
    profile = []
    for i, u in enumerate(order):
        h = base
        x = len(profile)+b[u]
        for j in reversed(order[i+1:]):
            h += b[j]
            mark(x, h)
        profile += [h]*b[u]
    n = sum(weight)
    # Cálculo por rectas. Las parejas se agregan por multiplicidad.
    occupied = set()
    for L in lines:
        pl = set(combinations(sorted(L), 2))
        assert not occupied & pl and len(set(L)) == len(L)
        assert sum(i >= len(b) for i in L) <= 1
        occupied |= pl
    lines.append(list(range(len(b), len(weight))))
    rhs = [0]*(n+1)
    rhs[0] = 1
    m = len(weight)
    T = (m-1)*(m-2)//2
    freq = Counter(weight)
    for u in freq:
        rhs[n-u] += freq[u]*(m-2)
        for v in freq:
            if u <= v:
                rhs[n-u-v] -= (freq[u]*freq[v] if u < v else freq[u]*(freq[u]-1)//2)
    for L in lines:
        sizes = Counter(weight[i] for i in L)
        rhs[n-sum(weight[i] for i in L)] -= 1
        T -= (len(L)-1)*(len(L)-2)//2
        for u in sizes:
            rhs[n-u] -= sizes[u]*(len(L)-2)
            for v in sizes:
                if u <= v:
                    rhs[n-u-v] += (sizes[u]*sizes[v] if u < v else sizes[u]*(sizes[u]-1)//2)
    rhs[n] = -T
    assert len(marks) == T

    # Serie por divisores mediante intervalos de exponentes.
    num = [0]*(n+1)
    limit = [-1]*(max(profile)+2)
    for x in range(K, 0, -1):
        for y in range(profile[x-1], 0, -1):
            limit[y] = max(limit[y], limit[y+1], n-1-x-y if (x, y) in marks else -1)
            assert limit[y] >= 0
            num[x+y-2] += 1
            num[x+y-1+limit[y]] -= 1
    for _ in range(2):
        num = [x-y for x, y in zip(num, [0]+num)]
    assert num == rhs
    totals['geometrías'] += 1
    totals['marcas'] += T
    totals['celdas'] += sum(profile)
    totals['masa máxima'] = max(totals['masa máxima'], n)


def cases():
    for c in range(2, 10):
        for i, j in product(range(1, 4), range(1, 4)):
            b = [rng.randint(1, c) for _ in range(3+i)]
            G = list(range(len(b)))
            groups = []
            for _ in range(j):
                cuts = []
                for t in range(rng.randint(2, 4)):
                    edges = [0]+sorted(rng.sample(range(1, c), rng.randint(0, min(c-1, 3))))+[c]
                    cuts.append(list(range(len(b), len(b)+len(edges)-1)))
                    b.extend(y-x for x, y in zip(edges, edges[1:]))
                groups.append(cuts)
            a = [G[0]]+[T[0][0] for T in groups]
            yield b, c, [(1+i*i, G, groups)], [a] if len(a) > 2 else []
    b = [3, 4]*6
    G = list(range(6))
    groups = [[[6, 7], [8, 9], [10, 11]]]
    yield b, 7, [(90, G, groups), (1, [0, 6], [[[2, 7]]])], []


if __name__ == '__main__':
    isolate()
    for data in cases():
        experiment(*data)
    for k, v in totals.items():
        print(k, v)
