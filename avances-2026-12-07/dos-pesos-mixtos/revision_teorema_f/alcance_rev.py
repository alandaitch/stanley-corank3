"""Alcance de la Proposición O. Pregunta: ¿la obstrucción depende de pedir v' en la región?
Cambia el blanco "v' en R fuera de X" por "v' tiene cuadrícula relajada" (DP exacta de induccion.dp_capas).
Cuenta los vectores del residuo y de T1, T2 que algún movimiento 1 a 5 lleva a un v' con cuadrícula.
Uso: python3 alcance_rev.py m [m ...]"""
import sys, time
ms = [int(x) for x in sys.argv[1:]]
sys.argv = sys.argv[:1]
import region_rev as rg
import residuo_rev as rr
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import induccion as ind

_G = {}


def con_cuadricula(n, m):
    """Conjunto de (H3, C, H, V) con cuadrícula relajada única n x m (H3 >= 1, C >= 1)."""
    if (n, m) not in _G:
        capas = ind.dp_capas(n, m, 10 ** 6, 10 ** 6, 10 ** 6)
        out = set()
        for (c, D, W, a), bits in capas[-1].items():
            if not all(ind.pura(n, m, n - 1, i, c, None) for i in range(m)):
                continue
            w = 0
            while bits:
                if bits & 1 and D >= 1 and W >= 1 and w - D - W >= 0 and a - W >= 0:
                    out.add((D, W, w - D - W, a - W))
                bits >>= 1
                w += 1
        _G[(n, m)] = out
    return _G[(n, m)]


def bl(v):
    n, m = v[0], v[1]
    return m >= 2 and n >= 4 and tuple(v[2:]) in con_cuadricula(n, m)


t0 = time.time()
for m in ms:
    D = {k: rr.deltas(m, k) for k in range(1, 5)}
    for n in (2 * m + 1, 2 * m + 2):
        Fr = [v for v in rg.lista(n, m) if not rg.en_X(v)]
        rr.bl = rr.__dict__['bl']          # blanco original
        orig = rr.bl
        res = [v for v in Fr if rr.movimiento(v, D) == 0]
        rr.bl = bl                          # blanco nuevo: cuadrícula relajada
        nuc = [v for v in res if rr.nucleo(n, m, n * m - rg.carga(v), v[5])]
        cub = [(v, rr.movimiento(v, D)) for v in res]
        nres = sum(1 for v, j in cub if j)
        nnuc = sum(1 for v, j in cub if j and rr.nucleo(n, m, n * m - rg.carga(v), v[5]))
        ej = [(v, j) for v, j in cub if j and rr.nucleo(n, m, n * m - rg.carga(v), v[5])][:4]
        fuera_R = sum(1 for (nn, mm), S in _G.items() for x in S if not rg.en_R((nn, mm) + x))
        print(f'm={m} n={n}: residuo {len(res)}, T {len(nuc)}; con blanco "tiene cuadrícula": '
              f'cubiertos {nres} del residuo, {nnuc} de T; ejemplos {ej}; '
              f'vectores con cuadrícula fuera de la región (en los blancos usados): {fuera_R} ({time.time() - t0:.0f} s)', flush=True)
        rr.bl = orig
