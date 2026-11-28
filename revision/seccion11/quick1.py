import sys
sys.dont_write_bytecode = True
from math import comb
from rev import *
from tests import labels_only, diag
# familias de un solo tamano: x rectas de A puntos, recta mayor de K puntos
fails = []
tot = 0
first = {}
for n in range(5, 81):
    for K in range(3, min(n - 1, 16) + 1):
        k = n - K
        area = comb(n, 2) - comb(K, 2)
        for A in range(3, K + 1):
            x = 1
            while is_admissible(n, K, [A] * x):
                tot += 1
                if not labels_only(n, K, [A] * x):
                    fails.append((n, K, A, x))
                    nlines = 1 + x + area - x * comb(A, 2)
                    first.setdefault((K, A), (n, x, nlines))
                x += 1
print("casos de un tamano:", tot, "| G no termina bien:", len(fails))
print("fallas con n minimo:", sorted(fails)[:12])
for (K, A), (n, x, nl) in sorted(first.items())[:40]:
    print("  K=%d A=%d: primera falla n=%d, x=%d rectas de %d puntos, rectas totales=%d (%s n)" % (K, A, n, x, A, nl, ">=" if nl >= n else "<"))
real_like = [(n, K, A, x) for (n, K, A, x) in fails if 1 + x + comb(n, 2) - comb(K, 2) - x * comb(A, 2) >= n]
print("fallas con al menos n rectas (compatibles con de Bruijn-Erdos):", len(real_like), sorted(real_like)[:15])
