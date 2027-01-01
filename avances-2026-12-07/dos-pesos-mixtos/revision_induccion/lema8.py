"""Lema 8 de INDUCCION y los ocho vectores que la base de m = 12 excluye, con mi código.

No usa segmentos/. X es el conjunto que descarta el Lema 6: carga nm, V = 0 y
H3 > m o(n), con o(n) el mayor entero <= n/3 con la paridad de n (nucleo.lema6).

Modos:
  python3 lema8.py o
      o(n) por fuerza bruta, contra nucleo.o_de. Controla o(n) = o(n - 3) + 1 con
      3 <= n <= 3000, y o(n) >= 1 con n >= 6.
  python3 lema8.py vectores
      Los ocho excluidos (25, 12, 88, C, 18 - 2C, 0) y los nueve (25, 12, 87, C, 19 - 2C, 0):
      región, h3max, carga, o, mo, Lema 6 y cota (g) del Lema 7 (con mi lema7.py).
      También sus vectores previos por el caso (i) del Lema 3, con n = 28.
      Por último, los 30 vectores de X con n = 25, por la fórmula de la §14.
  python3 lema8.py base mmax
      Para 2 <= m <= mmax y 2m + 1 <= n <= 2m + 3, cuenta los vectores de mi región en X.
      El paso del Lema 3 llega a esos n.
  python3 lema8.py formula
      Con n = 3k + 1 >= 2m + 1 y 3 <= m <= 12: h3max(n, m, C, 0) = mk - C, con 1 <= C <= m.
      Con eso, X corta R_m(n) en floor((m - 1)^2 / 4) vectores (REVISION_INDUCCION.md, §14).
  python3 lema8.py tabla mmax
      nucleo.h3max_tabla contra nucleo.h3max_dp: todo (n, C, V) con m <= mmax y
      4 <= n <= 40, y 300 casos al azar con m <= 12 y n <= 60.
"""
import random
import sys
import time
from math import comb

import nucleo as nu

h3 = nu.h3_por_tabla()
EXCLUIDOS_12 = [(25, 12, 88, C, 18 - 2 * C, 0) for C in range(1, 9)]
VECINOS_12 = [(25, 12, 87, C, 19 - 2 * C, 0) for C in range(1, 10)]


def carga(v):
    n, m, H3, C, H, V = v
    return 3 * H3 + 4 * C + 2 * H + 2 * V


def o_bruto(n):
    return max(k for k in range(-2, n + 1) if 3 * k <= n and (k - n) % 2 == 0)


def modo_o():
    for n in range(0, 3001):
        assert nu.o_de(n) == o_bruto(n), n
    for n in range(3, 3001):
        assert nu.o_de(n) == nu.o_de(n - 3) + 1, n
    for n in range(6, 3001):
        assert nu.o_de(n) >= 1, n
    print('o(n): nucleo.o_de coincide con la fuerza bruta con 0 <= n <= 3000; '
          'o(n) = o(n - 3) + 1 con 3 <= n <= 3000; o(n) >= 1 con 6 <= n <= 3000', flush=True)


def linea(v, con_g=False):
    n, m, H3, C, H, V = v
    hm = h3(n, m, C, V)
    g = ''
    if con_g:
        import lema7
        g = f'; cota (g): {"la cumple" if lema7.g_dp(v) else "la viola"}'
    return (f'{v}: en mi región: {"sí" if nu.en_region(v, h3) else "no"}; h3max = {hm}; '
            f'carga = {carga(v)}, nm = {n * m}; o = {nu.o_de(n)}, mo = {m * nu.o_de(n)}; '
            f'Lema 6: {"lo descarta" if nu.lema6(v) else "no lo descarta"}' + g)


def modo_vectores():
    print('Los ocho que la base de m = 12 excluye:', flush=True)
    for v in EXCLUIDOS_12:
        print('  ' + linea(v, True), flush=True)
        assert nu.en_region(v, h3) and nu.lema6(v), v
    print('Sus nueve vecinos con H3 = 87 (z3 les halla cuadrícula):', flush=True)
    for v in VECINOS_12:
        print('  ' + linea(v, True), flush=True)
        assert nu.en_region(v, h3) and not nu.lema6(v), v
    print('Los previos por el caso (i) del Lema 3, con n = 28:', flush=True)
    for v in EXCLUIDOS_12 + VECINOS_12:
        n, m, H3, C, H, V = v
        p = (n + 3, m, H3 + m, C, H, V)
        print('  ' + linea(p), flush=True)
    import lema7
    X25 = [(25, 12, 84 + 2 * i, C, 24 - 3 * i - 2 * C, 0) for i in range(1, 6) for C in range(1, 13 - 2 * i)]
    assert all(nu.en_region(v, h3) and nu.lema6(v) for v in X25)
    cumplen = sum(lema7.g_dp(v) for v in X25)
    print(f'Los {len(X25)} vectores de X con n = 25, por la fórmula: todos en mi región y en X; '
          f'{cumplen} cumplen la cota (g). Por H3: ' +
          ', '.join(f'{84 + 2 * i}: {sum(1 for v in X25 if v[2] == 84 + 2 * i)}' for i in range(1, 6)), flush=True)


def modo_base(mmax):
    t0 = time.time()
    for m in range(2, mmax + 1):
        partes = []
        for n in range(2 * m + 1, 2 * m + 4):
            tam, en_X, ej = 0, 0, []
            for v in nu.region_iter(n, m, h3):
                tam += 1
                if nu.lema6(v):
                    en_X += 1
                    if len(ej) < 2:
                        ej.append(v)
            partes.append(f'n={n}: {en_X} de {tam}' + (f', por ejemplo {ej}' if ej else ''))
        print(f'm={m}: vectores de mi región en X; ' + '; '.join(partes) + f' ({time.time() - t0:.0f} s)',
              flush=True)


def modo_formula():
    casos = 0
    for m in range(3, 13):
        for n in range(2 * m + 1, 61):
            if n % 3 != 1:
                continue
            k = (n - 1) // 3
            for C in range(1, m + 1):
                assert h3(n, m, C, 0) == m * k - C, (n, m, C)
                casos += 1
    print(f'h3max(3k + 1, m, C, 0) = mk - C en {casos} casos: 3 <= m <= 12, 2m + 1 <= n <= 60, '
          f'n = 1 (mod 3), 1 <= C <= m', flush=True)


def modo_tabla(mmax):
    t0 = time.time()
    k = 0
    for m in range(2, mmax + 1):
        K = comb(m, 2)
        for n in range(4, 41):
            for C in range(0, K + 1):
                for V in range(0, K + 1):
                    assert h3(n, m, C, V) == nu.h3max_dp(n, m, C, V), (n, m, C, V)
                    k += 1
    rng = random.Random(11)
    for _ in range(300):
        m = rng.randrange(2, 13)
        n = rng.randrange(4, 61)
        K = comb(m, 2)
        C = rng.randrange(0, K + 1)
        V = rng.randrange(0, K + 1 - C)
        assert h3(n, m, C, V) == nu.h3max_dp(n, m, C, V), (n, m, C, V)
        k += 1
    print(f'h3max_tabla = h3max_dp en {k} casos: todo (n, C, V) con m <= {mmax} y 4 <= n <= 40, '
          f'y 300 al azar con m <= 12 y n <= 60 ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'o':
        modo_o()
    elif modo == 'vectores':
        modo_vectores()
    elif modo == 'base':
        modo_base(int(sys.argv[2]))
    elif modo == 'formula':
        modo_formula()
    elif modo == 'tabla':
        modo_tabla(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
