"""Prueba hipotesis sobre la secuencia de borrado en pilas por dominancia."""
import random
import sys
from canon2 import instance
from domstack import search_dom, relabel


def f_desc(trace, j, Q):
    return j == min(Q)  # siempre el mas pesado


def f_first_desc(trace, j, Q):
    return len(trace) == 0 or j == min(Q)


def f_asc(trace, j, Q):
    return j == max(Q)


def f_first_asc(trace, j, Q):
    return len(trace) == 0 or j == max(Q)


def f_two_desc(trace, j, Q):
    return len(trace) <= 1 or j == min(Q)


HYP = {"desc": f_desc, "x+desc": f_first_desc, "asc": f_asc, "x+asc": f_first_asc, "xy+desc": f_two_desc}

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
    for name, f in HYP.items():
        bad = 0
        ex = None
        for (m, lines) in inst:
            try:
                r = search_dom(m, lines, seqfilter=f, limit=3 * 10**5)
            except TimeoutError:
                r = "lim"
            if r is None:
                bad += 1
                if ex is None:
                    ex = [H for H in lines if len(H) > 2]
        print(name, "fallas", bad, "de", trials, "ejemplo:", ex)
