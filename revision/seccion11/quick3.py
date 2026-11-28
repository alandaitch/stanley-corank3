"""Algoritmo G (solo terminacion) sobre todos los multiconjuntos admisibles con n dado."""
import sys, time
sys.dont_write_bytecode = True
from rev import admissible, algG
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    t0 = time.time(); tot = bad = 0; ex = []
    for K in range(3, n):
        k = n - K
        for big in admissible(n, K):
            if not big:
                continue
            tot += 1
            ch, ok = algG(K, k, [m - 1 for m in big])
            if not ok:
                bad += 1
                if len(ex) < 20:
                    ex.append((K, big))
    print("n = %d | admisibles no vacios: %d | G no termina bien: %d | %.0fs" % (n, tot, bad, time.time() - t0), ex, flush=True)
