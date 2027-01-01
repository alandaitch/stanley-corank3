"""Auditoría de las particiones de cuatro. Python 3.10 o posterior, sin opciones de optimización."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("Se necesitan las aserciones de Python")
if len(argv) != 3:
    raise SystemExit("Uso   python3 -B control.py marks.txt formas.txt")


def add(w, v):
    return tuple(x + z for x, z in zip(w, v, strict=True))


def size(w):
    mass = sum(i * c for i, c in enumerate(w, 1))
    assert mass % 3 == 0
    return mass // 3


def pairs(w):
    s, p, t, b = w
    y = size(w)
    return y * (y + 3) // 2 - p - 3*t - 6*b


@dataclass
class Block:
    w: tuple
    h: tuple
    widths: list
    r: int
    dots: set

    @property
    def y(self):
        return size(self.w)


def read(name, triple):
    for row in Path(name).read_text(encoding="utf-8").splitlines():
        fields = row.split()
        k = 5 if triple else 9
        args = list(map(int, fields[:k]))
        assert min(args) >= 0
        if triple:
            t, f, a, b, r = args
            w, h = (0, 0, t, 3*f), (0, 0, a, b)
            widths = [6]*a + [8]*b
        else:
            y, *rest = args
            w, h = tuple(rest[:4]), tuple(rest[4:])
            assert y == size(w)
            widths = [2*j for j in range(4, 0, -1) for _ in range(h[j-1])]
            r = 0
        y = size(w)
        assert y > 0 and sum(widths) == 2*y and 3*r <= pairs(w)
        assert all(x <= z for x, z in zip(h, w))
        assert widths[0] >= min(6, 2*y)
        dots = {tuple(map(int, c.split(","))) for c in fields[k:]}
        assert len(dots) == len(fields) - k
        yield Block(w, h, widths, r, dots)


def audit(w, r, widths, dots, single=None, d=0):
    """Altura máxima en cada columna de la unión de cajas de divisores."""
    y = size(w)
    n = 7 + 2*y + 2*d
    height = [0]
    left = n - 1
    for length in widths:
        left -= length
        height.extend([left]*length)
    assert left == 6+2*d
    a = [[-1]*(height[1]+2) for _ in range(2*y+2)]
    for i, j in dots:
        assert 1 <= i <= 2*y and 1 <= j <= height[i]
        a[i][j] = n-1-i-j
        assert a[i][j] >= 0
    delta = [0]*(n-1)
    ages = Counter()
    for i in range(2*y, 0, -1):
        col, right = a[i], a[i+1]
        for j in range(height[i], 0, -1):
            top = col[j] = max(col[j], right[j], col[j+1])
            assert top >= 0
            lo = i+j-2
            delta[lo] += 1
            delta[lo+top+1] -= 1
            if single:
                age = n-1-i-j-top
                ages[age] += 1
                if i == 2*y and j <= 6-2*y:
                    assert age <= 1
    s, p, t, b = w
    m = pairs(w)+d*y-3*r
    assert m >= 0
    lines = {3:s, 4:m, 5:p, 6:r, 7:t, 9:b}
    lines[7+2*d] = lines.get(7+2*d, 0)+1
    count = [0]*(n-2)
    count[0] = 1
    for mass, multiplicity in lines.items():
        if multiplicity:
            assert mass <= n
            count[n-mass] -= multiplicity
    # Integración discreta en el rango de grados del vector h.
    for _ in range(3):
        for i in range(1, len(count)):
            count[i] += count[i-1]
    total = 0
    for degree, expected in enumerate(count):
        total += delta[degree]
        assert total == expected, (w, r, degree, expected, total)
    assert total == -delta[-1] == len(dots)
    if single:
        hist = Counter()
        def use(k, coeff):
            for i, v in enumerate(coeff):
                hist[i] += k*v
        use(m, [1, 2, 1])
        use(r, [2, 4, 3, 2, 1])
        for i, (u, v) in enumerate(zip(w, single.h), 1):
            use(u-v, [i, *range(2*i-1, 0, -1)])
        assert ages == hist, (w, ages, hist)
    return n-2


def exclusions(u, v):
    if u == 3:
        return [(1, j) for j in range(1, v)] + [(2, v-1)]
    if v == 3:
        return [(j, i) for i, j in exclusions(v, u)]
    assert min(u, v) >= 7
    return [(i, j) for i in range(1, u) for j in range(1, v) if (i+j)%2 == 0]


def join(a, b, r=0, deleted=()):
    u, v = a.y, b.y
    dots = {(x, z+2*v) for x, z in a.dots}
    dots.update((x+2*u, z) for x, z in b.dots)
    dots.update((2*i, 2*j) for i in range(1, u+1)
                for j in range(1, v+1) if (i, j) not in deleted)
    assert r == a.r + b.r + len(deleted)
    return audit(add(a.w, b.w), r, a.widths+b.widths, dots)


def test_a(a):
    groups = defaultdict(dict)
    for item in a:
        assert item.r not in groups[item.w]
        groups[item.w][item.r] = item
    assert {(w[2], w[3]//3) for w in groups} == {
        (0, 2), (0, 3), (3, 0), (3, 1), (4, 2), (4, 3), (8, 1), (8, 2)}
    for w, options in groups.items():
        assert set(options) == set(range(pairs(w)//3+1))
    count = coeff = 0
    for (w, sa), (v, sb) in product(groups.items(), repeat=2):
        u1, u2 = size(w), size(v)
        drop = exclusions(u1, u2)
        removed = set(drop)
        assert len(removed) == len(drop)
        for x, z in removed:
            assert 1 <= x < u1 and 1 <= z < u2
            assert (x+1, z) not in removed or (x, z+1) not in removed
        assert 3*len(drop) >= u1*u2 + (4 if min(u1, u2) >= 7 else 0)
        for q in range(pairs(add(w, v))//3+1):
            k = min(q, len(drop))
            i = min(q-k, max(sa))
            j = q-k-i
            coeff += join(sa[i], sb[j], q, set(drop[:k]))
            count += 1
    print("A   pares ordenados con todos los q", count, "coeficientes", coeff)


def test_b(b):
    assert len({item.w for item in b}) == len(b) == 98
    count = coeff = 0
    for a, c in product(b, repeat=2):
        if a.y <= c.y:
            coeff += join(a, c)
            count += 1
    print("B   pares ordenados con tamaños no decrecientes", count, "coeficientes", coeff)


def code(w):
    # s queda determinado por y. No hay acarreo entre p, t, b.
    s, p, t, b = w
    assert min(w) >= 0 and p < 58 and t < 39 and b < 29
    return p+58*(t+39*b)


def partitions(y):
    for b in range(y//4+1):
        for t in range((y-4*b)//3+1):
            m = y-4*b-3*t
            for p in range(m//2+1):
                yield (m-2*p, p, t, b)


def sweep(b):
    reach = [1]
    n_all = n_ok = 0
    print("y   particiones   sumas distintas   sumas con N no negativo   faltantes")
    for y in range(1, 39):
        base = [code(w) for w in partitions(y)]
        mask = 1
        for _ in range(3):
            nxt = 0
            for shift in base:
                nxt |= mask << shift
            mask = nxt
        n_all += mask.bit_count()
        if y < 6:
            for w in partitions(3*y):
                if pairs(w) < 0:
                    mask &= ~(1 << code(w))
        n_ok += mask.bit_count()
        ans = 0
        for item in b:
            if item.y <= y:
                ans |= reach[y-item.y] << code(item.w)
        reach.append(ans)
        diff = mask & ~ans
        print(y, len(base), nxt.bit_count(), mask.bit_count(), diff.bit_count())
        assert diff == 0
    print("B   sumas distintas", n_all, "admisibles", n_ok, "faltantes", 0)


if __name__ == "__main__":
    aa = list(read(argv[1], True))
    bb = list(read(argv[2], False))
    for tag, blocks in [("A", aa), ("B", bb)]:
        checked = sum(audit(item.w, item.r, item.widths, item.dots, item) for item in blocks)
        print(tag, "  certificados", len(blocks), "coeficientes", checked)
    sweep(bb)
    test_a(aa)
    test_b(bb)
    print("Todas las verificaciones pasaron.")
