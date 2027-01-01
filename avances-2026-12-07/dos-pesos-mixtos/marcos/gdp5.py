"""G* con topes (#a <= amax, #(w+a) <= amax) y memoria baja: el estado se agrupa por interfaz,
y cada grupo se libera apenas se procesa. Exacto dentro de los topes.
Uso: python3 gdp5.py m amax n [n ...]   (escribe G4/Gs_m{m}_n{n}_a{amax}.npy, igual que gdp4)"""
import os, sys, time, gc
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
    est = {}
    for col in ind.columnas(n, m, 0):
        nD, nW, na, nw = ind.cuenta(col)
        if na > amax or nW > amax:
            continue
        sub = est.setdefault(gdp2.interfaz(n, m, 0, col), {})
        k = (nD * 64 + nW) * 64 + na
        sub[k] = sub.get(k, 0) | (1 << nw)
    for j in range(1, n):
        cols = ind.columnas(n, m, j)
        if j == n - 1:
            cols = [c for c in cols if all(ind.pura(n, m, j, i, c, None) for i in range(m))]
            dat = [(c, 'FIN', ind.cuenta(c)) for c in cols]
        else:
            dat = [(c, gdp2.interfaz(n, m, j, c), ind.cuenta(c)) for c in cols]
        nuevo = {}
        for I in list(est.keys()):
            sub = est.pop(I)
            tr = {}
            for c, I2, (dD, dW, da, dw) in dat:
                if gdp2.admite(I, c):
                    tr.setdefault(I2, set()).add(((dD * 64 + dW) * 64 + da, dW, da, dw))
            for I2, ds in tr.items():
                dst = nuevo.setdefault(I2, {})
                for (dk, dW, da, dw) in ds:
                    for k, bits in sub.items():
                        na = k & 63
                        nW = (k >> 6) & 63
                        if na + da > amax or nW + dW > amax:
                            continue
                        k2 = k + dk
                        dst[k2] = dst.get(k2, 0) | (bits << dw)
            del sub
        est = nuevo
        del nuevo
        gc.collect()
        if log:
            print(f'  n={n} m={m} j={j}: {sum(len(s) for s in est.values())} estados, {len(est)} interfaces '
                  f'({time.time() - t0:.1f} s)', flush=True)
    out = set()
    for sub in est.values():
        for k, bits in sub.items():
            na = k & 63; nW = (k >> 6) & 63; nD = k >> 12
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
        print(f'G*tope5 m={m} n={n} amax={amax}: {len(g)} vectores ({time.time() - t:.1f} s)', flush=True)
