"""Contenidos de bloques genéricos de alto m y ancho k (columnas en posición genérica).
Un bloque genérico es una sucesión de columnas genéricas cuya última columna es de corte:
admite cualquier columna a su derecha. Con la DP comprimida de gdp2, eso es la interfaz
"todo admitido" en cada fila. Conteo (#2w, #(w+a), #a, #w); contenido (dH3, dC, dH, dV).
Uso: python3 bloques2.py m kmax   (escribe B/cont_m{m}_k{k}.npy)"""
import os, sys, time
sys.dont_write_bytecode = True
import numpy as np
import gdp2
import induccion as ind

GEN = 1000
AQUI = os.path.dirname(os.path.abspath(__file__))
TODO = 31


def contenidos(m, kmax):
    """k -> arreglo (N, 4) de contenidos (dH3, dC, dH, dV), para 1 <= k <= kmax."""
    out = {}
    falta = [k for k in range(1, kmax + 1) if not os.path.exists(os.path.join(AQUI, 'B', f'cont_m{m}_k{k}.npy'))]
    if falta:
        cols = ind.columnas(GEN, m, 0)
        dat = [(c, gdp2.interfaz(GEN, m, 0, c), ind.cuenta(c)) for c in cols]
        est = {}
        for c, I, (nD, nW, na, nw) in dat:
            k_ = (I, nD, nW, na)
            est[k_] = est.get(k_, 0) | (1 << nw)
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
            res = set()
            for (I, nD, nW, na), bits in est.items():
                if all(x == TODO for x in I):
                    nw = 0
                    while bits >> nw:
                        if (bits >> nw) & 1:
                            res.add((nD, nW, nw - nD - nW, na - nW))
                        nw += 1
            arr = np.array(sorted(res), dtype=np.int32).reshape(-1, 4)
            os.makedirs(os.path.join(AQUI, 'B'), exist_ok=True)
            np.save(os.path.join(AQUI, 'B', f'cont_m{m}_k{k}.npy'), arr)
    for k in range(1, kmax + 1):
        out[k] = np.load(os.path.join(AQUI, 'B', f'cont_m{m}_k{k}.npy'))
    return out


if __name__ == '__main__':
    m, kmax = int(sys.argv[1]), int(sys.argv[2])
    t = time.time()
    c = contenidos(m, kmax)
    print(f'm={m}: contenidos por ancho {[len(c[k]) for k in range(1, kmax + 1)]} ({time.time() - t:.1f} s)', flush=True)
