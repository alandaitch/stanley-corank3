"""Reglas de borrado para pilas por dominancia: finura geometrica primero, peso como desempate."""
import random
import sys
from activity import line_table
from canon2 import instance
from domstack import search_dom, relabel
from nested import classes_through


def make_filter(m, lines, keyf):
    tab = line_table(m, lines)

    def flt(trace, j, Q):
        best = None
        for p in Q:
            cls = classes_through(Q, p, tab)
            if len(cls) < 2:
                continue
            k = keyf(sorted((len(c) for c in cls), reverse=True), p)
            if best is None or k < best[0]:
                best = (k, p)
        return j == best[1]

    return flt


KEYS = {
    "grado,peso": lambda sz, p: (-len(sz), p),
    "nlargas,peso": lambda sz, p: (sum(1 for s in sz if s >= 2), p),
    "lex,peso": lambda sz, p: (tuple(sz), p),
    "area,peso": lambda sz, p: (sum(s * (s - 1) for s in sz), p),
    "peso": lambda sz, p: (p,),
    "max,peso": lambda sz, p: (sz[0], p),
    "segunda,peso": lambda sz, p: (sz[1], p),
    "segunda,max,peso": lambda sz, p: (sz[1], sz[0], p),
}

if __name__ == "__main__":
    mmax, trials, seed = (int(v) for v in sys.argv[1:4])
    kind = sys.argv[4] if len(sys.argv) > 4 else "rand"
    rng = random.Random(seed)
    inst = []
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        sigma = list(range(m))
        rng.shuffle(sigma)
        inst.append(relabel(m, lines, sigma))
    for name, kf in KEYS.items():
        bad = 0
        ex = None
        for (m, lines) in inst:
            try:
                r = search_dom(m, lines, seqfilter=make_filter(m, lines, kf), limit=3 * 10**5)
            except TimeoutError:
                r = "lim"
            if r is None:
                bad += 1
                if ex is None:
                    ex = [H for H in lines if len(H) > 2]
        print(name, "fallas", bad, "de", trials, "ejemplo:", ex)
