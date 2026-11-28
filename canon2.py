"""Verifica pilas canonicas: regla de borrado + orden canonico de clases. Sin busqueda.

Modo 'all': toda secuencia permitida por la regla debe dar una pila anidada.
Modo 'exists': basta una.
"""
import itertools
import random
import sys
from activity import CATALOG, line_table
from forced import random_linear_space
from pgplanes import pg2, ag2, restrict
from nested import classes_through, collinear
from rules import RULES
from canon import order_classes


def check_canon(m, lines, a, rule, mode, quant, limit=200000):
    tab = line_table(m, lines)
    cand = RULES[rule]
    count = [0]

    def breaks(Q, j, nxt):
        cls = classes_through(Q, j, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        star = None
        if nxt is not None:
            star = next(i for i, c in enumerate(cls) if nxt in c)
        od = order_classes(ws, star, mode)
        s, t = [], 0
        for i in od[:-1]:
            t += ws[i]
            s.append(t)
        return s

    def rec(Q, j, Bprev):
        """Devuelve True/False segun el cuantificador. Bprev: cortes de la etapa anterior."""
        count[0] += 1
        if count[0] > limit:
            raise TimeoutError
        Q2 = Q - {j}
        if collinear(Q2, tab):
            B = breaks(Q, j, None)
            return Bprev is None or all(any(b2 <= b <= b2 + a[j] for b in Bprev) for b2 in B)
        res = []
        for jp in cand(Q2, a, tab):
            B = breaks(Q, j, jp)
            ok = Bprev is None or all(any(b2 <= b <= b2 + a[j] for b in Bprev) for b2 in B)
            ok = ok and rec(Q2, jp, B)
            if quant == "exists" and ok:
                return True
            if quant == "all" and not ok:
                return False
            res.append(ok)
        return quant == "all"

    Q = frozenset(range(m))
    outs = [rec(Q, j, None) for j in cand(Q, a, tab)]
    return any(outs) if quant == "exists" else all(outs)


def instance(kind, mmax, rng):
    if kind == "rand":
        m = rng.randint(5, mmax)
        return random_linear_space(m, rng, tries=rng.randint(2, 60), maxsize=rng.randint(3, 7))
    if kind in CATALOG:
        return CATALOG[kind]
    if kind.startswith("pgfull"):
        return pg2(int(kind[6:]))
    if kind.startswith("agfull"):
        return ag2(int(kind[6:]))
    M, L = pg2(int(kind))
    while True:
        m, lines = restrict(M, L, rng.sample(range(M), rng.randint(5, min(mmax, M))))
        if len(lines) > 1:
            return m, lines


if __name__ == "__main__":
    rule, mode, quant = sys.argv[1:4]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[4:8])
    kind = sys.argv[8] if len(sys.argv) > 8 else "rand"
    rng = random.Random(seed)
    bad = lim = shown = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        try:
            ok = check_canon(m, lines, a, rule, mode, quant)
        except TimeoutError:
            lim += 1
            continue
        if not ok:
            bad += 1
            if shown < 3:
                shown += 1
                print("FALLA", m, [H for H in lines if len(H) > 2], a)
    print(rule, mode, quant, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad, "limite", lim)
