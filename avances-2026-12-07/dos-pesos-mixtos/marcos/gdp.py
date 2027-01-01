"""G_m(n): vectores (H3, C, H, V) con H3, C >= 1 y H, V >= 0 que tienen cuadrícula relajada única.
Programación dinámica exacta por columnas, igual a induccion.dp_capas, sin topes.
Guarda solo la capa actual. Uso: python3 gdp.py m n [n ...]  (escribe G_m{m}_n{n}.npy)"""
import os, sys, time
sys.dont_write_bytecode = True
SEG = os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'segmentos')
sys.path.insert(0, SEG)
import numpy as np
import induccion as ind

AQUI = os.path.dirname(os.path.abspath(__file__))


def estados_finales(n, m):
    """(col, #2w, #(w+a), #a) -> bits de #w, en la última columna."""
    est = {}
    for col in ind.columnas(n, m, 0):
        nD, nW, na, nw = ind.cuenta(col)
        k = (col, nD, nW, na)
        est[k] = est.get(k, 0) | (1 << nw)
    for j in range(1, n):
        datos = [(c, ind.cuenta(c)) for c in ind.columnas(n, m, j)]
        compat = {}
        nuevo = {}
        for (prev, nD, nW, na), bits in est.items():
            if prev not in compat:
                compat[prev] = [(c, cc) for c, cc in datos if ind.compatibles(n, m, j, prev, c)]
            for c, (dD, dW, da, dw) in compat[prev]:
                k = (c, nD + dD, nW + dW, na + da)
                nuevo[k] = nuevo.get(k, 0) | (bits << dw)
        est = nuevo
    return est


def G(n, m):
    """Arreglo (N, 4) de (H3, C, H, V) con cuadrícula relajada, H3, C >= 1, H, V >= 0."""
    f = os.path.join(AQUI, 'G', f'G_m{m}_n{n}.npy')
    if os.path.exists(f):
        return np.load(f)
    est = estados_finales(n, m)
    out = set()
    for (c, nD, nW, na), bits in est.items():
        if nD < 1 or nW < 1 or na < nW:
            continue
        if not all(ind.pura(n, m, n - 1, i, c, None) for i in range(m)):
            continue
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1 and nw - nD - nW >= 0:
                out.add((nD, nW, nw - nD - nW, na - nW))
            nw += 1
    arr = np.array(sorted(out), dtype=np.int32).reshape(-1, 4)
    os.makedirs(os.path.join(AQUI, 'G'), exist_ok=True)
    np.save(f, arr)
    return arr


if __name__ == '__main__':
    m = int(sys.argv[1])
    for a in sys.argv[2:]:
        n = int(a)
        t = time.time()
        g = G(n, m)
        print(f'G m={m} n={n}: {len(g)} vectores ({time.time() - t:.1f} s)', flush=True)
