"""G* con topes (#a <= amax, #(w+a) <= amax), estado en arreglos de numpy.
Por interfaz: claves int64 (nD, nW, na) y bits de #w en dos palabras uint64 (lo, hi).
Exacto dentro de los topes. Uso: python3 gdp6.py m amax n [n ...]  (escribe G4/Gs_m{m}_n{n}_a{amax}.npy)"""
import os, sys, time, gc
sys.dont_write_bytecode = True
import numpy as np
import gdp2
import induccion as ind

AQUI = os.path.dirname(os.path.abspath(__file__))
U = np.uint64


def corre_bits(lo, hi, d):
    if d == 0:
        return lo, hi
    return lo << U(d), (hi << U(d)) | (lo >> U(64 - d))


def junta(partes):
    """Une listas de (claves, lo, hi) con OR por clave."""
    k = np.concatenate([p[0] for p in partes])
    lo = np.concatenate([p[1] for p in partes])
    hi = np.concatenate([p[2] for p in partes])
    o = np.argsort(k, kind='stable')
    k, lo, hi = k[o], lo[o], hi[o]
    ini = np.flatnonzero(np.r_[True, k[1:] != k[:-1]])
    return k[ini], np.bitwise_or.reduceat(lo, ini), np.bitwise_or.reduceat(hi, ini)


def Gs_tope(n, m, amax, log=False):
    f = os.path.join(AQUI, 'G4', f'Gs_m{m}_n{n}_a{amax}.npy')
    if os.path.exists(f):
        return np.load(f)
    assert n * m < 128
    t0 = time.time()
    tmp = {}
    for col in ind.columnas(n, m, 0):
        nD, nW, na, nw = ind.cuenta(col)
        if na > amax or nW > amax:
            continue
        I = gdp2.interfaz(n, m, 0, col)
        lo = U(1 << nw) if nw < 64 else U(0)
        hi = U(1 << (nw - 64)) if nw >= 64 else U(0)
        tmp.setdefault(I, []).append((np.array([(nD * 64 + nW) * 64 + na], np.int64), np.array([lo]), np.array([hi])))
    est = {I: junta(p) for I, p in tmp.items()}
    for j in range(1, n):
        cols = ind.columnas(n, m, j)
        if j == n - 1:
            cols = [c for c in cols if all(ind.pura(n, m, j, i, c, None) for i in range(m))]
            dat = [(c, 'FIN', ind.cuenta(c)) for c in cols]
        else:
            dat = [(c, gdp2.interfaz(n, m, j, c), ind.cuenta(c)) for c in cols]
        # transiciones por interfaz de origen
        partes = {}
        for I in list(est.keys()):
            k, lo, hi = est.pop(I)
            na = k & 63
            nW = (k >> 6) & 63
            tr = {}
            for c, I2, (dD, dW, da, dw) in dat:
                if gdp2.admite(I, c):
                    tr.setdefault(I2, set()).add((dD, dW, da, dw))
            for I2, ds in tr.items():
                for (dD, dW, da, dw) in ds:
                    ok = (na + da <= amax) & (nW + dW <= amax)
                    if not ok.any():
                        continue
                    l2, h2 = corre_bits(lo[ok], hi[ok], dw)
                    partes.setdefault(I2, []).append((k[ok] + ((dD * 64 + dW) * 64 + da), l2, h2))
            # compactar por tamaño: lo pendiente no supera el doble de lo ya unido
            for I2 in list(partes.keys()):
                pp = partes[I2]
                tam = sum(len(x[0]) for x in pp)
                if len(pp) > 1 and tam > 2 * len(pp[0][0]) + 20000:
                    partes[I2] = [junta(pp)]
        est = {I2: junta(p) for I2, p in partes.items()}
        del partes
        gc.collect()
        if log:
            print(f'  n={n} m={m} j={j}: {sum(len(e[0]) for e in est.values())} estados, {len(est)} interfaces '
                  f'({time.time() - t0:.1f} s)', flush=True)
    out = set()
    for k, lo, hi in est.values():
        for kk, l, h in zip(k.tolist(), lo.tolist(), hi.tolist()):
            na = kk & 63; nW = (kk >> 6) & 63; nD = kk >> 12
            bits = int(l) | (int(h) << 64)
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
        print(f'G*tope6 m={m} n={n} amax={amax}: {len(g)} vectores ({time.time() - t:.1f} s)', flush=True)
