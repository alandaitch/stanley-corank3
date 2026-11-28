"""Pilas con secuencia de borrado fija y pesos arbitrarios.

Prueba la regla: primer centro libre, despues siempre el punto mas pesado que queda.
Uso: python3 heavyfirst.py maxrecta pruebas semilla pesomax [mmax]
"""
import bisect
import random
import sys
from activity import line_table
from forced import random_linear_space
from nested import collinear


def feasible_seq(m, lines, a, seq, limit=10**6):
    """True si la secuencia de centros admite ordenes de clases anidados. None si agota el limite."""
    tab = line_table(m, lines)
    stages = []
    Q = set(range(m))
    for j in seq:
        g = {}
        for p in Q:
            if p != j:
                g.setdefault(tab[j][p], []).append(p)
        if len(g) < 2:
            return False
        stages.append((j, [sum(a[p] for p in c) for c in g.values()]))
        Q.discard(j)
        if collinear(Q, tab):
            break
    else:
        return False
    memo = {}
    nodes = [0]

    def rec(s, prev):
        if s == len(stages):
            return True
        key = (s, prev)
        if key in memo:
            return memo[key]
        j, ws = stages[s]
        d = len(ws)
        tol = a[j]
        seen = set()

        def order(used, tot, cuts):
            nodes[0] += 1
            if nodes[0] > limit:
                raise TimeoutError
            if len(cuts) == d - 1:
                t = tuple(cuts)
                if t in seen:
                    return False
                seen.add(t)
                return rec(s + 1, t)
            tried = set()
            for i in range(d):
                if used >> i & 1 or ws[i] in tried:
                    continue
                tried.add(ws[i])
                nt = tot + ws[i]
                if prev is not None:
                    k = bisect.bisect_left(prev, nt)
                    if k == len(prev) or prev[k] > nt + tol:
                        continue
                cuts.append(nt)
                r = order(used | (1 << i), nt, cuts)
                cuts.pop()
                if r:
                    return True
            return False

        res = order(0, 0, [])
        memo[key] = res
        return res

    try:
        return rec(0, None)
    except TimeoutError:
        return None


def heavy_sequence(m, a, first):
    rest = sorted((p for p in range(m) if p != first), key=lambda p: (-a[p], p))
    return ([first] if first is not None else []) + rest


if __name__ == "__main__":
    maxsize = int(sys.argv[1])
    trials = int(sys.argv[2])
    rng = random.Random(int(sys.argv[3]))
    wmax = int(sys.argv[4])
    mmax = int(sys.argv[5]) if len(sys.argv) > 5 else 9
    stats = {"pesado siempre": 0, "primero libre": 0, "falla": 0, "limite": 0}
    ex = None
    done = 0
    while done < trials:
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(3, 60), maxsize=maxsize)
        if len(lines) <= 1:
            continue
        done += 1
        a = [rng.randint(1, wmax) for _ in range(m)]
        r = feasible_seq(m, lines, a, heavy_sequence(m, a, None))
        if r:
            stats["pesado siempre"] += 1
            continue
        ok = False
        lim = r is None
        for f in range(m):
            r = feasible_seq(m, lines, a, heavy_sequence(m, a, f))
            if r:
                ok = True
                break
            lim = lim or r is None
        if ok:
            stats["primero libre"] += 1
        elif lim:
            stats["limite"] += 1
        else:
            stats["falla"] += 1
            if ex is None:
                ex = (m, a, [H for H in lines if len(H) > 2])
    print("recta maxima", maxsize, "| peso maximo", wmax, "| puntos hasta", mmax, "|", stats, "| ejemplo de falla:", ex)
