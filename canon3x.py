"""Rectas de hasta 3 puntos con pesos: puntas fijas (clase del proximo centro y recta del centro anterior)
y clases del medio ordenadas por peso. Uso: python3 canon3x.py pruebas semilla
"""
import bisect
import random
import sys
from activity import line_table, CATALOG
from forced import random_linear_space
from nested import collinear


def run(m, lines, a, variant):
    tab = line_table(m, lines)
    order = sorted(range(m), key=lambda p: (-a[p], p))
    Q = set(range(m))
    prev = None
    host_line, host_end = None, 0
    for s, j in enumerate(order):
        g = {}
        for p in Q:
            if p != j:
                g.setdefault(tab[j][p], []).append(p)
        Q.discard(j)
        last = collinear(Q, tab)
        nxt_line = None if last else tab[j][order[s + 1]]
        ends = {0: None, 1: None}
        if host_line in g:
            ends[host_end] = host_line
        nxt_end = host_end
        if nxt_line is not None:
            if nxt_line == host_line:
                nxt_end = host_end
            else:
                nxt_end = 1 - host_end if host_line in g else (variant[1] if variant[1] in (0, 1) else 1 - host_end)
                ends[nxt_end] = nxt_line
        mid = [k for k in g if k not in (ends[0], ends[1])]
        wt = lambda k: sum(a[p] for p in g[k])
        if variant[0] == "desc":
            mid.sort(key=lambda k: -wt(k))
        elif variant[0] == "asc":
            mid.sort(key=wt)
        elif variant[0] == "hacia H":      # mas pesadas cerca de la clase del proximo centro
            mid.sort(key=lambda k: -wt(k) if nxt_end == 0 else wt(k))
        else:                               # mas pesadas lejos de la clase del proximo centro
            mid.sort(key=lambda k: wt(k) if nxt_end == 0 else -wt(k))
        seq = ([ends[0]] if ends[0] is not None else []) + mid + ([ends[1]] if ends[1] is not None else [])
        cuts, tot = [], 0
        for k in seq[:-1]:
            tot += wt(k)
            cuts.append(tot)
        if prev is not None:
            for lp in cuts:
                i = bisect.bisect_left(prev, lp)
                if i == len(prev) or prev[i] > lp + a[j]:
                    return False
        prev = cuts
        if last:
            return True
        host_line, host_end = nxt_line, nxt_end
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
        for _ in range(300):
            inst.append((m, lines, [rng.randint(1, rng.choice([3, 30, 300])) for _ in range(m)]))
    for mid in ("desc", "asc", "hacia H", "lejos de H"):
        for first in (0, 1, "alt"):
            bad = sum(1 for m, lines, a in inst if not run(m, lines, a, (mid, first)))
            print("medio:", mid, "| punta libre:", first, "| fallas:", bad, "de", len(inst))
