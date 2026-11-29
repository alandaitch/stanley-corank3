# Familia (c) según el texto de la nota, con parámetros fuera del cómputo del autor.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
random.seed(4)
def star_c(k1, k2, g):
    ap = [(0, 1), (-1, -1)] + [(i, 0) for i in range(1, k1 - 1)]
    b1 = list(range(len(ap)))
    h = k1 + k2 + 2
    b2 = [1]
    for s in range(1, k2 - 2):
        b2.append(len(ap)); ap.append((-1, -1 - h + s))
    b2.append(len(ap)); ap.append((0, -1 - h))
    b2.append(len(ap)); ap.append((-2, -2 - h))
    ap += [(k1 - 2 + i, k1 - 1 + 2 * i) for i in range(1, g + 1)]
    return ap, [b1, b2]
for k1, k2, g in [(3, 3, 0), (4, 5, 2), (7, 3, 1), (3, 7, 2), (7, 7, 3), (6, 6, 4)]:
    ap, bl = star_c(k1, k2, g)
    m = len(ap)
    V, E, c = celdas(ap)
    w = [random.randint(1, 2) for _ in range(m)]
    if sum(w) > 22: w = [1] * m
    print('F(c)', (k1, k2, g), 'm', m, 'criterio malos', criterio(m, bl, c)[:3], 'hilb', hilb_gamma(ap, w, V)[0] == h_dual(m, bl, w), flush=True)
