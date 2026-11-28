"""Mide en cada corrida de D: condicion (alfa) = cada nivel que sale tiene resto <= su propia fila ofrecida."""
import sys, bisect, random
from algoD import STANLEY, needs
sys.path.insert(0, STANLEY)
from virtual_enum import candidates
from familias import azar, reales


def alfa(K, k, big):
    """Devuelve (termina, alfa_ok, min margen fila_ofrecida - resto, min diferencia entre restos)."""
    R, J = needs(big)
    nu = [0] + R[:]
    free = list(range(1, k)) + [k] * K
    p = J; ok = True; marg = None; mind = None
    while p >= 1:
        m = len(free)
        q = 0
        for j in range(1, p + 1):
            if m - 1 - j < 0: break
            if nu[j] >= free[m - 1 - j]: q = j
            else: break
        offered = {}
        for j in range(q + 1, p + 1):
            offered[j] = free[m - 1 - j] if m - 1 - j >= 0 else None
        if q >= 1:
            for j in range(1, q + 1): nu[j] -= free[m - 1 - j]
            del free[m - 1 - q:]
        prev = None
        for j in range(q + 1, p + 1):
            rho = nu[j]
            if prev is not None:
                if not (rho < prev or (rho == 0 and prev == 0)): return False, False, None, None
                if rho > 0 and (mind is None or prev - rho < mind): mind = prev - rho
            prev = rho
            if rho == 0: continue
            if offered[j] is None or offered[j] < rho: ok = False
            else:
                d = offered[j] - rho
                if marg is None or d < marg: marg = d
            for c in range(2 if j == 1 else 1):
                pos = bisect.bisect_left(free, rho)
                if pos >= len(free): return False, False, None, None
                del free[pos]
            nu[j] = 0
        p = q
    return True, ok, marg, mind


if __name__ == "__main__":
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(nmin, nmax + 1):
        tot = bad = 0; ej = []; worst = None
        for K in range(3, n):
            for big in candidates(n, K):
                if not any(m >= 3 for m in big): continue
                fin, ok, marg, mind = alfa(K, n - K, big)
                assert fin
                tot += 1
                if not ok:
                    bad += 1
                    if len(ej) < 3: ej.append((K, big))
                if marg is not None and (worst is None or marg < worst): worst = marg
        print("n=%d casos=%d | violan (alfa): %d %s | min (fila ofrecida - resto): %s" % (n, tot, bad, ej, worst), flush=True)
    rng = random.Random(11); bad = 0; N = 4000; ej = []
    for _ in range(N):
        n, K, big = azar(rng, 16, 90)
        fin, ok, marg, mind = alfa(K, n - K, big)
        assert fin
        if not ok:
            bad += 1
            if len(ej) < 3: ej.append((n, K, big))
    print("al azar %d | violan (alfa): %d" % (N, bad), ej)
    bad = 0
    for name, n, K, big in reales([2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19]):
        fin, ok, marg, mind = alfa(K, n - K, big)
        assert fin
        bad += (not ok)
    print("familias reales | violan (alfa):", bad)
