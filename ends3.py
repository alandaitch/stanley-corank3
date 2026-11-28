"""Rectas de hasta 3 puntos con pesos. Busqueda restringida: puntas fijas, medio libre.
Puntas: la clase del proximo centro en una punta; la clase de la recta al centro anterior conserva su punta.
Uso: python3 ends3.py pruebas semilla
"""
import bisect
import itertools
import random
import sys
from activity import line_table, CATALOG
from forced import random_linear_space
from nested import collinear


def feasible_ends(m, lines, a, seq, first_end):
    tab = line_table(m, lines)
    stages = []
    Q = set(range(m))
    host_line, host_end = None, first_end
    for s, j in enumerate(seq):
        g = {}
        for p in Q:
            if p != j:
                g.setdefault(tab[j][p], []).append(p)
        if len(g) < 2:
            return False
        Q.discard(j)
        last = collinear(Q, tab)
        nxt_line = None if last else tab[j][seq[s + 1]]
        ends = {0: None, 1: None}
        if host_line in g:
            ends[host_end] = host_line
        nxt_end = host_end
        if nxt_line is not None:
            if nxt_line != host_line:
                nxt_end = 1 - host_end if host_line in g else host_end
                ends[nxt_end] = nxt_line
        wt = {k: sum(a[p] for p in c) for k, c in g.items()}
        mid = [wt[k] for k in g if k not in (ends[0], ends[1])]
        stages.append((j, wt.get(ends[0]), mid, wt.get(ends[1])))
        if last:
            break
        host_line, host_end = nxt_line, nxt_end
    memo = {}

    def rec(s, prev):
        if s == len(stages):
            return True
        key = (s, prev)
        if key in memo:
            return memo[key]
        j, w0, mid, w1 = stages[s]
        tol = a[j]
        res = False
        seen = set()
        for perm in itertools.permutations(mid):
            if perm in seen:
                continue
            seen.add(perm)
            ws = ([w0] if w0 is not None else []) + list(perm) + ([w1] if w1 is not None else [])
            cuts, tot, ok = [], 0, True
            for w in ws[:-1]:
                tot += w
                if prev is not None:
                    k = bisect.bisect_left(prev, tot)
                    if k == len(prev) or prev[k] > tot + tol:
                        ok = False
                        break
                cuts.append(tot)
            if ok and rec(s + 1, tuple(cuts)):
                res = True
                break
        memo[key] = res
        return res

    return rec(0, None)


if __name__ == "__main__":
    trials = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    cases = []
    for name in ("FANO", "AG23"):
        m, lines = CATALOG[name]
        cases += [(m, lines) for _ in range(trials)]
    n = 0
    while n < trials:
        m = rng.randint(6, 10)
        m, lines = random_linear_space(m, rng, tries=rng.randint(10, 100), maxsize=3)
        if len(lines) > 1:
            cases.append((m, lines)); n += 1
    stats = {"pesado siempre": 0, "primero libre": 0, "falla": 0}
    ex = None
    for m, lines in cases:
        a = rng.sample(range(1, rng.choice([3 * m, 1000, 100000])), m)
        heavy = sorted(range(m), key=lambda p: -a[p])
        if feasible_ends(m, lines, a, heavy, 0):
            stats["pesado siempre"] += 1
            continue
        ok = False
        for f in range(m):
            seq = [f] + [p for p in heavy if p != f]
            if feasible_ends(m, lines, a, seq, 0):
                ok = True
                break
        if ok:
            stats["primero libre"] += 1
        else:
            stats["falla"] += 1
            if ex is None:
                ex = (m, a, [H for H in lines if len(H) == 3])
    print(stats, "| ejemplo de falla:", ex)
