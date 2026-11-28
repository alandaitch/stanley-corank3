"""Algoritmo G con chequeo directo de las condiciones (E1), (E2), (E3) del Corolario 9.

No arma la pila ni el multicomplejo. Sirve para casos grandes.
Uso: python3 virtual_labels.py disenos vmax | python3 virtual_labels.py planos qmax | python3 virtual_labels.py admisibles nmin nmax
"""
import sys
from virtual_greedy import greedy


def check_labels(n, K, big, chains):
    """Chequea (E1), (E2), (E3) sobre las listas de etiquetas. Codigo independiente del algoritmo."""
    k = n - K
    ms = [m - 1 for m in big if m >= 3]
    J = max(ms) - 1
    assert J <= K - 2, "L0 no es recta mayor"
    R = [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    sums = [0] * J
    for t in chains:
        assert 1 <= len(t) <= J
        for j, lab in enumerate(t):
            assert 1 <= lab <= k
            sums[j] += lab
            if j + 1 < len(t):
                assert lab > t[j + 1] or (lab == k and t[j + 1] == k), "(E1)"
    assert sums == R, "(E2)"
    # (E3): para cada s, etiquetas >= s mas etiquetas t_1 >= s, a lo sumo n - s
    cnt = [0] * (k + 2)
    for t in chains:
        for j, lab in enumerate(t):
            cnt[lab] += 2 if j == 0 else 1
    acc = 0
    for s in range(k, 0, -1):
        acc += cnt[s]
        assert acc <= n - s, "(E3)"
    return True


def design_ok(v, m):
    return (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0 and v >= m * m - m + 1


if __name__ == "__main__":
    mode, top = sys.argv[1], int(sys.argv[2])
    tot = bad = 0
    if mode == "disenos":
        m = 3
        while m * m - m + 1 <= top:
            vs = [v for v in range(m * m - m + 1, top + 1) if design_ok(v, m)]
            for v in vs:
                lines = v * (v - 1) // (m * (m - 1))
                big = [m] * (lines - 1)
                ch = greedy(m, v - m, big)
                tot += 1
                if ch is None:
                    bad += 1
                    print("FALLA v=%d m=%d" % (v, m), flush=True)
                else:
                    check_labels(v, m, big, ch)
            print("m = %d | parametros: %d | hasta v = %s" % (m, len(vs), vs[-1] if vs else "-"), flush=True)
            m += 1
        print("disenos 2-(v,m,1) con v <= %d: %d juegos de parametros | fallas: %d" % (top, tot, bad))
    elif mode == "admisibles":
        from virtual_enum import candidates
        nmin, nmax = top, int(sys.argv[3])
        for n in range(nmin, nmax + 1):
            cnt = fail = 0
            for K in range(3, n):
                for big in candidates(n, K):
                    cnt += 1
                    if not big:
                        continue          # ninguna otra recta de 3 puntos: la pila de unos sirve
                    ch = greedy(K, n - K, big)
                    if ch is None:
                        fail += 1
                        print("FALLA n=%d K=%d rectas=%s" % (n, K, big), flush=True)
                    else:
                        check_labels(n, K, big, ch)
            tot += cnt; bad += fail
            print("n = %d | admisibles: %d | fallas del Algoritmo G: %d" % (n, cnt, fail), flush=True)
        print("admisibles con %d <= n <= %d: %d | fallas: %d" % (nmin, nmax, tot, bad))
    else:
        for q in range(2, top + 1):
            v = q * q + q + 1
            for name, n, K, big in (("proyectivo", v, q + 1, [q + 1] * (v - 1)), ("afin", q * q, q, [q] * (q * q + q - 1))):
                if K < 3:
                    continue
                ch = greedy(K, n - K, big)
                tot += 1
                if ch is None:
                    bad += 1
                    print("FALLA plano %s de orden %d" % (name, q), flush=True)
                else:
                    check_labels(n, K, big, ch)
        print("planos proyectivos y afines de orden 2..%d: %d casos | fallas: %d" % (top, tot, bad))
