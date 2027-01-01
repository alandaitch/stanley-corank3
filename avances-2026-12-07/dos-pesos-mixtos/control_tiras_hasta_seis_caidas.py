"""Control entero del certificado de TSCX1. Python 3.10 o posterior."""
from collections import defaultdict, Counter
from itertools import combinations
from math import gcd
from pathlib import Path


def det(L):
    if not L:
        return 1
    return sum((-1)**i*n*det(tuple(row[:i]+row[i+1:] for row in L[1:]))
               for i, n in enumerate(L[0]) if n)


def verify(b, u, g, rows):
    a, B, width = min(3, u), b+1, u+b
    h = len(rows)
    assert h >= 3 and h % 3 == 0
    offset = list(reversed(range(u)))+list(reversed(range(b)))
    start = [i+2 for i in offset]
    q = [0]*(B+1)
    above = start
    for y in reversed(range(h)):
        assert 0 <= rows[y] < 2**width
        row = [0]*width+[g+1-y % 3]
        for x in reversed(range(width)):
            t = 0 if rows[y] >> x & 1 else min(above[x], row[x+1])+1
            assert 0 <= t <= B
            row[x] = t
            q[t] += 1
        above = row[:-1]
    assert above == start
    for p in offset:
        for j in range(3):
            q[p+j] -= h//3
    assert sum(q) == 0
    assert all(q[j] == (j+1)*q[0] for j in range(a))
    return tuple([q[0]]+q[a:B])


def certify(V):
    d = len(V[0])
    assert gcd(*(det(T) for T in combinations(V, d))) == 1
    for T in combinations(V, d-1):
        values = [det(T+(r,)) for r in V]
        assert not any(values) or min(values) < 0 < max(values)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones")
    data = defaultdict(list)
    stats = Counter()
    for line in Path(__file__).with_name('piezas_tiras_hasta_seis_caidas.txt').read_text().splitlines():
        h, i, j, *masks = line.split()
        b, u, g = int(h), int(i), int(j)
        vector = verify(b, u, g, [int(t, 16) for t in masks])
        data[b, u, g].append(vector)
        stats['períodos'] += 1
        stats['celdas'] += len(masks)*(u+b)
    assert set(data) == {(b, u, g) for b in (4, 5) for u in range(1, b+1)
                         for g in range(max(4, u), b+1)}
    for key, vectors in sorted(data.items()):
        certify(vectors)
        print('b u g dimensión cantidad', *key, len(vectors[0]), len(vectors))
    print(dict(stats))


if __name__ == '__main__':
    main()
