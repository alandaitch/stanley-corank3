"""G*_m(n): todos los vectores (H3, C, H, V) de cuadrículas relajadas únicas, sin filtros de signo.
H3 = #2w, C = #(w+a), H = #w - #2w - #(w+a), V = #a - #(w+a). H y V pueden ser negativos.
Uso: python3 gdp3.py m n [n ...]   (escribe G3/Gs_m{m}_n{n}.npy)"""
import os, sys, time
sys.dont_write_bytecode = True
import numpy as np
import gdp2
import induccion as ind

AQUI = os.path.dirname(os.path.abspath(__file__))


def Gs(n, m):
    f = os.path.join(AQUI, 'G3', f'Gs_m{m}_n{n}.npy')
    if os.path.exists(f):
        return np.load(f)
    est = gdp2.estados_finales(n, m)
    out = set()
    for (I, nD, nW, na), bits in est.items():
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1:
                out.add((nD, nW, nw - nD - nW, na - nW))
            nw += 1
    arr = np.array(sorted(out), dtype=np.int32).reshape(-1, 4)
    os.makedirs(os.path.join(AQUI, 'G3'), exist_ok=True)
    np.save(f, arr)
    return arr


if __name__ == '__main__':
    m = int(sys.argv[1])
    for a in sys.argv[2:]:
        n = int(a)
        t = time.time()
        g = Gs(n, m)
        G = gdp2.G(n, m)
        print(f'G* m={m} n={n}: {len(g)} vectores; con H3, C >= 1 y H, V >= 0: {len(G)}; '
              f'min H {g[:,2].min()}, min V {g[:,3].min()} ({time.time() - t:.1f} s)', flush=True)
