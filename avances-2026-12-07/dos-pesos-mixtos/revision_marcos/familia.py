"""Tarea 1 y 3: aritmética de la Proposición B8 y del movimiento 6.

Uso: python3 -B familia.py MMAX
Controla, con 5 <= m <= MMAX:
  - |D_m| = j (j + 1) / 2, con j = floor((m - 3) / 2);
  - D_m dentro de R_m(2m + 1) y fuera de X (induccion.en_region);
  - la cota de carga de un marco, para todo 1 <= h <= m - 1 y 0 <= k <= 2h;
  - v' = v - (H: m + 1) en R_m(2m - 1) \\ X, con holgura s + 2.
Con m = 3 y 4 controla que D_m es vacío.
"""
import sys

from comun import carga, holgura, en_X, familia_D, ind


def cota_marco(m, h, k, V):
    """Cota de la carga de una cuadrícula con un 2w, 1 + V celdas a y un marco (h, k)."""
    return 3 + 2 * V + 2 * (h * (k // 2) + (m - 1 - h) * m + 2 * m - 1)


def main(mmax):
    for m in (3, 4):
        assert familia_D(m) == [], m
    print('D_3 y D_4 vacíos')
    for m in range(5, mmax + 1):
        n = 2 * m + 1
        D = familia_D(m)
        j = (m - 3) // 2
        assert len(D) == j * (j + 1) // 2 >= 1, (m, len(D))
        peor = None
        for v in D:
            assert ind.en_region(v) and not en_X(v), v
            s, V = holgura(v), v[5]
            for h in range(1, m):
                for k in range(0, 2 * h + 1):
                    margen = carga(v) - cota_marco(m, h, k, V)
                    assert margen >= 1, (v, h, k)
                    peor = margen if peor is None else min(peor, margen)
            vp = (n - 2, m, 1, 1, v[4] - (m + 1), V)
            assert ind.en_region(vp) and not en_X(vp), vp
            assert holgura(vp) == s + 2
        print(f'm = {m}: |D_m| = {len(D)}, en R \\ X; margen mínimo de la cota = {peor}; '
              f"v' en R_m(2m - 1) \\ X con holgura s + 2")
    # h(m - h) >= m - 1
    for m in range(2, 200):
        assert all(h * (m - h) >= m - 1 for h in range(1, m))
    print('h (m - h) >= m - 1 con 1 <= h <= m - 1 y m < 200')


if __name__ == '__main__':
    main(int(sys.argv[1]))
