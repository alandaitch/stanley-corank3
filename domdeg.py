"""Pilas por dominancia donde cada punto borrado tiene grado maximo en el conjunto actual."""
import random
import sys
from activity import line_table
from canon2 import instance
from domstack import search_dom, relabel
from nested import classes_through


def maxdeg_filter(m, lines, slack=0):
    tab = line_table(m, lines)
    cache = {}

    def flt(trace, j, Q):
        if Q not in cache:
            deg = {p: len(classes_through(Q, p, tab)) for p in Q}
            dm = max(deg.values())
            cache[Q] = {p for p in Q if deg[p] >= dm - slack}
        return j in cache[Q]

    return flt


if __name__ == "__main__":
    mmax, trials, seed = (int(v) for v in sys.argv[1:4])
    kind = sys.argv[4] if len(sys.argv) > 4 else "rand"
    rng = random.Random(seed)
    bad = lim = 0
    ex = None
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        sigma = list(range(m))
        rng.shuffle(sigma)
        m, lines = relabel(m, lines, sigma)
        try:
            r = search_dom(m, lines, seqfilter=maxdeg_filter(m, lines), limit=5 * 10**5)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            if ex is None:
                ex = [H for H in lines if len(H) > 2]
    print(kind, "mmax", mmax, "pruebas", trials, "fallas", bad, "limite", lim, "ejemplo:", ex)
