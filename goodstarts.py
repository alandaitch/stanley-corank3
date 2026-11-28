"""Centros buenos en pilas ordenadas por tamano, con pesos unitarios.

Bueno(Q, j): existe una cadena valida desde (Q, j) hasta el final.
Vivo(Q, j): Q - j es colineal, o existe al menos una transicion valida.
El script compara los dos conjuntos en todos los estados (Q, j) de cada espacio.
Uso: python3 goodstarts.py m
"""
import sys
from catalog3 import load_catalog, all_lines
from lexlemma import cuts


def analyze(m, lines):
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]
    pcache = {}

    def prof(q, Q):
        k = (q, Q)
        if k not in pcache:
            R = Q & ~(1 << q)
            pcache[k] = tuple(sorted((bin(L & R).count("1") for L in thru[q] if L & R), reverse=True))
        return pcache[k]

    def r3(Q):
        return bin(Q).count("1") >= 3 and not any(not (Q & ~L) for L in lm)

    good = {}

    def is_good(Q, j):
        k = (Q, j)
        if k in good:
            return good[k]
        Q2 = Q & ~(1 << j)
        if not r3(Q2):
            good[k] = True
            return True
        A = cuts(prof(j, Q))
        res = False
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)) and is_good(Q2, j2):
                    res = True
                    break
        good[k] = res
        return res

    def alive(Q, j):
        Q2 = Q & ~(1 << j)
        if not r3(Q2):
            return True
        A = cuts(prof(j, Q))
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)):
                    return True
        return False

    full = (1 << m) - 1
    G = [j for j in range(m) if is_good(full, j)]
    V = [j for j in range(m) if alive(full, j)]
    return G, V, {j: prof(j, full) for j in range(m)}


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    m = int(sys.argv[1])
    diff = nog = 0
    shown = 0
    hist = {}
    for big in load_catalog(m):
        lines = all_lines(m, big)
        if len(lines) <= 1:
            continue
        G, V, P = analyze(m, lines)
        if not G:
            nog += 1
        hist[len(G) - m] = hist.get(len(G) - m, 0) + 1
        if set(G) != set(V):
            diff += 1
            if shown < 4:
                shown += 1
                print("  difieren:", big, "buenos", G, "vivos", V, "perfiles vivos no buenos", [P[j] for j in V if j not in G])
    print("m", m, "| sin centro bueno:", nog, "| buenos distinto de vivos:", diff, "| (buenos - m):", sorted(hist.items()))
