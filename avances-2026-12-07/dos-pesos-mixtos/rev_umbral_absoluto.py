"""Controles locales de Umbral absoluto. Ningún humano revisó este texto."""
from collections import Counter
from fractions import Fraction
from itertools import product

counts = Counter()


def order(ns, reverse):
    # Los parámetros se ordenan de nuevo en cada sentido físico, sin
    # presuponer qué posiciones permanecen al agregar una letra.
    rows = [(Fraction(2*a+1, 2*n), c) for c, n in enumerate(ns) for a in range(n)]
    return [c for _, c in sorted(rows, reverse=reverse)]


for ns in product(range(13), repeat=4):
    if sum(ns) > 12:
        continue
    for reverse in (False, True):
        new = order(ns, reverse)
        for p, m in enumerate(ns):
            if not m:
                continue
            old = order([n-int(i == p) for i, n in enumerate(ns)], reverse)
            for k, i in enumerate(new):
                x = Counter(new[:k])
                y = Counter(old[:k])
                if x != y:
                    assert i != p
                    assert x + Counter([i]) == y + Counter([p])
                    assert k > 0 and old[k-1] == i
                    counts['intercambios'] += 1
                counts['prefijos comparados'] += 1


def fill(n, j, D, S, P, r, v, V, units):
    # Distinguimos U de V. Las masas de los bloques que se pueden
    # colocar libremente están ya en units. La masa fija de medianos se
    # inserta completa en el hueco distinguido.
    target = D+S-r
    Z = min(target, 4*(n+1))
    jump = target-Z+P+r
    assert V <= Z
    gaps = []
    pending = list(units)
    free = 0
    for k in range(n+1):
        fraction = Fraction(k, n) if n else 1
        cap = (Z-V)*fraction+(jump-P-v)*int(k >= j)
        before = free
        while pending and free+pending[-1] <= cap:
            free += pending.pop()
        gaps.append(free-before+(P+v)*int(k == j))
    assert not pending and sum(gaps) == D+S+P-V
    for gs, special in ((gaps, j), (gaps[::-1], n-j)):
        total = 0
        for k, mass in enumerate(gs):
            total += mass
            u = Fraction(k, n) if n else 0
            exact = (Z-V)*u + jump*int(k >= special)
            assert abs(total-exact) <= max(units, default=1)+8
            counts['cortes de relleno'] += 1


for n in range(13):
    for j in range(n+1):
        for r in (0, 1, 7):
            S = 0 if r == 0 else 5*(r//2+1)
            P = 11*r
            for v in sorted({0, r//2, r}):
                for V in (0, n+1, 3*n+4):
                    for freeQ in (0, 1, 4*n, 200):
                        for marks in range(int(S > 0)+1):
                            D = V + freeQ + v + marks
                            units = [1]*freeQ + [5+int(i < marks) for i in range(S//5)]
                            fill(n, j, D, S, P, r, v, V, units)

for item in sorted(counts):
    print(item, counts[item])
