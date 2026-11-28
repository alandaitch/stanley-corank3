"""Rectas de hasta 3 puntos con pesos: prueba ordenes canonicos de clases con borrado por peso.
Uso: python3 canon3w.py pruebas semilla
"""
import bisect
import random
import sys
from activity import line_table, CATALOG
from forced import random_linear_space
from nested import collinear

KEYS = {
    "max desc": lambda c, a: (-max(a[p] for p in c), -sum(a[p] for p in c)),
    "max asc": lambda c, a: (max(a[p] for p in c), sum(a[p] for p in c)),
    "min desc": lambda c, a: (-min(a[p] for p in c), -sum(a[p] for p in c)),
    "min asc": lambda c, a: (min(a[p] for p in c), sum(a[p] for p in c)),
    "suma desc": lambda c, a: -sum(a[p] for p in c),
    "suma asc": lambda c, a: sum(a[p] for p in c),
}


def canon_ok(m, lines, a, key, alternate):
    tab = line_table(m, lines)
    order = sorted(range(m), key=lambda p: (-a[p], p))
    Q = set(range(m))
    prev = None
    for s, j in enumerate(order):
        g = {}
        for p in Q:
            if p != j:
                g.setdefault(tab[j][p], []).append(p)
        cls = sorted(g.values(), key=lambda c: KEYS[key](c, a))
        if alternate and s % 2:
            cls.reverse()
        cuts, tot = [], 0
        for c in cls[:-1]:
            tot += sum(a[p] for p in c)
            cuts.append(tot)
        if prev is not None:
            for lp in cuts:
                k = bisect.bisect_left(prev, lp)
                if k == len(prev) or prev[k] > lp + a[j]:
                    return False
        prev = cuts
        Q.discard(j)
        if collinear(Q, tab):
            return True
    return False


if __name__ == "__main__":
    trials = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    inst = []
    while len(inst) < trials:
        m = rng.randint(6, 13)
        m, lines = random_linear_space(m, rng, tries=rng.randint(10, 120), maxsize=3)
        if len(lines) > 1:
            inst.append((m, lines, [rng.randint(1, rng.choice([3, 30, 300])) for _ in range(m)]))
    for name in ("FANO", "AG23"):
        m, lines = CATALOG[name]
        for _ in range(200):
            inst.append((m, lines, [rng.randint(1, rng.choice([3, 30, 300])) for _ in range(m)]))
    for key in KEYS:
        for alt in (False, True):
            bad = sum(1 for m, lines, a in inst if not canon_ok(m, lines, a, key, alt))
            print("clave", key, "| alternado:", alt, "| fallas:", bad, "de", len(inst))
