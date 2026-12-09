# Control de la fórmula de acc(F) contra la columna construida.
# Uso: python3 acceso.py MMAX
# Para toda F = (c, v, z) con 3c + 2v + z = m <= MMAX compara la fórmula de la §1
# con la definición (menor b con la fila 3b nula; una fila que no existe no es nula).
# Controla también la Observación de la §2: con v >= 3 vale acc(F) = c + 1 < floor(m/3).
import sys
from collections import Counter
import lib_r as L


def main():
    mmax = int(sys.argv[1])
    tot, clases = 0, Counter()
    for m in range(1, mmax + 1):
        for c in range(m // 3 + 1):
            for v in range((m - 3 * c) // 2 + 1):
                z = m - 3 * c - 2 * v
                col = L.columna(c, v, z)
                assert len(col) == m
                a1 = L.acc_def(col)
                a2 = L.acc_formula(c, v, z)
                assert a1 == a2, (m, c, v, z, a1, a2)
                if v >= 3:
                    assert a1 == c + 1 < m // 3, ('observación', m, c, v, z)
                tot += 1
                clases['c' if a1 == c else ('c+1' if a1 == c + 1 else 'inf')] += 1
    print('m <=', mmax, 'columnas', tot, 'coinciden', tot, dict(clases))


if __name__ == '__main__':
    main()
