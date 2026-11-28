"""Prueba una secuencia de borrado fija y busca solo los ordenes de clases."""
import itertools
import random
import sys
from activity import CATALOG, line_table, with_two_point_lines
from nested import classes_through, collinear, orders_ok


def random_linear_space(m, rng, tries=30, maxsize=5):
    """Genera un espacio lineal al azar: rectas grandes con interseccion <= 1."""
    big = []
    used = set()
    for _ in range(tries):
        k = rng.randint(3, min(maxsize, m - 1))
        H = tuple(sorted(rng.sample(range(m), k)))
        pairs = set(itertools.combinations(H, 2))
        if pairs & used:
            continue
        used |= pairs
        big.append(H)
    return with_two_point_lines(m, big)


def search_forced(m, lines, a, seq, limit=2 * 10**6):
    """Devuelve la traza si la secuencia seq admite ordenes anidados; si no, None."""
    tab = line_table(m, lines)
    nodes = [0]

    def rec(Q, prev, k, trace):
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        j = seq[k]
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            return None
        ws = [sum(a[p] for p in c) for c in cls]
        allowed = None
        if prev is not None:
            allowed = set()
            for l in prev:
                allowed.update(range(l - a[j], l + 1))
        seen = set()
        for od in orders_ok(ws, allowed):
            sums = []
            tot = 0
            for i in od[:-1]:
                tot += ws[i]
                sums.append(tot)
            key = tuple(sums)
            if key in seen:
                continue
            seen.add(key)
            Q2 = Q - {j}
            step = (j, [tuple(cls[i]) for i in od])
            if collinear(Q2, tab):
                return trace + [step]
            r = rec(Q2, set(sums), k + 1, trace + [step])
            if r is not None:
                return r
        return None

    return rec(frozenset(range(m)), None, 0, [])


def weight_desc(a, rng=None):
    idx = list(range(len(a)))
    if rng:
        rng.shuffle(idx)
    return sorted(idx, key=lambda p: -a[p])


if __name__ == "__main__":
    mode = sys.argv[1]
    amax = int(sys.argv[2])
    trials = int(sys.argv[3])
    seed = int(sys.argv[4])
    rng = random.Random(seed)
    bad = 0
    lim = 0
    for tr in range(trials):
        if mode in CATALOG:
            m, lines = CATALOG[mode]
        else:
            m = rng.randint(5, int(mode))
            m, lines = random_linear_space(m, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        seq = weight_desc(a, rng)
        try:
            r = search_forced(m, lines, a, seq)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            if bad <= 5:
                print("FALLA", m, [H for H in lines if len(H) > 2], a, seq)
    print(mode, "amax", amax, "pruebas", trials, "fallas", bad, "limite", lim)
