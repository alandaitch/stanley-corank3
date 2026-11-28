"""Enumera todas las secuencias de borrado que admiten una pila anidada."""
import itertools
import sys
from activity import CATALOG, line_table
from nested import classes_through, collinear, orders_ok


def all_sequences(m, lines, a):
    tab = line_table(m, lines)
    found = set()

    def rec(Q, prev, seq):
        for j in sorted(Q):
            cls = classes_through(Q, j, tab)
            if len(cls) < 2:
                continue
            ws = [sum(a[p] for p in c) for c in cls]
            allowed = None
            if prev is not None:
                allowed = set()
                for l in prev:
                    allowed.update(range(l - a[j], l + 1))
            seen = set()
            for od in orders_ok(ws, allowed):
                sums = []
                tot = 0
                for i in od[:-1]:
                    tot += ws[i]
                    sums.append(tot)
                key = tuple(sums)
                if key in seen:
                    continue
                seen.add(key)
                Q2 = Q - {j}
                if collinear(Q2, tab):
                    found.add(tuple(seq + [j]))
                else:
                    rec(Q2, set(sums), seq + [j])

    rec(frozenset(range(m)), None, [])
    return found


if __name__ == "__main__":
    name = sys.argv[1]
    a = [int(v) for v in sys.argv[2].split(",")]
    m, lines = CATALOG[name]
    f = all_sequences(m, lines, a)
    print(name, a, "secuencias validas:", len(f))
    for s in sorted(f):
        print("  ", s, "pesos", [a[j] for j in s])
