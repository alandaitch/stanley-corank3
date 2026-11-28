"""Construccion golosa sin retroceso de pilas en tres direcciones.

En cada paso se listan todas las opciones validas (direccion, orientacion, orden de clases)
y se elige una al azar. Un paso sin opciones es un callejon sin salida.
"""
import random
import sys
from activity import line_table
from canon2 import instance
from nested import classes_through, collinear
from threeway import add_point


def greedy_run(m, lines, a, seq, rng, policy="random"):
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    dele = []
    for j in seq:
        if collinear(Q, tab):
            break
        dele.append(j)
        Q = Q - {j}
    cur = Q
    socle = []
    for t in range(len(dele) - 1, -1, -1):
        q = dele[t]
        Qt = cur | {q}
        cls = classes_through(Qt, q, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        opts = []
        for d in (0, 1, 2):
            others = [x for x in (0, 1, 2) if x != d]
            for (e, f) in ((others[0], others[1]), (others[1], others[0])):
                for (od, new) in add_point(socle, ws, a[q], d, e, f, limit_orders=200):
                    opts.append((d, new))
        if not opts:
            return False, len(dele) - t
        if policy == "random":
            d, socle = rng.choice(opts)
        else:
            d, socle = opts[0]
        cur = Qt
    return True, len(dele)


if __name__ == "__main__":
    mmax, amax, trials, runs, seed = (int(v) for v in sys.argv[1:6])
    kind = sys.argv[6] if len(sys.argv) > 6 else "rand"
    rng = random.Random(seed)
    dead = total = 0
    inst_dead = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        any_dead = False
        for r in range(runs):
            seq = list(range(m))
            rng.shuffle(seq)
            ok, step = greedy_run(m, lines, a, seq, rng)
            total += 1
            if not ok:
                dead += 1
                any_dead = True
        inst_dead += any_dead
    print(kind, "mmax", mmax, "amax", amax, "instancias", trials, "corridas", total, "callejones:", dead, "instancias con callejon:", inst_dead)
