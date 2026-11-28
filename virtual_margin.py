"""Margen de la regla voraz: filas del tablero sin usar al terminar, y largo de fila al primer recorte."""
import sys
from virtual_enum import candidates


def run(K, k, big):
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return None
    J = max(ms) - 1
    need = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    rows = [k] * K + list(range(k - 1, 0, -1))
    chains = []; count = [0] * (J + 2); opened = False
    first_cap = None; skipped = 0; strict_caps = 0
    for idx, v in enumerate(rows):
        if not opened and all(x <= 0 for x in need):
            return len(rows) - idx, first_cap, skipped, strict_caps, J
        if opened:
            lab = min(v, need[1])
            if lab < v and first_cap is None: first_cap = v
            chains.append([lab]); need[1] -= lab; count[1] += 1; opened = False
            continue
        best = None
        for j in range(1, J + 1):
            if need[j] <= 0: continue
            if j >= 2 and count[j] >= count[j - 1]: continue
            if best is None or need[j] > need[best]: best = j
        if best is None:
            skipped += 1; continue
        if best == 1:
            opened = True; continue
        i = count[best]; prev = chains[i][best - 2]
        cap = prev if (prev == k and v == k) else prev - 1
        lab = min(v, need[best], cap)
        if lab < v and first_cap is None: first_cap = v
        if cap < min(v, need[best]): strict_caps += 1
        if lab <= 0:
            skipped += 1; continue
        chains[i].append(lab); need[best] -= lab; count[best] += 1
    if not opened and all(x <= 0 for x in need):
        return 0, first_cap, skipped, strict_caps, J
    return -1, first_cap, skipped, strict_caps, J


if __name__ == "__main__":
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(nmin, nmax + 1):
        worst = None; tot_skip = tot_strict = 0; cases = 0
        for K in range(3, n):
            for big in candidates(n, K):
                r = run(K, n - K, big)
                if r is None: continue
                cases += 1
                left, fc, sk, sc, J = r
                tot_skip += sk > 0; tot_strict += sc > 0
                if worst is None or left < worst[0]:
                    worst = (left, K, big, fc, J)
        print("n=%d casos=%d | margen minimo (filas sin usar): %s | casos con fila salteada: %d | con recorte por orden estricto: %d" % (n, cases, worst, tot_skip, tot_strict), flush=True)
