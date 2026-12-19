"""Lema 6 de INDUCCION y la cota (f) con los h_t, con mi código. No usa segmentos/.

Modos:
  python3 lema6.py cotas
      Para los tres vectores de E: mi región, las holguras de (b) a (f), la carga, o y mo.
      Calcula h3max sin los h_t y con ellos. Cada cota sale de dos modos:
      programación dinámica sobre los puntos de T y recorrido de multiconjuntos con poda.
  python3 lema6.py lista mmax
      Para 2 <= m <= mmax y 4 <= n <= 2m + 3, lista los vectores de R_m(n) con V = 0,
      carga nm y H3 > mo. El Lema 6 los descarta. Cuenta también cuántos de ellos
      violan la cota (f) con los h_t.

Notación del Lema 1, (f): por cada t de T hay h_{3,t} rectas (3,1), c_t rectas (2,2),
h_t rectas (2,1) y v_t rectas (1,2). Cumplen 3h_{3,t} + 2c_t + 2h_t + v_t <= n y
c_t + v_t <= m - 1. Las sumas son H3, 2C, H y 2V.
"""
import functools
import sys
import time
from math import comb

import nucleo as nu

E = [(19, 10, 54, 5, 4, 0), (19, 10, 54, 6, 2, 0), (10, 9, 7, 17, 0, 0)]


def o_de(n):
    """Mayor entero <= n/3 con la paridad de n."""
    k = n // 3
    if (n - k) % 2:
        k -= 1
    return k


def carga(v):
    n, m, H3, C, H, V = v
    return 3 * H3 + 4 * C + 2 * H + 2 * V


def opciones(n, m, con_h):
    """Ternas (c, v, h) admisibles para un punto t. Sin los h_t, h vale 0."""
    return [(c, v, h) for c in range(m) for v in range(m - c) for h in range(n + 1 if con_h else 1)
            if 2 * c + 2 * h + v <= n]


@functools.lru_cache(None)
def cota_dp(n, m, C, H, V, con_h):
    """Máximo de sum_t floor((n - 2c_t - 2h_t - v_t)/3), por programación dinámica sobre t."""
    Hs = H if con_h else 0
    mejor = {(0, 0, 0): 0}
    for _ in range(m):
        sig = {}
        for (sc, sv, sh), x in mejor.items():
            for c, v, h in opciones(n, m, con_h):
                k = (sc + c, sv + v, sh + h)
                if k[0] > 2 * C or k[1] > 2 * V or k[2] > Hs:
                    continue
                y = x + (n - 2 * c - 2 * h - v) // 3
                if sig.get(k, -1) < y:
                    sig[k] = y
        mejor = sig
    return mejor.get((2 * C, 2 * V, Hs))


def cota_poda(n, m, C, H, V, con_h):
    """La misma cota por recorrido de multiconjuntos de m ternas, con poda por las sumas."""
    ops = opciones(n, m, con_h)
    Hs = H if con_h else 0
    mejor = [None]

    def rec(k, desde, sc, sv, sh, x):
        if k == 0:
            if sc == 0 and sv == 0 and sh == 0 and (mejor[0] is None or x > mejor[0]):
                mejor[0] = x
            return
        if sc > 2 * (m - 1) * k or sv > (m - 1) * k or sh > n * k:
            return
        for i in range(desde, len(ops)):
            c, v, h = ops[i]
            if c <= sc and v <= sv and h <= sh:
                rec(k - 1, i, sc - c, sv - v, sh - h, x + (n - 2 * c - 2 * h - v) // 3)

    rec(m, 0, 2 * C, 2 * V, Hs, 0)
    return mejor[0]


def holguras(v):
    n, m, H3, C, H, V = v
    return {'b': comb(m, 2) - C - V,
            'c': n * (m // 2) - 2 * C - V,
            'd': comb(n, 2) - 3 * H3 - C - H,
            'e': n * m - carga(v),
            'f': cota_dp(n, m, C, H, V, False) - H3}


def modo_cotas():
    t0 = time.time()
    for v in E:
        n, m, H3, C, H, V = v
        f0 = (cota_dp(n, m, C, H, V, False), cota_poda(n, m, C, H, V, False))
        f1 = (cota_dp(n, m, C, H, V, True), cota_poda(n, m, C, H, V, True))
        assert f0[0] == f0[1] and f1[0] == f1[1], ('los dos cálculos difieren', v, f0, f1)
        assert f0[0] == nu.h3max_dp(n, m, C, V), ('h3max de nucleo difiere', v)
        print(f'{v}: en mi región: {nu.en_region(v)}; holguras {holguras(v)}', flush=True)
        print(f'   carga {carga(v)}, nm = {n * m}; o = {o_de(n)}, mo = {m * o_de(n)}; '
              f'cota (f) sin h_t: {f0[0]}; con h_t: {f1[0]}; H3 = {H3}', flush=True)
    print(f'cotas: la programación dinámica y el recorrido con poda coinciden ({time.time() - t0:.1f} s)',
          flush=True)


def modo_lista(mmax):
    t0 = time.time()
    total, total_f = 0, 0
    for m in range(2, mmax + 1):
        hallados = []
        for n in range(4, 2 * m + 4):
            o = o_de(n)
            for C in range(1, comb(m, 2) + 1):
                for H in range(0, n * m):
                    resto = n * m - 4 * C - 2 * H
                    if resto < 3 or resto % 3:
                        continue
                    v = (n, m, resto // 3, C, H, 0)
                    if v[2] > m * o and nu.en_region(v):
                        hallados.append(v)
        total += len(hallados)
        con_f = sum(1 for v in hallados if cota_dp(v[0], m, v[3], v[4], 0, True) < v[2])
        total_f += con_f
        print(f'm={m}: {len(hallados)} vectores de la región con V = 0, carga nm y H3 > mo; '
              f'{con_f} violan la cota (f) con los h_t: {hallados}', flush=True)
    print(f'lista: {total} vectores en total; {total_f} violan la cota (f) con los h_t '
          f'({time.time() - t0:.1f} s)', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'cotas':
        modo_cotas()
    elif sys.argv[1] == 'lista':
        modo_lista(int(sys.argv[2]))
    else:
        print(__doc__)
