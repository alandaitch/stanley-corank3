"""Relacion local j => j': para todo orden pi en j existe pi' en j' anidado."""
import itertools
import random
import sys
from activity import line_table
from forced import random_linear_space
from nested import classes_through, collinear


def breaks_all(ws):
    out = set()
    for od in itertools.permutations(range(len(ws))):
        s, t = [], 0
        for i in od[:-1]:
            t += ws[i]
            s.append(t)
        out.add(tuple(s))
    return out


def local_next(Q, j, a, tab):
    """Devuelve N(j) = {j' : todo pi en j admite pi' anidado en j'}."""
    cls = classes_through(Q, j, tab)
    lay = breaks_all([sum(a[p] for p in c) for c in cls])
    Q2 = Q - {j}
    res = set()
    for jp in Q2:
        cls2 = classes_through(Q2, jp, tab)
        if len(cls2) < 2:
            continue
        lay2 = breaks_all([sum(a[p] for p in c) for c in cls2])
        al = a[jp]
        if all(any(all(any(bp <= b <= bp + al for b in B) for bp in Bp) for Bp in lay2) for B in lay):
            res.add(jp)
    return res


if __name__ == "__main__":
    mmax = int(sys.argv[1])
    amax = int(sys.argv[2])
    trials = int(sys.argv[3])
    seed = int(sys.argv[4])
    rng = random.Random(seed)
    tot = empty = heavy_bad = 0
    shown = 0
    for tr in range(trials):
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(2, 30), maxsize=rng.randint(3, 5))
        a = [rng.randint(1, amax) for _ in range(m)]
        tab = line_table(m, lines)
        Q = frozenset(range(m))
        for j in Q:
            Q2 = Q - {j}
            if collinear(Q2, tab):
                continue
            tot += 1
            N = local_next(Q, j, a, tab)
            if not N:
                empty += 1
                continue
            hv = max(a[p] for p in Q2)
            if not any(a[p] == hv for p in N):
                heavy_bad += 1
                if shown < 8:
                    shown += 1
                    print("pesado no sirve:", [H for H in lines if len(H) > 2], "a =", a, "j =", j, "N =", sorted(N))
    print("casos", tot, "N vacio", empty, "pesado fuera de N", heavy_bad)
