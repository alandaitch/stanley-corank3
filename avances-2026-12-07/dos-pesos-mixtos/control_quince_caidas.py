"""Verificación directa del certificado de Quince caídas. Solo biblioteca estándar."""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path


def det(rows):
    a = [list(map(Fraction, row)) for row in rows]
    d = Fraction(1)
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            d *= -1
        d *= a[j][j]
        for i in range(j + 1, len(a)):
            factor = a[i][j] / a[j][j]
            a[i] = [x - factor * y for x, y in zip(a[i], a[j])]
    assert d.denominator == 1
    return int(d)


def banda(c, g, t, masks):
    """La fila de abajo es y=0 y la columna izquierda es x=0."""
    H, W, B = len(masks), g + t, c + t - 2
    assert H and H % c == 0
    assert all(0 <= m < (1 << W) and m % (1 << (c - 1)) == 0 for m in masks)
    marks = [(x, y) for y, m in enumerate(masks) for x in range(W) if m >> x & 1]
    triangles = set()
    for x, y in marks:
        for i in range(c):
            for j in range(c - i):
                u = x - i, y - j
                assert min(u) >= 0 and u not in triangles
                triangles.add(u)
    # La primera capa ordinaria superior basta para todas las celdas.
    marks.extend([(g - 1, H + c - 1), (W - 1, H + c - 1)])
    q = Counter()
    for y in range(H):
        for x in range(W):
            age = min(i - x + j - y for i, j in marks if i >= x and j >= y)
            assert 0 <= age <= B
            if y == 0:
                assert age == c - 1 + (g - 1 - x if x < g else W - 1 - x)
            q[age] += 1
    assert all(q[j] == (j + 1) * q[0] for j in range(c))
    for p in (g, t):
        for x in range(p):
            for y in range(c):
                q[x + y] -= H // c
    assert sum(q.values()) == 0
    assert all(q[j] == (j + 1) * q[0] for j in range(c))
    return [q[0], *[q[j] for j in range(c, B)]]


def verificar():
    vectors, cells = defaultdict(list), Counter()
    ruta = Path(__file__).with_name("bandas_quince_caidas.txt")
    for line in ruta.read_text().splitlines():
        cols = line.split()
        c, g, t, v = map(int, cols[:4])
        masks = [int(m, 16) for m in cols[4:]]
        assert not v
        vectors[c, g, t].append(banda(c, g, t, masks))
        cells[c, g, t] += len(masks) * (g + t)
    assert set(vectors) == {(6, 8, 11), (6, 11, 11), (7, 9, 10), (7, 10, 10)}
    for key, V in sorted(vectors.items()):
        t = key[-1]
        assert len(V) == t and all(len(v) == t - 1 for v in V)
        u = [(-1)**j * det(V[:j] + V[j + 1:]) for j in range(t)]
        assert min(u) > 0 or max(u) < 0
        w = [abs(a) // gcd(*u) for a in u]
        assert all(sum(i * j for i, j in zip(w, col)) == 0 for col in zip(*V))
        print(*key, "bandas", t, "rango", t - 1, "celdas", cells[key], "relación", *w)
    print("Total", sum(map(len, vectors.values())), "bandas", sum(cells.values()), "celdas")
    # Verificación de las alternativas para las ternas de grandes en CATOZ1.
    previo, nuevo = 0, 0
    for c, limite, exc in [(6, 10, 8), (7, 9, 9), (8, 9, None)]:
        for p in combinations_with_replacement(range(c + 1, 18 - c), 3):
            x, y, z = p
            if y <= limite and (x != y or y != exc or z <= limite):
                previo += 1
            else:
                assert (c, y, z) in vectors
                nuevo += 1
    print("Ternas previas", previo, "nuevas", nuevo, "total", previo + nuevo)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    verificar()
