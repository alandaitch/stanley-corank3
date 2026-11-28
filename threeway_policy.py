"""Politicas golosas deterministas para pilas en tres direcciones (sin retroceso).

Para cada paso se listan las opciones validas y se elige la de mayor puntaje.
Se cuenta cuantas corridas terminan en un callejon sin salida.
"""
import random
import sys
from activity import line_table
from canon2 import instance
from nested import classes_through, collinear
from threeway import add_point


def score_maxmin(socle):
    # maximiza el minimo exponente; desempata con la suma de minimos
    mins = sorted(min(s) for s in socle)
    return (mins[0], sum(mins))


def score_lexmin(socle):
    return tuple(sorted(min(s) for s in socle))


def score_second(socle):
    # maximiza el minimo del segundo exponente mas chico
    return (min(sorted(s)[1] for s in socle), min(min(s) for s in socle))


SCORES = {"maxmin": score_maxmin, "lexmin": score_lexmin, "second": score_second}


def run_policy(m, lines, a, seq, score):
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    dele = []
    for j in seq:
        if collinear(Q, tab):
            break
        dele.append(j)
        Q = Q - {j}
    cur, socle = Q, []
    for t in range(len(dele) - 1, -1, -1):
        q = dele[t]
        Qt = cur | {q}
        cls = classes_through(Qt, q, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        best = None
        for d in (0, 1, 2):
            others = [x for x in (0, 1, 2) if x != d]
            for (e, f) in ((others[0], others[1]), (others[1], others[0])):
                for (od, new) in add_point(socle, ws, a[q], d, e, f, limit_orders=300):
                    sc = score(new)
                    if best is None or sc > best[0]:
                        best = (sc, new)
        if best is None:
            return False
        socle = best[1]
        cur = Qt
    return True


if __name__ == "__main__":
    mmax, amax, trials, seed = (int(v) for v in sys.argv[1:5])
    kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
    rng = random.Random(seed)
    inst = []
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        seq = list(range(m))
        rng.shuffle(seq)
        inst.append((m, lines, a, seq))
    for name, sc in SCORES.items():
        dead = sum(1 for (m, lines, a, seq) in inst if not run_policy(m, lines, a, seq, sc))
        print(name, kind, "mmax", mmax, "amax", amax, "corridas", trials, "callejones:", dead)
