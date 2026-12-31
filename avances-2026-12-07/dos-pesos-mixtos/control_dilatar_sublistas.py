"""Control auxiliar de DILS1 en las bandas locales del certificado QCC1."""
from collections import Counter
from itertools import combinations
from pathlib import Path


def perfil(c, g, t, masks):
    B = c + t - 2
    q = Counter()
    a = [c - 1 + k for d in (g, t) for k in reversed(range(d))]
    p = a + [B + 1]
    for m in reversed(masks):
        for x in range(g + t - 1, -1, -1):
            p[x] = 0 if m >> x & 1 else 1 + min(p[x], p[x+1])
            q[p[x]] += 1
    assert p[:-1] == a and max(q) <= B
    assert all(q[i] == (i + 1) * q[0] for i in range(c))
    return q


def verificar():
    total = count = 0
    for line in Path(__file__).with_name("bandas_quince_caidas.txt").read_text().splitlines():
        fields = line.split()
        c, g, t, v = map(int, fields[:4])
        masks = [int(m, 16) for m in fields[4:]]
        q = perfil(c, g, t, masks)
        for D in (2, 3, 5):
            ms = []
            for m in masks:
                ms.extend([0] * (D - 1))
                ms.append(sum(1 << ((x + 1)*D - 1) for x in range(g+t) if m >> x & 1))
            actual = perfil(c*D, g*D, t*D, ms)
            expected = Counter()
            for i, val in q.items():
                for x in range(D):
                    for y in range(D):
                        expected[i*D+x+y] += val
            assert actual == expected
            total += sum(actual.values())
            count += 1
    print("Bandas dilatadas", count, "celdas", total)
    for D in range(1, 101):
        for a in ((6, 7, 11), (6, 6, 11)):
            c = 5 * D
            p = tuple(i * D for i in a)
            assert all(sum(s) % c for k in (1,2,3) for s in combinations(p,k))
            L = c + sum(p) % c
            M = (sum(p) - L) // c
            assert L % D == 0 and c <= L < 2*c <= max(p)
            assert M >= max(p)//c + 1 >= 3
    print("Ejemplos sin suma parcial divisible", 200)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    verificar()
