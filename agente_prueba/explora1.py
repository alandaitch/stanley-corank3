"""Exploracion: traza del Algoritmo G. Desperdicio por tipo y final de la corrida."""
import sys
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), ".."))))
from math import comb

def trace(K, k, big):
    ms = [m - 1 for m in big if m >= 3]
    J = max(ms) - 1
    need = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    R = need[:]
    rows = [k] * K + list(range(k - 1, 0, -1))
    chains = []; count = [0] * (J + 2); opened = False
    log = []
    for v in rows:
        if not opened and all(x <= 0 for x in need):
            log.append((v, None, 0)); continue
        if opened:
            lab = min(v, need[1]); chains.append([lab]); need[1] -= lab; count[1] += 1; opened = False
            log.append((v, 1, lab)); continue
        best = None
        for j in range(1, J + 1):
            if need[j] <= 0: continue
            if j >= 2 and count[j] >= count[j - 1]: continue
            if best is None or need[j] > need[best]: best = j
        if best is None:
            log.append((v, -1, 0)); continue
        if best == 1:
            opened = True; log.append((v, 0, 0)); continue
        i = count[best]; prev = chains[i][best - 2]
        cap = prev if (prev == k and v == k) else prev - 1
        lab = min(v, need[best], cap)
        if lab <= 0:
            log.append((v, -1, 0)); continue
        chains[i].append(lab); need[best] -= lab; count[best] += 1
        log.append((v, best, lab))
    ok = (not opened) and all(x <= 0 for x in need)
    return ok, log, chains, R, J

def resumen(name, K, k, big, show=True):
    ok, log, chains, R, J = trace(K, k, big)
    n = K + k
    b = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big) + len(big)
    wpair = sum(1 for i, (v, j, lab) in enumerate(log) if j == 0 and log[i + 1][0] < v)
    wtrunc = sum(v - lab for (v, j, lab) in log if j is not None and j >= 1)
    # el nivel 1: la fila doble desperdicia (v0 - lab)
    wdouble = 0
    for i, (v, j, lab) in enumerate(log):
        if j == 0:
            wdouble += v - log[i + 1][2]
    unused = [v for (v, j, lab) in log if j is None]
    skipped = [v for (v, j, lab) in log if j == -1]
    first_trunc = next((v for (v, j, lab) in log if j is not None and j >= 1 and lab < v), None)
    print("%s K=%d k=%d n=%d J=%d b=%d ok=%s | cadenas=%d | desp filas dobles=%d | desp recorte=%d | sin usar=%d (suma %d) | salteadas=%s | primer recorte v=%s" % (
        name, K, k, n, J, b, ok, len(chains), wdouble, wtrunc, len(unused), sum(unused), skipped, first_trunc))
    if show:
        tail = [(v, j, lab) for (v, j, lab) in log if j is not None and v <= (first_trunc or 0) + 3]
        print("   final:", " ".join("%d:%s:%d" % (v, j, lab) for (v, j, lab) in tail))
        s = " ".join(str(j) if j is not None else "." for (v, j, lab) in log)
        print("   niveles:", s[:400])
    return ok

if __name__ == "__main__":
    for q in [3, 4, 5, 7, 8, 9, 11, 13]:
        v = q * q + q + 1
        resumen("PG(2,%d)" % q, q + 1, v - q - 1, [q + 1] * (v - 1))
    for q in [4, 5, 7, 8, 9]:
        resumen("AG(2,%d)" % q, q, q * q - q, [q] * (q * q + q - 1))
