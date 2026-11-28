import sys
from activity import CATALOG, with_two_point_lines
from goodset import analyse

CATALOG["DPENCIL"] = with_two_point_lines(7, [(0, 1, 2, 3), (0, 4, 5, 6)])
CATALOG["GRID23"] = with_two_point_lines(8, [(0, 2, 3, 4), (0, 5, 6, 7), (1, 2, 5), (1, 3, 6), (1, 4, 7)])

def show(name, a):
    m, lines = CATALOG[name]
    G, FB, layouts, full, tab = analyse(m, lines, a)
    g = sorted(G(full))
    f = sorted(j for j in full if FB(full, j))
    deg = [sum(1 for H in lines if p in H) for p in range(m)]
    print(name, "a =", a, "| G =", g, "| F =", f, "| grados =", deg)

for name, a in [
    ("PENCIL5", [1] * 5), ("PENCIL5", [7, 5, 12, 8, 11]), ("PENCIL6", [1] * 6),
    ("NEAR5", [1] * 5), ("NEAR5B", [1] * 5), ("NEAR5B", [3, 1, 1, 1, 1]), ("NEAR5B", [1, 3, 1, 1, 2]),
    ("DPENCIL", [1] * 7), ("DPENCIL", [9, 1, 1, 1, 1, 1, 1]), ("DPENCIL", [1, 5, 1, 1, 4, 1, 1]),
    ("K4", [1] * 6), ("K4", [2, 1, 3, 5, 20, 1]), ("W3", [1] * 6), ("W3", [1, 2, 3, 4, 5, 6]),
    ("FANO", [1] * 7), ("FANO", [4, 4, 5, 2, 3, 3, 6]), ("NONFANO", [1] * 7), ("P7", [1] * 7),
    ("GRID23", [1] * 8), ("GRID23", [1, 1, 2, 3, 4, 5, 6, 7]), ("U35", [1] * 5), ("U35", [1, 2, 3, 4, 5]),
]:
    show(name, a)
