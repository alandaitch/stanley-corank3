"""Las propiedades (P1) a (P5) de CONO.md, §3.5, al pie de la letra, contra las reglas propias (bloques_rev.valido).
Fuerza bruta sobre las 5^(km) cuadrículas: mismo conjunto de bloques."""
import itertools
import bloques_rev as b
Z, A, W, WA, WW = range(5)
NW = [0, 0, 1, 1, 2]      # cantidad de w en la celda


def informe(g, k, m):
    for i in range(m):
        for j in range(k):
            t = g[i][j]
            der = g[i][j + 1] if j + 1 < k else None
            ab = g[i + 1][j] if i + 1 < m else None
            if i == m - 1 and t not in (Z, W, WW):                      # (P1)
                return False
            if j == k - 1 and (t not in (Z, A, W) or (t == W and i != m - 1)):   # (P2)
                return False
            if t == A and ab != Z:                                      # (P3)
                return False
            if t == W and i != m - 1 and der != Z:
                return False
            if t == WA and not (ab == W or der == A):
                return False
            if t == WW and der != W:
                return False
            if ab is not None and NW[ab] < NW[t]:                       # (P4)
                return False
            if t == WA and der is not None and der not in (A, W, WA, WW):   # (P5)
                return False
    return True


for (k, m) in [(1, 2), (1, 4), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (2, 5), (5, 2)]:
    dif = 0
    tot = 0
    for cel in itertools.product(range(5), repeat=k * m):
        g = [cel[i * k:(i + 1) * k] for i in range(m)]
        x, y = informe(g, k, m), b.valido(g, k, m)
        tot += y
        dif += x != y
    print(f'k={k} m={m}: {tot} bloques válidos; diferencias entre las propiedades de la §3.5 y las reglas propias: {dif}', flush=True)
