"""Cierra el caso K <= 5: corre D en todo multiconjunto admisible con K = 5 y nmin <= n <= nmax.
El Teorema B cubre K = 5 desde n = 37 (J <= 3, k >= 32)."""
import sys
from algoD import algoD, STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels
from virtual_enum import candidates

K = int(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
gran = 0
for n in range(nmin, nmax + 1):
    tot = bad = 0
    for big in candidates(n, K):
        if not any(m >= 3 for m in big): continue
        tot += 1
        ch, info = algoD(K, n - K, big)
        if ch is None:
            bad += 1; print("FALLA", n, K, big, info, flush=True)
        else:
            check_labels(n, K, big, ch)
    gran += tot
    print("K=%d n=%d admisibles=%d fallas=%d" % (K, n, tot, bad), flush=True)
print("total K=%d, n=%d..%d: %d multiconjuntos" % (K, nmin, nmax, gran))
