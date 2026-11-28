"""Dibuja la capa superior de una pila: una fila por punto borrado. F = lleno, . = hueco."""
import sys
from activity import CATALOG
from nested import search
from pgplanes import pg2, ag2


def rows(trace, a):
    out = []
    for j, cls in trace:
        s = ""
        for i, c in enumerate(cls):
            w = sum(a[p] for p in c)
            s += "F" * (w - 1) + ("." if i < len(cls) - 1 else "")
        out.append((j, s))
    return out


def show(m, lines, a, limit=10**6):
    tr = search(m, lines, a, limit=limit)
    for j, s in rows(tr, a):
        print("%3d %s" % (j, s))


if __name__ == "__main__":
    kind = sys.argv[1]
    if kind == "pg3":
        m, lines = pg2(3)
    elif kind == "ag3":
        m, lines = ag2(3)
    elif kind == "ag5":
        m, lines = ag2(5)
    else:
        m, lines = CATALOG[kind]
    show(m, lines, [1] * m)
