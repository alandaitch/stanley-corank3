"""Pilas canonicas con pesos: regla de borrado por peso y orden de clases por una clave."""
import random
import sys
from activity import line_table
from canon2 import instance
from nested import classes_through, collinear

KEYS = {
    "maxdesc": lambda c, a: -max(a[p] for p in c),
    "maxasc": lambda c, a: max(a[p] for p in c),
    "mindesc": lambda c, a: -min(a[p] for p in c),
    "minasc": lambda c, a: min(a[p] for p in c),
    "totdesc": lambda c, a: -sum(a[p] for p in c),
    "totasc": lambda c, a: sum(a[p] for p in c),
}


def canon_stack(m, lines, a, delrule, key):
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    prev = None
    kf = KEYS[key]
    while True:
        if delrule == "heavy":
            j = max(Q, key=lambda p: (a[p], p))
        else:
            j = min(Q, key=lambda p: (a[p], p))
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            return False
        cls.sort(key=lambda c: (kf(c, a), min(c)))
        B, t = [], 0
        for c in cls[:-1]:
            t += sum(a[p] for p in c)
            B.append(t)
        if prev is not None and not all(any(b2 <= b <= b2 + a[j] for b in prev) for b2 in B):
            return False
        Q = Q - {j}
        prev = B
        if collinear(Q, tab):
            return True


if __name__ == "__main__":
    mmax, spread, trials, seed = (int(v) for v in sys.argv[1:5])
    kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
    rng = random.Random(seed)
    inst = []
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = rng.sample(range(1, spread * m + 1), m)
        inst.append((m, lines, a))
    for d in ("heavy", "light"):
        for k in KEYS:
            bad = sum(1 for (m, lines, a) in inst if not canon_stack(m, lines, a, d, k))
            print(d, k, "fallas", bad, "de", trials)
