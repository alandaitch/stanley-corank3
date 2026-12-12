"""Tarea 4 (a), (b) y (c): cuadrículas relajadas con z3, controladas sin z3.

Uso: python3 -B cuadriculas.py M [M ...]      (D_m y su v')
     python3 -B cuadriculas.py d              ((15, 7, 34, 1, 3, 0) y la cota (d))
Busca con cuadricula_pb.relajado_q. Controla con mezcla.verifica_grilla y el conteo.
Antepone el bloque [w 0] a la cuadrícula de v' y controla que da una cuadrícula de v.
"""
import sys
import time

from comun import carga, holgura, familia_D, controla, mz, ind
import cuadricula_pb as cpb


def muestra(filas):
    for f in filas:
        print('    ' + ' '.join(f'{mz.NOM[t]:>3}' for t in f))


def busca(v, tope=900):
    t0 = time.time()
    r, filas = cpb.relajado_q(*v, tope_s=tope)
    print(f'{v}: z3 {r} ({time.time() - t0:.0f} s)', flush=True)
    if filas is None:
        return None
    controla(v, filas)
    print('  controlada con verifica_grilla', flush=True)
    return filas


def bloque_w0(m):
    """Filas del bloque [w 0]: (w, 0) arriba y (w, w) abajo."""
    return [[2, 0] for _ in range(m - 1)] + [[2, 2]]


def main(args):
    if args == ['d']:
        v = (15, 7, 34, 1, 3, 0)
        n, m, H3, C, H, V = v
        d = 3 * H3 + C + H
        print(f'(d): {d} contra {n * (n - 1) // 2}; carga {carga(v)} contra nm = {n * m}')
        assert d == n * (n - 1) // 2 + 1
        f = busca(v)
        if f:
            muestra(f)
        return
    for m in map(int, args):
        for v in familia_D(m):
            assert ind.en_region(v)
            f = busca(v)
            assert f is not None
            vp = (v[0] - 2, m, 1, 1, v[4] - (m + 1), v[5])
            assert holgura(vp) == holgura(v) + 2
            fp = busca(vp)
            assert fp is not None
            pegada = [b + list(r) for b, r in zip(bloque_w0(m), fp)]
            controla(v, pegada)
            print(f"  [w 0] + cuadrícula de v' = cuadrícula de {v}: controlada", flush=True)
            if m == 5:
                muestra(pegada)


if __name__ == '__main__':
    main(sys.argv[1:])
