"""Corre D en todo multiconjunto admisible con K dado y nmin <= n <= nmax, enumerando por cantidades.
No guarda las listas en memoria. Chequea (E1)-(E3) con virtual_labels.check_labels."""
import sys
from math import comb
from itertools import product
from algoD import algoD, STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels


def enumera(n, K):
    """Genera las listas decrecientes admisibles (mismo criterio que virtual_enum.candidates)."""
    k = n - K
    area = comb(n, 2) - comb(K, 2)
    sizes = list(range(K, 2, -1))

    def rec(idx, left, counts):
        if idx == len(sizes):
            big = []
            for s, c in zip(sizes, counts):
                big += [s] * c
            if big and sum(max(0, m - i - 1) for i, m in enumerate(big[:K])) <= k:
                yield big
            return
        c = comb(sizes[idx], 2)
        for x in range(left // c + 1):
            yield from rec(idx + 1, left - x * c, counts + [x])

    yield from rec(0, area, [])


if __name__ == "__main__":
    K = int(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    gran = 0
    for n in range(nmin, nmax + 1):
        tot = bad = 0
        for big in enumera(n, K):
            tot += 1
            ch, info = algoD(K, n - K, big)
            if ch is None:
                bad += 1; print("FALLA", n, K, big, info, flush=True)
            else:
                check_labels(n, K, big, ch)
        gran += tot
        print("K=%d n=%d admisibles=%d fallas=%d" % (K, n, tot, bad), flush=True)
    print("total K=%d, n=%d..%d: %d multiconjuntos" % (K, nmin, nmax, gran))
