"""Residuo de los movimientos 1 a 5, con código propio (region_rev, contenidos_rev.json).
No importa cono/teorema_f.py, bloques.py ni induccion.py. Uso: python3 residuo_rev.py m [m ...]
Compara con la tabla del informe del autor (no publicado; CONO.md, §3.5, la resume) y controla T1, T2 y O."""
import os
import sys, json, time, collections
import region_rev as rg

TABLA = {  # (m, n): (R, X, franja, baja1..5, residuo, nucleo) del informe del autor, no publicado
 (3,7):(87,1,86,7,0,0,34,0,45,0),(3,8):(129,0,129,12,0,107,0,0,10,6),(3,9):(180,0,180,16,0,161,0,0,3,0),
 (4,9):(889,0,889,180,48,0,262,170,229,115),(4,10):(1222,2,1220,242,60,865,0,0,53,46),(4,11):(1602,0,1602,315,81,1199,0,0,7,0),
 (5,11):(5318,0,5318,1602,634,0,1086,759,1237,853),(5,12):(6921,0,6921,2065,776,3812,0,0,268,231),(5,13):(8783,4,8779,2564,968,5230,0,0,17,0),
 (6,13):(22694,6,22688,8779,3766,0,2986,2949,4208,3504),(6,14):(28581,0,28581,10873,4535,12380,0,0,793,725),(6,15):(35159,0,35159,13191,5454,16443,0,0,71,0),
 (7,15):(77539,0,77539,35159,15390,0,6891,7799,12300,10890),(7,16):(94834,9,94825,42488,18122,32144,0,9,2062,1980),(7,17):(114065,0,114065,50541,21305,42185,0,0,34,0),
}
CONT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contenidos_rev.json')))


def deltas(m, k):
    return sorted({(D, W, w - D - W, a - W) for (D, W, a, w) in CONT[f'{m},{k}']})


_memo = {}


def bl(v):
    if v not in _memo:
        _memo[v] = rg.blanco(v)
    return _memo[v]


def movimiento(v, D):
    """Primer movimiento de 1 a 5 que cubre v, o 0. Definiciones del docstring de cono/teorema_f.py."""
    n, m, H3, C, H, V = v
    if m - 1 >= 2 and bl((n, m - 1, H3, C, H, V)):
        return 1
    for h in range(2, m - 1):
        for t in range(0, min(V, n * (h // 2)) + 1):
            if bl((n, m - h, H3, C, H, V - t)):
                return 2
    for k in range(1, 5):
        if n - k >= 2 * m + 1:
            for (d3, dc, dh, dv) in D[k]:
                if bl((n - k, m, H3 - d3, C - dc, H - dh, V - dv)):
                    return 3
    if m - 1 >= 2:
        for k in range(1, 5):
            if n - k >= 2 * (m - 1) + 1:
                for (d3, dc, dh, dv) in D[k]:
                    if bl((n - k, m - 1, H3 - d3, C - dc, H - dh, V - dv)):
                        return 4
    for h in range(2, m - 1):
        Kp = (m - h) * (m - h - 1) // 2
        for k in range(1, 5):
            if n - k < 2 * (m - h) + 1:
                continue
            T = (n - k) * (h // 2)
            for (d3, dc, dh, dv) in D[k]:
                x = V - dv
                if x < 0 or H3 - d3 < 1 or C - dc < 1 or H - dh < 0:
                    continue
                for Vp in range(max(0, x - T), min(x, Kp) + 1):     # V' = x - t, 0 <= t <= min(x, T)
                    if bl((n - k, m - h, H3 - d3, C - dc, H - dh, Vp)):
                        return 5
    return 0


def nucleo(n, m, s, V):
    if n == 2 * m + 1:
        return s <= 2 * m - 4 and 2 * V + s <= 4 * m - 13
    if n == 2 * m + 2:
        return 2 * V + s <= m - 3
    return False


def falla_por_carga(n, m, s, V, L1, L2):
    """True si ningún movimiento pasa la condición necesaria de carga (máximos exactos propios)."""
    if m - 1 >= 2 and s >= n:
        return False
    for h in range(2, m - 1):
        if s + 2 * min(V, n * (h // 2)) >= n * h:
            return False
    for k in range(1, 5):
        if n - k >= 2 * m + 1 and k * m - s <= min(L1[k], L2[k] + 2 * V):
            return False
        if m - 1 >= 2 and n - k >= 2 * m - 1 and (n - k) + k * m - s <= min(L1[k], L2[k] + 2 * V):
            return False
        for h in range(2, m - 1):
            if n - k >= 2 * (m - h) + 1 and h * (n - k) + k * m - s <= L2[k] + 2 * V:
                return False
    return True


t0 = time.time()
for m in map(int, sys.argv[1:]):
    D = {k: deltas(m, k) for k in range(1, 5)}
    L1 = {k: max(D_ + 2 * w + 2 * a for (D_, W, a, w) in CONT[f'{m},{k}']) for k in range(1, 5)}
    L2 = {k: max(D_ + 2 * w + 2 * W for (D_, W, a, w) in CONT[f'{m},{k}']) for k in range(1, 5)}
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        R = rg.lista(n, m)
        Fr = [v for v in R if not rg.en_X(v)]
        baja = [0] * 6
        cel_f, cel_r = collections.Counter(), collections.Counter()
        nuc = nuc_res = 0
        for v in Fr:
            j = movimiento(v, D)
            baja[j] += 1
            s = n * m - rg.carga(v)
            cel_f[(s, v[5])] += 1
            if j == 0:
                cel_r[(s, v[5])] += 1
            if nucleo(n, m, s, v[5]):
                nuc += 1
                nuc_res += (j == 0)
        mio = (len(R), len(R) - len(Fr), len(Fr), *baja[1:], baja[0], nuc)
        llenas = {c for c in cel_f if cel_r[c] == cel_f[c]}
        O = {c for c in cel_f if falla_por_carga(n, m, c[0], c[1], L1, L2)}
        T = {c for c in cel_f if nucleo(n, m, *c)}
        print(f'm={m} n={n}: (R, X, franja, baja 1..5, residuo, nucleo) = {mio}; igual al informe del autor: {mio == TABLA.get((m, n))}; '
              f'T dentro del residuo: {nuc_res == nuc}; O = llenas: {O == llenas}; O = T: {O == T}; '
              f'|O| = {sum(cel_f[c] for c in O)} ({time.time() - t0:.0f} s)', flush=True)
        _memo.clear()
