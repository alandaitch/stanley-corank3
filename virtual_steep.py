"""Esquema explicito 'empinado con un hueco' para pilas virtuales alternadas.

GG_c = sum_{L != L0} C(|L| - c, 2). Exceso G(s,c) = cantidad de celdas sobre el nivel c en la fila s.
Formula: u_c = minimo u con T(u) >= GG_c. Hueco r_c = T(u_c) - GG_c.
G(s,c) = (u_c + 1 - s)^+ - [s <= r_c].  G(s,0) = n - s.
El script chequea si el resultado es una pila valida (filas = particiones) y la verifica completa.
"""
import sys
from math import comb, isqrt
from virtual_check import verify_rows, nested_rows


def tri_root_up(x):
    u = (isqrt(8 * x + 1) - 1) // 2
    while u * (u + 1) // 2 < x:
        u += 1
    return u


def steep(n, sizes, f):
    """Devuelve (filas, motivo). filas = None si el esquema no da particiones."""
    rest = list(sizes)
    rest.remove(f)            # f debe ser el tamano de una recta: la recta final
    k = n - f
    C = max(rest) - 1 if rest else 0
    GG = [sum(comb(K - c, 2) for K in rest if K - c >= 2) for c in range(0, C + 2)]
    G = [[0] * (C + 2) for _ in range(k)]
    for c in range(1, C + 1):
        u = tri_root_up(GG[c])
        r = u * (u + 1) // 2 - GG[c]
        if u > k - 1:
            return None, "u_c mayor que k-1 en c=%d" % c
        for s in range(1, k + 1):
            G[s - 1][c] = max(0, u + 1 - s) - (1 if s <= r else 0)
    rows = []
    for s in range(1, k + 1):
        G[s - 1][0] = n - s
        N = [G[s - 1][c - 1] - G[s - 1][c] for c in range(1, C + 2)]
        if any(N[i] < N[i + 1] for i in range(len(N) - 1)) or N[-1] < 0 or min(N) < 0:
            return None, "fila %d no es particion: N=%s" % (s, N)
        row = [sum(1 for v in N if v > i) for i in range(N[0])]
        rows.append(row)
    return rows, "ok"


if __name__ == "__main__":
    from virtual_rules import dists_catalog
    for m in (8, 9, 10):
        seen = dists_catalog(m)
        ok = 0
        bad = []
        for sizes in seen:
            K = sizes[0]
            rows, why = steep(m, sizes, K)
            if rows is None:
                bad.append(([x for x in sizes if x > 2], why))
                continue
            assert nested_rows(rows), ("no anidada", sizes)
            verify_rows(m, sizes, rows)
            ok += 1
        print("puntos", m, "| distribuciones", len(seen), "| esquema valido:", ok, "| falla:", len(bad))
        for b in bad[:8]:
            print("    ", b)
