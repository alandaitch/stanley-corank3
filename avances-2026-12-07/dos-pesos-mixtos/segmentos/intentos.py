"""Intentos fallidos para el cono n <= 2m + 3 (INDUCCION.md, §5).

Modos:
  python3 intentos.py filas m ...     bajar por filas, por columnas o por bloques genéricos
  python3 intentos.py facetas m ...   facetas del aporte por columna de los bloques genéricos
  python3 intentos.py anchos m n1,n2,... KG KF
                                      vectores sin descomponer con genéricos de ancho <= KG
                                      y finales de ancho <= KF
  python3 intentos.py z3 n,m,H3,C,H,V  busca con z3 una cuadrícula relajada (unidades de G_Q^0)
                                      y otra con unidades de G_Q^0 y de G_T^0
  python3 intentos.py cota_f v1 v2 ...  cota (f) con y sin las rectas (2,1); cada v es n,m,H3,C,H,V

filas: para cada vector de R_m(n) con 4 <= n <= 2m + 3, prueba estas reducciones.
  - fila nula arriba: (n, m - 1, H3, C, H, V);
  - franja de t celdas a sobre una fila nula: (n, m - 2, H3, C, H, V - t), con t <= n;
  - terna, par o columna nula del Lema 3;
  - un bloque genérico de ancho k <= 4 a la izquierda: (n - k, m, ...).
Cuenta los vectores sin ninguna reducción que caiga en la región.
Las filas y las franjas se agregan arriba de cualquier cuadrícula sin romperla.

facetas: arma los puntos c / k, con c el conteo (#2w, #(w+a), #a, #w) de un bloque
genérico de ancho k <= 4. Calcula la cápsula convexa con scipy y lista sus facetas.

anchos: repite la mochila de bloques.py con otros anchos. Solo lista los vectores
sin descomponer; no arma cuadrículas. Más bloques no quitan descomposiciones: basta
mirar los n donde bloques.py dejó vectores sin descomponer.

z3: corre mezcla.relajado_q y mezcla.relajado. El segundo admite también (R3″).
Controla con mezcla.verifica_grilla cada cuadrícula hallada.

cota_f: la prueba del Lema 1, (f), da 3h_{3,t} + 2c_t + 2h_t + v_t <= n para cada t.
La cota (f) de la región descarta los h_t. Este modo calcula también la cota con ellos:
el máximo de sum_t floor((n - 2c_t - 2h_t - v_t)/3), con sum_t h_t = H.
"""
import sys
import time
from fractions import Fraction
from functools import lru_cache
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


