"""G* con topes: #a <= amax y #(w+a) <= Wmax (exacto dentro de los topes, pues los conteos crecen).
Claves enteras para ahorrar memoria. Uso: python3 gdp4.py m amax n [n ...]  (escribe G4/Gs_m{m}_n{n}_a{amax}.npy)"""
import os, sys, time
sys.dont_write_bytecode = True
import numpy as np
import gdp2
import induccion as ind

AQUI = os.path.dirname(os.path.abspath(__file__))


def Gs_tope(n, m, amax, log=False):
    f = os.path.join(AQUI, 'G4', f'Gs_m{m}_n{n}_a{amax}.npy')
    if os.path.exists(f):
        return np.load(f)
    t0 = time.time()
    ifs = {}
    def iid(I):
        if I not in ifs:
            ifs[I] = len(ifs)
        return ifs[I]
    # clave = ((iid * 256 + nD) * 64 + nW) * 64 + na
    est = {}
    for col in ind.columnas(n, m, 0):
        nD, nW, na, nw = ind.cuenta(col)
        if na > amax or nW > amax:
            continue
        k = ((iid(gdp2.interfaz(n, m, 0, col)) * 256 + nD) * 64 + nW) * 64 + na
        est[k] = est.get(k, 0) | (1 << nw)
    lista = None
    for j in range(1, n):
        cols = ind.columnas(n, m, j)
        if j == n - 1:
            cols = [c for c in cols if all(ind.pura(n, m, j, i, c, None) for i in range(m))]
            dat = [(c, -1, ind.cuenta(c)) for c in cols]
        else:
            dat = [(c, iid(gdp2.interfaz(n, m, j, c)), ind.cuenta(c)) for c in cols]
        inv = {v: k for k, v in ifs.items()}
        trans = {}
        nuevo = {}
        for key, bits in est.items():
            na = key % 64; r = key // 64; nW = r % 64; r //= 64; nD = r % 256; I = r // 256
            if I not in trans:
                II = inv[I]
                trans[I] = sorted({(i2,) + cc for c, i2, cc in dat if gdp2.admite(II, c)})
            for (i2, dD, dW, da, dw) in trans[I]:
                a2, W2 = na + da, nW + dW
                if a2 > amax or W2 > amax:
                    continue
                k2 = (((i2 + 1) * 256 + nD + dD) * 64 + W2) * 64 + a2
                nuevo[k2] = nuevo.get(k2, 0) | (bits << dw)
        # reindexar: i2 + 1 para que -1 (final) sea 0
        if j < n - 1:
            est = {}
            for k2, b in nuevo.items():
                na = k2 % 64; r = k2 // 64; nW = r % 64; r //= 64; nD = r % 256; I = r // 256 - 1
                est[((I * 256 + nD) * 64 + nW) * 64 + na] = b
        else:
            est = nuevo
        del nuevo
        if log:
            print(f'  n={n} m={m} j={j}: {len(est)} estados ({time.time() - t0:.1f} s)', flush=True)
    out = set()
    for key, bits in est.items():
        na = key % 64; r = key // 64; nW = r % 64; r //= 64; nD = r % 256
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1:
                out.add((nD, nW, nw - nD - nW, na - nW))
            nw += 1
    arr = np.array(sorted(out), dtype=np.int32).reshape(-1, 4)
    os.makedirs(os.path.join(AQUI, 'G4'), exist_ok=True)
    np.save(f, arr)
    return arr


if __name__ == '__main__':
    m, amax = int(sys.argv[1]), int(sys.argv[2])
    for a in sys.argv[3:]:
        n = int(a)
        t = time.time()
        g = Gs_tope(n, m, amax, log=bool(os.environ.get('GDP')))
        print(f'G*tope m={m} n={n} amax={amax}: {len(g)} vectores ({time.time() - t:.1f} s)', flush=True)
