"""Regla voraz en parametros de disenos 2-(v, m, 1) y planos. Verificacion completa de cada pila.

El h-vector depende solo de v y m. El resultado vale para todo espacio lineal con esos tamanos de rectas.
Uso: python3 virtual_designs.py vmax
"""
import sys
from math import comb
from virtual_greedy import solve_greedy
from virtual_c import rows_from_chains
from virtual_check import verify_rows, nested_rows


def admissible(v, m):
    """Condiciones de divisibilidad de un diseno 2-(v, m, 1) y la cota de Fisher."""
    return (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0 and v >= m * m - m + 1


if __name__ == "__main__":
    vmax = int(sys.argv[1])
    tot = bad = 0
    for m in range(3, 15):
        done = []
        for v in range(m * m - m + 1, vmax + 1):
            if not admissible(v, m):
                continue
            lines = v * (v - 1) // (m * (m - 1))
            big = [m] * (lines - 1)
            M = solve_greedy(v, m, big)
            tot += 1
            if M is None:
                bad += 1
                print("FALLA: v=%d m=%d" % (v, m), flush=True)
                continue
            rows = rows_from_chains(v, M)
            assert nested_rows(rows)
            verify_rows(v, [m] * lines, rows)
            done.append(v)
        print("rectas de %d puntos | v verificados: %s" % (m, done), flush=True)
    print("parametros verificados:", tot, "| fallas:", bad)
