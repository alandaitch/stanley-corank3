"""Estadisticas de la corrida del Algoritmo D: margenes de los lemas."""
import sys, bisect
from math import comb
from algoD import STANLEY, needs
sys.path.insert(0, STANLEY)
from virtual_enum import candidates


def runD(K, k, big):
    """Devuelve dict con margenes, o None si falla."""
    R, J = needs(big)
    n = K + k
    b = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big) + len(big)
    nu = [0] + R[:]
    free = list(range(1, k)) + [k] * K
    p = J; rounds = 0; z = 0
    st = {"J": J, "b": b, "n": n, "slackP": None, "wfin": 0, "wpair": 0, "minfront_exit": None,
          "exit_stair_same": 0, "maxlife_ratio": 0.0}
    life = [0] * (J + 2)
    while p >= 1:
        rounds += 1
        m = len(free)
        q = 0
        for j in range(1, p + 1):
            if m - 1 - j < 0: break
            if nu[j] >= free[m - 1 - j]: q = j
            else: break
        if q >= 1:
            st["wpair"] += free[m - 1] - free[m - 2]
            for j in range(1, q + 1):
                nu[j] -= free[m - 1 - j]; life[j] += 1
            del free[m - 1 - q:]
        prev = None
        front = free[-1] if free else 0
        for j in range(q + 1, p + 1):
            rho = nu[j]
            if prev is not None:
                if not (rho < prev or (rho == 0 and prev == 0)): return None
                if rho > 0:
                    s = (prev - rho) - (z + 1)
                    if st["slackP"] is None or s < st["slackP"]: st["slackP"] = s
            prev = rho
            if rho == 0: continue
            if st["minfront_exit"] is None or front < st["minfront_exit"]: st["minfront_exit"] = front
            for _ in range(2 if j == 1 else 1):
                pos = bisect.bisect_left(free, rho)
                if pos >= len(free): return None
                st["wfin"] += free[pos] - rho
                del free[pos]; z += 1
            nu[j] = 0
        p = q
    st["rondas"] = rounds; st["libres"] = len(free); st["sumlibres"] = sum(free)
    st["life"] = life[1:J + 1]
    return st


if __name__ == "__main__":
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(nmin, nmax + 1):
        worstP = None; worstFree = None; maxwfin = (0, None); cnt = 0; negP = 0; minb = None
        for K in range(3, n):
            for big in candidates(n, K):
                if not any(m >= 3 for m in big): continue
                st = runD(K, n - K, big)
                cnt += 1
                if st is None:
                    print("FALLA", n, K, big); continue
                if st["slackP"] is not None:
                    if st["slackP"] < 0: negP += 1
                    if worstP is None or st["slackP"] < worstP[0]: worstP = (st["slackP"], K, big)
                if worstFree is None or st["libres"] < worstFree[0]: worstFree = (st["libres"], K, big, st["b"])
                if st["wfin"] > maxwfin[0]: maxwfin = (st["wfin"], K, big, st["J"])
        print("n=%d casos=%d | peor holgura de restos (dif - z - 1): %s (negativas: %d) | min filas libres al final: %s | max desp final: %s" % (
            n, cnt, worstP, negP, worstFree, maxwfin), flush=True)
