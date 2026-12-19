"""G_m(n) con una DP exacta comprimida.
El estado guarda la "interfaz" de la columna: por fila, los tipos que admite la celda de la derecha.
La interfaz sale de (R1) y de la pureza de la columna. Dos columnas con la misma interfaz
admiten las mismas columnas siguientes. Así el estado se achica sin perder exactitud.
Uso: python3 gdp2.py m n [n ...]   (escribe G2/G_m{m}_n{n}.npy)"""
import os, sys, time
sys.dont_write_bytecode = True
SEG = os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'segmentos')
sys.path.insert(0, SEG)
import numpy as np
import induccion as ind
import mezcla as mz

HOR, resta = mz.HOR, mz.resta
AQUI = os.path.dirname(os.path.abspath(__file__))


def autopura(n, m, j, i, col):
    """Pureza de la celda (j, i) sin mirar a la derecha."""
    return ind.pura(n, m, j, i, col, None)


def interfaz(n, m, j, col):
    """Por fila, máscara de 5 bits con los tipos admitidos a la derecha."""
    out = []
    for i in range(m):
        t = col[i]
        ok = 0
        sp = autopura(n, m, j, i, col)
        r = resta(t, 1, 0)
        for u in range(5):
            if (t, u) in HOR and (sp or u == r):
                ok |= 1 << u
        out.append(ok)
    return tuple(out)


def admite(I, col):
    return all((I[i] >> col[i]) & 1 for i in range(len(col)))


def estados_finales(n, m, log=False):
    t0 = time.time()
    est = {}
    for col in ind.columnas(n, m, 0):
        I = interfaz(n, m, 0, col)
        nD, nW, na, nw = ind.cuenta(col)
        k = (I, nD, nW, na)
        est[k] = est.get(k, 0) | (1 << nw)
    for j in range(1, n):
        cols = ind.columnas(n, m, j)
        if j == n - 1:
            cols = [c for c in cols if all(ind.pura(n, m, j, i, c, None) for i in range(m))]
            dat = [(c, ('FIN',), ind.cuenta(c)) for c in cols]
        else:
            dat = [(c, interfaz(n, m, j, c), ind.cuenta(c)) for c in cols]
        trans = {}
        nuevo = {}
        for (I, nD, nW, na), bits in est.items():
            if I not in trans:
                trans[I] = sorted({(I2,) + cc for c, I2, cc in dat if admite(I, c)})
            for (I2, dD, dW, da, dw) in trans[I]:
                k = (I2, nD + dD, nW + dW, na + da)
                nuevo[k] = nuevo.get(k, 0) | (bits << dw)
        est = nuevo
        if log:
            print(f'  n={n} m={m} j={j}: {len(est)} estados, {len(trans)} interfaces ({time.time() - t0:.1f} s)', flush=True)
    return est


def G(n, m, log=False):
    f = os.path.join(AQUI, 'G2', f'G_m{m}_n{n}.npy')
    if os.path.exists(f):
        return np.load(f)
    est = estados_finales(n, m, log)
    out = set()
    for (I, nD, nW, na), bits in est.items():
        if nD < 1 or nW < 1 or na < nW:
            continue
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1 and nw - nD - nW >= 0:
                out.add((nD, nW, nw - nD - nW, na - nW))
            nw += 1
    arr = np.array(sorted(out), dtype=np.int32).reshape(-1, 4)
    os.makedirs(os.path.join(AQUI, 'G2'), exist_ok=True)
    np.save(f, arr)
    return arr


if __name__ == '__main__':
    m = int(sys.argv[1])
    for a in sys.argv[2:]:
        n = int(a)
        t = time.time()
        g = G(n, m, log=('-v' in os.environ.get('GDP', '')))
        print(f'G2 m={m} n={n}: {len(g)} vectores ({time.time() - t:.1f} s)', flush=True)
