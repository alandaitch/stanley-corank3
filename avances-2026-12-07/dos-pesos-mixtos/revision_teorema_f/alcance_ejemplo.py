"""Ejemplos explícitos: v' fuera de la región (viola (e)) con cuadrícula relajada, controlada por induccion.controla.
Luego el movimiento da la cuadrícula de v, también controlada."""
import sys
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import induccion as ind
import bloques as bq
NOM = ['0', 'a', 'w', 'w+a', '2w']


def cuadricula(v):
    n, m = v[0], v[1]
    capas = ind.dp_capas(n, m, 10 ** 6, 10 ** 6, 10 ** 6)
    f = ind.testigo(capas, n, m, v)
    assert f is not None, v
    ind.controla(v, f)
    return f


def muestra(v, f):
    c = 3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5]
    print(f'  {v}: carga {c}, nm = {v[0] * v[1]}, en_region {ind.en_region(v)}; cuadrícula controlada:')
    for r in f:
        print('    ' + ' '.join(f'{NOM[t]:>3}' for t in r))


# 1. fila nula: v = (9, 4, 1, 1, 13, 0) de T1(4); v' = (9, 3, 1, 1, 13, 0)
v, vp = (9, 4, 1, 1, 13, 0), (9, 3, 1, 1, 13, 0)
fp = cuadricula(vp)
print('Movimiento 1'); muestra(vp, fp)
f = [[0] * 9] + [list(r) for r in fp]
ind.controla(v, f); muestra(v, f)

# 2. testigo del Corolario con m = 4: v_4 = (9, 4, 1, 1, 14, 0). Movimiento 4: fila nula y bloque.
v = (9, 4, 1, 1, 14, 0)
hecho = False
for k in (1, 2):
    F = bq.Familia(bq.GEN, 4, 0, k, False)
    capas = ind.dp_capas(9 - k, 3, 10 ** 6, 10 ** 6, 10 ** 6)
    for (D, W, a, w) in sorted(F.conteos):
        vp = (9 - k, 3, 1 - D, 1 - W, 14 - (w - D - W), 0 - (a - W))
        if vp[2] < 1 or vp[3] < 1 or vp[4] < 0 or vp[5] < 0:
            continue
        fp = ind.testigo(capas, 9 - k, 3, vp)
        if fp is None:
            continue
        ind.controla(vp, fp)
        print(f'Movimiento 4, ancho {k}, conteo del bloque {(D, W, a, w)}'); muestra(vp, fp)
        b = F.bloque((D, W, a, w))
        f = [list(b[0]) + [0] * (9 - k)] + [list(b[i + 1]) + list(fp[i]) for i in range(3)]
        ind.controla(v, f); muestra(v, f)
        hecho = True
        break
    if hecho:
        break
assert hecho
