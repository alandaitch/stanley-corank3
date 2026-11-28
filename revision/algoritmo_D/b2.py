"""Reproduccion independiente del computo del Corolario B2: K <= 6, n < n_0(K) (y algo mas).
Enumerador propio (condiciones del Lema 12) + implementacion propia de D."""
import sys, time
from math import comb
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/revision/algoritmo_D"))
from miD import corre, chequea_E


def admisibles(n, K):
    """Cuentas (c_K, ..., c_3) de rectas de cada tamano. Lema 12: pares y condicion diagonal."""
    k = n - K
    area = comb(n, 2) - comb(K, 2)
    sizes = list(range(K, 2, -1))
    def rec(idx, left, counts):
        if idx == len(sizes):
            if not any(counts): return
            # condicion diagonal: suma (K_i - i)^+ con K_i decreciente, i desde 1
            i = 0; diag = 0
            for s, c in zip(sizes, counts):
                # filas i+1..i+c con tamano s: aporta (s - i')^+ para i' = i+1..i+c
                top = min(c, max(0, s - 1 - i))        # cuantos i' <= s-1
                # suma_{t=1..top} (s - i - t)
                diag += top * (s - i) - top * (top + 1) // 2
                i += c
            if diag <= k:
                yield counts
            return
        c2 = comb(sizes[idx], 2)
        for x in range(left // c2 + 1):
            yield from rec(idx + 1, left - x * c2, counts + [x])
    yield from rec(0, area, [])


if __name__ == "__main__":
    K = int(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    for n in range(nmin, nmax + 1):
        if n - K < 1: continue
        tot = bad = 0
        k = n - K
        for counts in admisibles(n, K):
            # beta_j = rectas con tamano >= j+2, j = 1..J
            sizes = list(range(K, 2, -1))
            mx = max(s for s, c in zip(sizes, counts) if c)
            J = mx - 2
            beta = []
            for j in range(1, J + 1):
                beta.append(sum(c for s, c in zip(sizes, counts) if s >= j + 2))
            tot += 1
            r = corre(K, k, beta, lemas=False)
            if not r["ok"]:
                bad += 1; print("FALLA", n, K, counts, r["motivo"], flush=True)
            else:
                chequea_E(K, k, beta, r["cadenas"])
        print("K=%d n=%d admisibles=%d fallas=%d  (%.0fs)" % (K, n, tot, bad, time.time() - t0), flush=True)
