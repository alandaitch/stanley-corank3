"""Marcos: el movimiento universal más general de un paso.
La cuadrícula vieja (m - h filas, n - k columnas) va abajo a la derecha. El marco es el resto:
  - parte izquierda: k columnas genéricas de alto m;
  - parte de arriba: h filas sobre las n - k columnas viejas, solo 0 y a, cada a sobre un 0,
    y la fila h - 1 toda en 0 (está sobre la cuadrícula vieja).
La última columna de la parte izquierda debe admitir cualquier celda a su derecha en las filas
h a m - 1 (columna de corte). En las filas 0 a h - 1 su vecina es la columna k de la parte de
arriba, que se elige. Así esa columna puede llevar w con 0 a la derecha, o w + a con a a la derecha.
Contenido del marco: (dH3, dC, dH, dV) de la parte izquierda, más t celdas a arriba, con
f <= t <= M + (n - k - 1) floor(h/2). f y M: mínimo y máximo de a en la columna k.
Uso: python3 marcos.py m kmax   (escribe B/marco_m{m}_h{h}_k{k}.npy, filas dH3, dC, dH, dVizq, f, M)"""
import os, sys, time
sys.dont_write_bytecode = True
import numpy as np
import gdp2
import induccion as ind

GEN = 1000
AQUI = os.path.dirname(os.path.abspath(__file__))
TODO = 31


def fM(I, h):
    """Mínimo y máximo de a en la columna k, filas 0 a h - 1; None si no hay columna posible."""
    # estados: tipo de la fila anterior (0 o 1 = a); valor (min, max)
    INF = 10 ** 9
    est = {None: (0, 0)}
    for i in range(h):
        nuevo = {}
        for prev, (lo, hi) in est.items():
            for x in (0, 1):
                if not (I[i] >> x) & 1:
                    continue
                if i == h - 1 and x == 1:
                    continue
                if prev == 1 and x == 1:      # a sobre a: la de arriba no es pura
                    continue
                v = (lo + x, hi + x)
                if x in nuevo:
                    nuevo[x] = (min(nuevo[x][0], v[0]), max(nuevo[x][1], v[1]))
                else:
                    nuevo[x] = v
        est = nuevo
        if not est:
            return None
    # la a de la fila i pide 0 en la fila i + 1: ya controlado; la fila h - 1 es 0
    lo = min(v[0] for v in est.values())
    hi = max(v[1] for v in est.values())
    return lo, hi


def marcos(m, kmax):
    """(h, k) -> arreglo (N, 6): dH3, dC, dH, dVizq, f, M. h = 0 da los bloques genéricos (f = M = 0)."""
    falta = any(not os.path.exists(os.path.join(AQUI, 'B', f'marco_m{m}_h{h}_k{k}.npy'))
                for k in range(1, kmax + 1) for h in range(0, m - 1))
    if falta:
        cols = ind.columnas(GEN, m, 0)
        dat = [(c, gdp2.interfaz(GEN, m, 0, c), ind.cuenta(c)) for c in cols]
        est = {}
        for c, I, (nD, nW, na, nw) in dat:
            kk = (I, nD, nW, na)
            est[kk] = est.get(kk, 0) | (1 << nw)
        trans = {}
        for k in range(1, kmax + 1):
            if k > 1:
                nuevo = {}
                for (I, nD, nW, na), bits in est.items():
                    if I not in trans:
                        trans[I] = sorted({(I2,) + cc for c, I2, cc in dat if gdp2.admite(I, c)})
                    for (I2, dD, dW, da, dw) in trans[I]:
                        kk = (I2, nD + dD, nW + dW, na + da)
                        nuevo[kk] = nuevo.get(kk, 0) | (bits << dw)
                est = nuevo
            res = {h: set() for h in range(0, m - 1)}
            cacheFM = {}
            for (I, nD, nW, na), bits in est.items():
                ws = []
                nw = 0
                while bits >> nw:
                    if (bits >> nw) & 1:
                        ws.append(nw)
                    nw += 1
                for h in range(0, m - 1):
                    if any(I[i] != TODO for i in range(h, m)):
                        continue
                    if h == 0:
                        f, M = 0, 0
                    else:
                        key = (I[:h], h)
                        if key not in cacheFM:
                            cacheFM[key] = fM(I, h)
                        r = cacheFM[key]
                        if r is None:
                            continue
                        f, M = r
                    for nw in ws:
                        res[h].add((nD, nW, nw - nD - nW, na - nW, f, M))
            for h in range(0, m - 1):
                arr = np.array(sorted(res[h]), dtype=np.int32).reshape(-1, 6)
                np.save(os.path.join(AQUI, 'B', f'marco_m{m}_h{h}_k{k}.npy'), arr)
    return {(h, k): np.load(os.path.join(AQUI, 'B', f'marco_m{m}_h{h}_k{k}.npy'))
            for k in range(1, kmax + 1) for h in range(0, m - 1)}


if __name__ == '__main__':
    m, kmax = int(sys.argv[1]), int(sys.argv[2])
    t = time.time()
    M = marcos(m, kmax)
    print(f'm={m}: marcos por (h, k): ' + ', '.join(f'{hk}:{len(a)}' for hk, a in sorted(M.items()) if hk[1] in (1, 2, kmax)) +
          f' ({time.time() - t:.1f} s)', flush=True)
    # control: h = 0 coincide con los bloques genéricos
    import bloques2
    B = bloques2.contenidos(m, kmax)
    for k in range(1, kmax + 1):
        a = {tuple(r[:4]) for r in M[(0, k)].tolist()}
        b = {tuple(r) for r in B[k].tolist()}
        assert a == b, (m, k, len(a), len(b))
    print(f'm={m}: h = 0 coincide con los bloques genéricos', flush=True)
