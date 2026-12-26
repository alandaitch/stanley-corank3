"""Vectores de R_2(n), 4 <= n <= 7, sin estructura de rectas mixtas. No usa segmentos/.

Una configuración con vector (n, 2, H3, C, H, V) da H3 rectas (3,1), C rectas (2,2),
H rectas (2,1) y V rectas (1,2). Dos rectas comparten a lo sumo un punto. El programa
busca esas rectas con retroceso. Si no existen, ninguna configuración tiene el vector.

Uso: python3 region_m2.py
"""
import time
from itertools import combinations

import nucleo as nu


def candidatas(n, m):
    Q = range(n)
    T = range(n, n + m)
    return {
        '31': [frozenset(x) | {t} for x in combinations(Q, 3) for t in T],
        '22': [frozenset(x) | frozenset(y) for x in combinations(Q, 2) for y in combinations(T, 2)],
        '21': [frozenset(x) | {t} for x in combinations(Q, 2) for t in T],
        '12': [frozenset({q}) | frozenset(y) for q in Q for y in combinations(T, 2)],
    }


def existe(n, m, cuentas):
    """cuentas: lista de (tipo, cantidad). Devuelve una lista de rectas o None."""
    cand = candidatas(n, m)
    orden = [(k, c) for k, c in cuentas if c > 0]

    def rec(i, desde, faltan, elegidas, pares):
        if i == len(orden):
            return list(elegidas)
        k, _ = orden[i]
        if faltan == 0:
            return rec(i + 1, 0, orden[i + 1][1] if i + 1 < len(orden) else 0, elegidas, pares)
        L = cand[k]
        for j in range(desde, len(L) - faltan + 1):
            P = {frozenset(p) for p in combinations(sorted(L[j]), 2)}
            if P & pares:
                continue
            r = rec(i, j + 1, faltan - 1, elegidas + [L[j]], pares | P)
            if r is not None:
                return r
        return None

    if not orden:
        return []
    return rec(0, 0, orden[0][1], [], set())


def main():
    t0 = time.time()
    m = 2
    total, sin = 0, []
    for n in range(4, 2 * m + 4):
        for v in nu.region(n, m):
            _, _, H3, C, H, V = v
            total += 1
            r = existe(n, m, [('22', C), ('31', H3), ('12', V), ('21', H)])
            if r is None:
                sin.append(v)
            else:
                for L1, L2 in combinations(r, 2):
                    assert len(L1 & L2) <= 1
    print(f'm=2, 4 <= n <= 7: {total} vectores en mi región; {len(sin)} sin estructura de rectas mixtas: '
          f'{sin} ({time.time() - t0:.1f} s)', flush=True)


if __name__ == '__main__':
    main()
