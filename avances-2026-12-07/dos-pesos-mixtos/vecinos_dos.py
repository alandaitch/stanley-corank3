"""Vecinos a dos y tres unidades. Control directo de edades."""
from collections import Counter


def rect(x, y, k=0):
    return Counter(i+j+k for i in range(x) for j in range(y))


def hist(marks, lo, hi, a, b):
    return Counter(min(u+v for u, v in marks if u >= x and v >= y)-x-y
                   for x in range(lo, hi+1) for y in range(a+1, b+1))


def blocks(c):
    for D, a, y, H, last in [(c+3, c+2, c, 2*c-1, 0), (c+2, c, c+3, 2*c+1, 0),
                             (c+2, c+1, c, 2*c-1, -1)]:
        marks = [(a, y), (D, H), (D, 0), (D, H+c)]
        if y == c+3:
            marks.extend((D+c+3, j*c) for j in range(-1, 5))
        q = hist(marks, 1, D, 0, H)
        assert max(q) <= 2*c+1 and q[c+1] == 2*c+last
        assert q[c] == 2*c and all(q[i] == 2*(i+1) for i in range(c))
        assert hist(marks, 1, D, -c, 0) == rect(D, c)
        assert hist(marks, 1, D, H, H+c) == rect(D, c)
        yield D*(H+2*c)


def crosses(c, A):
    P, L = c+2, c+3
    for r, H, d, h, n, X, Y in [(2, c+4, c, 2, 2, 1, 2),
                                (c-1, 3*c-3, c-3, c-1, 3, -3, -5)]:
        marks = [(r, c), (P, H), (P+d, h), (P+L, h+d)]
        if n == 3:
            marks.append((c, 2*c-1))
        cols = [(1-A, 0, r, c), (1, P, 0, H), (P+1, P+L, h-c, h+d)]
        for _, x, a, b in cols:
            marks.extend([(x, a), (x, b+c)])
        left, q, right = [hist(marks, *col) for col in cols]
        assert left == rect(A, c-r, r)
        assert right == rect(L, c)+rect(L, d)
        assert max(q) <= 2*c+1
        if n == 2:
            assert q == rect(2, c)+rect(c, 2, c)+rect(c, c+2)+rect(2, 4, c)
        else:
            assert q == (rect(c-1, c)+rect(3, c-1, c-3)+rect(1, c)
                         +rect(c-1, c-1, 1)+rect(c, c-2, 2)+rect(2, 2*c-2))
        v = q+rect(P, d)
        v.subtract(rect(P, r))
        assert all(v[i] == n*(i+1) for i in range(c))
        assert (v[c], v[c+1]) == (n*c+X, n*c+Y)
        total = 0
        for x, xx, a, b in cols:
            assert hist(marks, x, xx, a-c, a) == rect(xx-x+1, c)
            assert hist(marks, x, xx, b, b+c) == rect(xx-x+1, c)
            total += (xx-x+1)*(b-a+2*c)
        yield total


if __name__ == '__main__':
    b0, b1 = [], []
    for c in range(6, 27):
        b0.extend(blocks(c))
        for A in (c+2, c+3, 2*c+1, 4*c):
            b1.extend(crosses(c, A))
    print('6 <= c <= 26')
    print('Reemplazos', len(b0), 'celdas con márgenes', sum(b0))
    print('Cruces', len(b1), 'celdas con márgenes', sum(b1))
