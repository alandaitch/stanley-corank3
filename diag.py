"""Diagnostico: muestra clases y pesos por punto, y las secuencias validas mas cortas."""
import sys
from activity import with_two_point_lines, line_table
from nested import classes_through
from nested_all import all_sequences


def diag(m, big, a, maxshow=12):
    m, lines = with_two_point_lines(m, big)
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    print("rectas largas:", big, "a =", a)
    for j in range(m):
        cls = classes_through(Q, j, tab)
        ws = sorted((sum(a[p] for p in c) for c in cls), reverse=True)
        e2 = (sum(ws) ** 2 - sum(w * w for w in ws)) // 2
        print("  punto", j, "peso", a[j], "clases", ws, "area", e2)
    f = all_sequences(m, lines, a)
    firsts = {}
    for s in f:
        firsts.setdefault(s[0], set()).add(s[1] if len(s) > 1 else None)
    for j in sorted(firsts):
        print("  empieza en", j, "-> segundos:", sorted(x for x in firsts[j] if x is not None))


if __name__ == "__main__":
    diag(8, [(0, 3, 7), (2, 3, 5), (0, 1, 5), (0, 2, 6), (1, 6, 7), (1, 3, 4)], [3, 4, 4, 3, 3, 2, 2, 4])
    diag(7, [(0, 5, 6), (1, 2, 3, 6), (0, 1, 4)], [1, 1, 2, 3, 3, 1, 2])
