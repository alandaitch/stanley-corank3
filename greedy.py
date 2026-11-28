"""Pila canonica voraz: una sola pasada, sin busqueda.

Regla de borrado: elige el candidato segun 'rule' (desempate: aleatorio).
Orden de clases: 'inc' o 'dec' por peso.
Devuelve la traza o None si el anidamiento falla.
"""
import random
import sys
from activity import line_table
from nested import classes_through, collinear
from rules import RULES


def greedy_stack(m, lines, a, rule, mode, rng=None):
    tab = line_table(m, lines)
    cand = RULES[rule]
    Q = frozenset(range(m))
    trace = []
    prev = None
    while True:
        cs = cand(Q, a, tab)
        j = rng.choice(cs) if rng else cs[0]
        cls = classes_through(Q, j, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        od = sorted(range(len(ws)), key=(lambda i: ws[i]) if mode == "inc" else (lambda i: -ws[i]))
        B, t = [], 0
        for i in od[:-1]:
            t += ws[i]
            B.append(t)
        if prev is not None:
            for b2 in B:
                if not any(b2 <= b <= b2 + a[j] for b in prev):
                    return None, (len(trace), j, prev, B)
        trace.append((j, [tuple(cls[i]) for i in od]))
        Q = Q - {j}
        prev = B
        if collinear(Q, tab):
            return trace, None


if __name__ == "__main__":
    from canon2 import instance
    from nested_check import verify
    rule, mode = sys.argv[1:3]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[3:7])
    kind = sys.argv[7] if len(sys.argv) > 7 else "rand"
    rng = random.Random(seed)
    bad = shown = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        trace, info = greedy_stack(m, lines, a, rule, mode, rng)
        if trace is None:
            bad += 1
            if shown < 3:
                shown += 1
                print("FALLA", m, [H for H in lines if len(H) > 2], a, info)
        elif sum(a) <= 40:
            verify(m, lines, a, trace)
    print(rule, mode, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad)
