"""Lema 3 de INDUCCION por fuerza bruta, con mi región y mi h3max.

Para cada n de nmin a nmax y cada vector de R_m(n), aplica la regla del Lema 3:
  (i) H3 >= m + 1: quita una terna; (ii) H3 <= m y H >= m: quita un par;
  (iii) H3 <= m y H <= m - 1: quita una columna.
Controla que el vector reducido esté en R_m(n - k). Guarda el margen mínimo de
cada condición del vector reducido.
Lema 8 en números: sea X el conjunto que descarta el Lema 6 (carga nm, V = 0 y
H3 > m o(n)). Cuenta los vectores de X. Exige que ningún vector fuera de X tenga su
reducido en X.

Uso:
  python3 lema3.py m nmin nmax           (nmin >= 2m + 4: el lema)
  python3 lema3.py m nmin nmax cono      (n < 2m + 4: solo cuenta fallas)
"""
import functools
import sys
import time
from math import comb

import nucleo as nu

h3 = nu.h3_por_tabla()      # una tabla por (n, m); da lo mismo que nu.h3max_dp


def margenes(v):
    """Holguras de (b) a (f); None si (a) falla o h3max no está definido."""
    n, m, H3, C, H, V = v
    if not (n >= 4 and H3 >= 1 and C >= 1 and H >= 0 and V >= 0):
        return None
    hm = h3(n, m, C, V)
    if hm is None:
        return None
    return {'b': comb(m, 2) - C - V,
            'c': n * (m // 2) - 2 * C - V,
            'd': comb(n, 2) - 3 * H3 - C - H,
            'e': n * m - 3 * H3 - 4 * C - 2 * H - 2 * V,
            'f': hm - H3}


def reducir(v):
    n, m, H3, C, H, V = v
    if H3 >= m + 1:
        return 'terna', (n - 3, m, H3 - m, C, H, V)
    if H >= m:
        return 'par', (n - 2, m, H3, C, H - m, V)
    return 'cero', (n - 1, m, H3, C, H, V)


def vectores(n, m):
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            if 2 * C + V > n * (m // 2):
                continue
            hm = h3(n, m, C, V)
            if hm is None:
                continue
            for H3 in range(1, hm + 1):
                Hmax = min(comb(n, 2) - C - 3 * H3, (n * m - 4 * C - 2 * V - 3 * H3) // 2)
                for H in range(0, Hmax + 1):
                    yield (n, m, H3, C, H, V)


def main(m, n0, n1, cono=False):
    total, fallas = 0, 0
    en_X, ambos, lema8 = 0, 0, 0
    minimo = {}
    for n in range(n0, n1 + 1):
        t0 = time.time()
        cuenta, malas = 0, 0
        for v in vectores(n, m):
            assert nu.en_region(v, h3), v
            paso, w = reducir(v)
            mg = margenes(w)
            cuenta += 1
            xv, xw = nu.lema6(v), nu.lema6(w)
            en_X += xv
            ambos += xv and xw
            if xw and not xv:
                lema8 += 1
                print('FALLA DEL LEMA 8', v, paso, w, flush=True)
            if mg is None or min(mg.values()) < 0:
                malas += 1
                if not cono:
                    print('FALLA', v, paso, w, mg, flush=True)
                continue
            for k, x in mg.items():
                if x < minimo.get(k, (10 ** 9,))[0]:
                    minimo[k] = (x, v, paso)
        total += cuenta
        fallas += malas
        if cono:
            print(f'm={m} n={n}: {cuenta} vectores, {malas} reducidos fuera de la región', flush=True)
        elif n == n1 or n - n0 < 3:
            print(f'm={m} n={n}: {cuenta} vectores ({time.time() - t0:.1f} s)', flush=True)
    print(f'm={m}, {n0} <= n <= {n1}: {total} vectores, {fallas} reducidos fuera de la región', flush=True)
    print(f'  Lema 8: {en_X} vectores en X; {ambos} con el reducido también en X; '
          f'{lema8} fuera de X con el reducido en X', flush=True)
    if not cono:
        for k in sorted(minimo):
            x, v, paso = minimo[k]
            print(f'  margen mínimo de ({k}) en el reducido: {x}, en {v} ({paso})', flush=True)


if __name__ == '__main__':
    m, n0, n1 = map(int, sys.argv[1:4])
    main(m, n0, n1, cono=len(sys.argv) > 4)
