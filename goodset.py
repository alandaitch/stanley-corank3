"""Calcula G(Q): puntos j tales que TODO orden pi en j se extiende a una pila.

Definicion recursiva: j esta en G(Q) si Q-j es colineal, o si para todo orden pi
existe j' en G(Q-j) con un orden pi' anidado en pi.
Tambien calcula F(Q): puntos j con ALGUN orden que inicia una pila.
"""
import itertools
import random
import sys
from functools import lru_cache
from activity import CATALOG, line_table
from forced import random_linear_space
from nested import classes_through, collinear, orders_ok


def analyse(m, lines, a):
    tab = line_table(m, lines)

    def breaks(ws, od):
        s, t = [], 0
        for i in od[:-1]:
            t += ws[i]
            s.append(t)
        return tuple(s)

    @lru_cache(maxsize=None)
    def layouts(Q, j):
        """Conjuntos de cortes distintos en j."""
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            return None
        ws = [sum(a[p] for p in c) for c in cls]
        return frozenset(breaks(ws, od) for od in itertools.permutations(range(len(ws))))

    def nested(B, Bp, alpha):
        return all(any(bp <= b <= bp + alpha for b in B) for bp in Bp)

    @lru_cache(maxsize=None)
    def G(Q):
        """Puntos universales: todo orden se extiende."""
        out = set()
        for j in Q:
            lay = layouts(Q, j)
            if lay is None:
                continue
            Q2 = Q - {j}
            if collinear(Q2, tab):
                out.add(j)
                continue
            g2 = G(Q2)
            ok = True
            for B in lay:
                if not any(nested(B, Bp, a[jp]) for jp in g2 for Bp in layouts(Q2, jp)):
                    ok = False
                    break
            if ok:
                out.add(j)
        return frozenset(out)

    @lru_cache(maxsize=None)
    def FB(Q, j):
        """Cortes B en j que inician alguna pila."""
        lay = layouts(Q, j)
        if lay is None:
            return frozenset()
        Q2 = Q - {j}
        if collinear(Q2, tab):
            return lay
        good = set()
        for B in lay:
            if any(nested(B, Bp, a[jp]) for jp in Q2 for Bp in FB(Q2, jp)):
                good.add(B)
        return frozenset(good)

    full = frozenset(range(m))
    return G, FB, layouts, full, tab


if __name__ == "__main__":
    mmax = int(sys.argv[1])
    amax = int(sys.argv[2])
    trials = int(sys.argv[3])
    seed = int(sys.argv[4])
    rng = random.Random(seed)
    emptyG = 0
    shown = 0
    for tr in range(trials):
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(2, 30), maxsize=rng.randint(3, 5))
        a = [rng.randint(1, amax) for _ in range(m)]
        G, FB, layouts, full, tab = analyse(m, lines, a)
        g = G(full)
        f = {j for j in full if FB(full, j)}
        if not g:
            emptyG += 1
            if shown < 6:
                shown += 1
                print("G vacio:", m, [H for H in lines if len(H) > 2], a, "F =", sorted(f))
    print("mmax", mmax, "amax", amax, "pruebas", trials, "G vacio:", emptyG)
