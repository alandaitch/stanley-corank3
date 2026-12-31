"""Contrastes auxiliares de la exploración del salto de dos."""
from collections import Counter


def R(a, b, s=0):
    return Counter(i+j+s for i in range(a) for j in range(b))


def coeff(V, c):
    n = V[0]
    assert all(V[i] == (i+1)*n for i in range(c))
    assert max(V) <= 2*c+2
    return V[c]-c*n, V[c+1]-c*n, sum((-1)**i*j for i, j in V.items())


def hist(m, x0, x1, y0, y1):
    return Counter(min(u+v for u, v in m if u >= x and v >= y)-x-y
                   for x in range(x0, x1+1) for y in range(y0+1, y1+1))


def check(c):
    P, L, A = c+2, c+4, 3*c+1
    for D, a, y, H, x, k in [(L, c+2, c, 2*c-2, 0, 0), (P, c, c+3, 2*c+1, 0, 0),
                              (P, c+1, c, 2*c-1, 0, -1), (P, c, c, 2*c-2, -1, -2)]:
        m = [(a, y), (D, H)]
        assert coeff(hist(m, 1, D, 0, H), c) == (x, k, 0)
    assert coeff(R(P, P), c) == (1, 2, 0)
    for r, H, d, h, x, k, e in [(3, c+6, c, 3, 1, 2, 2), (3, c+5, c-5, 5, -1, -2, -2),
                                (c-1, 3*c-3, c-3, c-1, -3, -5, -2)]:
        m = [(r, c), (P, H), (P+d, h), (P+L, h+d)]
        if r != 3:
            m.append((c, 2*c-1))
        cols = [(1-A, 0, r, c), (1, P, 0, H), (P+1, P+L, h-c, h+d)]
        for _, j, y, z in cols:
            m.extend([(j, y), (j, z+c)])
        for i, j, y, z in cols:
            assert hist(m, i, j, y-c, y) == R(j-i+1, c)
            assert hist(m, i, j, z, z+c) == R(j-i+1, c)
        left, Q, right = [hist(m, *col) for col in cols]
        assert left == R(A, c-r, r)
        assert right == R(L, c)+R(L, d)
        if r == 3:
            assert Q == R(3, c)+R(P-3, h, d)+R(P-3, H-h)+R(3, H-c, P-3)
        V = Q+R(P, d)
        V.subtract(R(P, r))
        assert coeff(V, c) == (x, k, e)


for c in range(10, 42, 2):
    check(c)
print('16 módulos pares de 10 a 40, 80 reemplazos, 48 cruces')
m = [(16, 0), (15, 5), (12, 10), (10, 7), (7, 3)]
q = Counter(min(i-x+(j-y) % 11 for i, j in m if i >= x)
            for x in range(1, 17) for y in range(11))
assert coeff(q, 5) == (-1, -2, 6)
print('Módulo cinco, período de altura 11, Q(-1) = 6, Q_0 = 5')
