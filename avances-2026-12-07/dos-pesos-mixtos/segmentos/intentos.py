"""Dos intentos fallidos para el cono n <= 2m + 3 (INDUCCION.md, §5).

Modos:
  python3 intentos.py filas m ...     bajar por filas, por columnas o por bloques genéricos
  python3 intentos.py facetas m ...   facetas del aporte por columna de los bloques genéricos

filas: para cada vector de R_m(n) con 4 <= n <= 2m + 3, prueba estas reducciones.
  - fila nula arriba: (n, m - 1, H3, C, H, V);
  - franja de t celdas a sobre una fila nula: (n, m - 2, H3, C, H, V - t), con t <= n;
  - terna, par o columna nula del Lema 3;
  - un bloque genérico de ancho k <= 4 a la izquierda: (n - k, m, ...).
Cuenta los vectores sin ninguna reducción que caiga en la región.
Las filas y las franjas se agregan arriba de cualquier cuadrícula sin romperla.

facetas: arma los puntos c / k, con c el conteo (#2w, #(w+a), #a, #w) de un bloque
genérico de ancho k <= 4. Calcula la cápsula convexa con scipy y lista sus facetas.
"""
import sys
import time
from fractions import Fraction
from math import gcd

import induccion as ind
import bloques as bq

R = ind.en_region


def uniformes(v):
    n, m, H3, C, H, V = v
    out = []
    if m - 1 >= 2 and R((n, m - 1, H3, C, H, V)):
        out.append('fila nula')
    if m - 2 >= 2 and any(R((n, m - 2, H3, C, H, V - t)) for t in range(0, min(n, V) + 1)):
        out.append('franja')
    if R((n - 3, m, H3 - m, C, H, V)):
        out.append('terna')
    if R((n - 2, m, H3, C, H - m, V)):
        out.append('par')
    if R((n - 1, m, H3, C, H, V)):
        out.append('columna nula')
    return out


def modo_filas(ms):
    for m in ms:
        t0 = time.time()
        gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
        tot = sin_u = sin_b = 0
        hist, ejemplos = {}, []
        for n in range(4, 2 * m + 4):
            for v in ind.region(n, m):
                tot += 1
                if uniformes(v):
                    continue
                sin_u += 1
                _, _, H3, C, H, V = v
                if any(n - k >= 4 and R((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W)))
                       for k, (D, W, a, w) in gen):
                    continue
                sin_b += 1
                hist[n] = hist.get(n, 0) + 1
                if len(ejemplos) < 5:
                    ejemplos.append(v)
        print(f'filas m={m}: {tot} vectores del cono; {sin_u} sin fila, franja, terna, par ni columna; '
              f'{sin_b} tampoco con bloques genéricos ({time.time() - t0:.0f} s)', flush=True)
        print(f'   por n {dict(sorted(hist.items()))}; ejemplos {ejemplos}', flush=True)


def primitivo(v):
    fr = [Fraction(x).limit_denominator(60) for x in v]
    den = 1
    for f in fr:
        den = den * f.denominator // gcd(den, f.denominator)
    iv = [int(f * den) for f in fr]
    g = 0
    for x in iv:
        g = gcd(g, abs(x))
    return tuple(x // g for x in iv) if g else tuple(iv)


def modo_facetas(ms):
    import numpy as np
    from scipy.spatial import ConvexHull
    for m in ms:
        pts = set()
        for k in range(1, 5):
            for c in bq.Familia(bq.GEN, m, 0, k, False).conteos:
                pts.add(tuple(Fraction(x, k) for x in c))
        h = ConvexHull(np.array([[float(x) for x in p] for p in pts]))
        fac = set()
        for eq in h.equations:
            iv = primitivo(eq[:4] / max(abs(eq[:4])))
            fac.add((iv, max(sum(Fraction(a) * b for a, b in zip(iv, p)) for p in pts)))
        print(f'facetas m={m}: {len(pts)} puntos, {len(fac)} facetas (#2w, #(w+a), #a, #w por columna)', flush=True)
        for iv, rhs in sorted(fac):
            print(f'   {iv} <= {rhs}', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    ms = [int(x) for x in sys.argv[2:]]
    if modo == 'filas':
        modo_filas(ms)
    elif modo == 'facetas':
        modo_facetas(ms)
    else:
        print(__doc__)