def modo_anchos(m, ns, KG, KF):
    import numpy as np
    t0 = time.time()
    K = m * (m - 1) // 2
    nmax = max(ns)
    dims = (m * (nmax // 3) + 2, K + 1, K + 1, nmax * m // 2 + 2)
    dentro = lambda c: all(0 <= c[x] < dims[x] for x in range(4))
    gen = {k: bq.Familia(bq.GEN, m, 0, k, False) for k in range(1, KG + 1)}
    lista = []
    for k in range(1, KG + 1):
        ut = set(gen[k].conteos)
        for k1 in range(1, k // 2 + 1):
            ut -= {bq.suma(p, q) for p in gen[k1].conteos for q in gen[k - k1].conteos}
        lista += [(k, c) for c in sorted(ut) if dentro(c)]
    print(f'anchos m={m} KG={KG} KF={KF}: {len(lista)} bloques genéricos útiles ({time.time() - t0:.0f} s)',
          flush=True)
    alc = [np.zeros(dims, dtype=bool) for _ in range(nmax)]
    alc[0][0, 0, 0, 0] = True
    for w in range(1, nmax):
        for k, c in lista:
            if k <= w:
                a0, a1, a2, a3 = c
                alc[w][a0:, a1:, a2:, a3:] |= alc[w - k][:dims[0] - a0, :dims[1] - a1, :dims[2] - a2, :dims[3] - a3]
    for n in ns:
        fin = {kt: [c for c in bq.Familia(n, m, n - kt, kt, True).conteos if dentro(c)]
               for kt in range(2, min(KF, n) + 1)}
        quien = np.zeros(dims, dtype=bool)
        for kt in (2, 3):
            for c in fin.get(kt, []):
                a0, a1, a2, a3 = c
                quien[a0:, a1:, a2:, a3:] |= alc[n - kt][:dims[0] - a0, :dims[1] - a1, :dims[2] - a2, :dims[3] - a3]
        fallan = []
        for v in ind.region(n, m):
            _, _, H3, C, H, V = v
            obj = (H3, C, C + V, H3 + C + H)
            if dentro(obj) and quien[obj]:
                continue
            ok = any(dentro(r) and alc[n - kt][r]
                     for kt in range(4, min(KF, n) + 1) for c in fin[kt]
                     for r in [tuple(o - x for o, x in zip(obj, c))])
            if not ok:
                fallan.append(v)
        print(f'anchos m={m} n={n}: {len(fallan)} sin descomponer {fallan} ({time.time() - t0:.0f} s)', flush=True)


def verifica_con_t(n, m, filas, UT):
    """Copia de mezcla.verifica_grilla con (R3′) en toda w de abajo con j <= n - 3,
    y con (R3″): una a en (n - 1, i), con i <= m - 3 e i en UT, es pura."""
    from collections import Counter
    import mezcla as mz
    D = lambda j, i: mz.TIP[filas[i][j]]
    K = {j for j in range(n) if filas[m - 1][j] == 2 and j <= n - 3}
    for i in range(m):
        for j in range(n):
            al, be = D(j, i)
            A, B = n - 1 - j - al, m - 1 - i - be
            assert A >= 0 and A + B >= 0, ('altura', j, i)
            if j == n - 1:
                assert (al, be) in ((0, 0), (0, 1)), ('R4', j, i)
            if i == m - 1:
                assert (al, be) in ((0, 0), (1, 0), (2, 0)), ('R5', j, i)
                if (al, be) == (2, 0):
                    assert j <= n - 3 and j not in K, ('R5, 2w', j)
            if j + 1 < n:
                assert mz.le0(al - D(j + 1, i)[0] - 1, be - D(j + 1, i)[1]), ('R1', j, i)
            if i + 1 < m:
                assert mz.le0(al - D(j, i + 1)[0], be - D(j, i + 1)[1] - 1), ('R2', j, i)
            if (al, be) != (0, 0) and (A, B) != (0, 0):
                assert ((j + 1 < n and D(j + 1, i) == (al - 1, be))
                        or (i + 1 < m and D(j, i + 1) == (al, be - 1))
                        or (i == m - 1 and (al, be) == (1, 0) and j in K)
                        or (j == n - 1 and (al, be) == (0, 1) and i <= m - 3 and i in UT)), ('R3', j, i)
    return Counter(filas[i][j] for i in range(m) for j in range(n))


def modo_z3(v):
    import mezcla as mz
    n, m = v[0], v[1]
    t0 = time.time()
    r, dat = mz.relajado_q(*v, tope=3600000)
    print(f'z3 {v}: cuadrícula relajada con unidades de G_Q^0: {r} ({time.time() - t0:.0f} s)', flush=True)
    if r == 'sat':
        ind.controla(v, dat[2])
        print('   controlada:', ';'.join(''.join(map(str, f)) for f in dat[2]), flush=True)
    t0 = time.time()
    r, dat = mz.relajado(*v, tope=3600000)
    print(f'z3 {v}: con unidades de G_Q^0 y de G_T^0: {r} ({time.time() - t0:.0f} s)', flush=True)
    if r == 'sat':
        uq, c2w, ut, filas = dat
        mz.verifica_conteo(verifica_con_t(n, m, filas, set(ut)), v)
        print(f'   controlada; filas con unidad de G_T^0: {sorted(ut)}', flush=True)
        print('  ', ';'.join(''.join(map(str, f)) for f in filas), flush=True)


def h3max_con_h(n, m, C, H, V):
    """Máximo de sum_t floor((n - 2c_t - 2h_t - v_t)/3) sobre m puntos de T.

    Corre sobre enteros c_t, h_t, v_t >= 0 con sum c_t = 2C, sum h_t = H, sum v_t = 2V,
    c_t + v_t <= m - 1 y 2c_t + 2h_t + v_t <= n. Da None si no hay tales enteros.
    """
    @lru_cache(None)
    def f(k, c, h, v):
        if k == 0:
            return 0 if (c, h, v) == (0, 0, 0) else None
        mejor = None
        for ct in range(min(c, m - 1) + 1):
            for vt in range(min(v, m - 1 - ct) + 1):
                for ht in range(h + 1):
                    x = n - 2 * ct - 2 * ht - vt
                    if x < 0:
                        break
                    r = f(k - 1, c - ct, h - ht, v - vt)
                    if r is not None and (mejor is None or x // 3 + r > mejor):
                        mejor = x // 3 + r
        return mejor
    return f(m, 2 * C, H, 2 * V)


def modo_cota_f(vs):
    for v in vs:
        n, m, H3, C, H, V = v
        print(f'{v}: en la región: {R(v)}; cota (f): {ind.h3max(n, m, C, V)}; '
              f'cota (f) con las rectas (2,1): {h3max_con_h(n, m, C, H, V)}; H3 = {H3}', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'z3':
        modo_z3(tuple(int(x) for x in sys.argv[2].split(',')))
        sys.exit()
    if modo == 'cota_f':
        modo_cota_f([tuple(int(x) for x in a.split(',')) for a in sys.argv[2:]])
        sys.exit()
    if modo == 'anchos':
        modo_anchos(int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]), int(sys.argv[5]))
        sys.exit()
    ms = [int(x) for x in sys.argv[2:]]
    if modo == 'filas':
        modo_filas(ms)
    elif modo == 'facetas':
        modo_facetas(ms)
    else:
        print(__doc__)
