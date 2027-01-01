import sys
sys.path.insert(0, '.')
from barrido import factible
from collections import Counter
dmax = 1
tot = Counter()
for n in range(2, 9):
    for m in range(3, 11):
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, n * (m // 3) + 1):
                for H in range(0, m * (n // 2) + 1):
                    resto = n * m - 4 * C - 3 * V3 - 2 * H
                    if resto < 0:
                        break
                    for V in range(max(0, (resto - dmax + 1) // 2), resto // 2 + 1):
                        if factible(n, m, H, C, V, V3):
                            tot[(n, m)] += 1
for n in range(2, 9):
    print(n, sum(v for (a, b), v in tot.items() if a == n), [tot[(n, m)] for m in range(3, 11)])
