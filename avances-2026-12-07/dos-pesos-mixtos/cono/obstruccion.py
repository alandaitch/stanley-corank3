"""Obstrucción de carga (Proposición B6 de CONO.md, §3.5).

s = nm - carga. Cada movimiento quita carga. v' debe cumplir la cota (e): carga(v') <= n'm'.
De ahí salen condiciones necesarias en (s, V), con los máximos exactos de los bloques genéricos:
  L1_k = max carga del contenido = max (#2w + 2#w + 2#a)
  L2_k = max (#2w + 2#w + 2#(w+a))
  1  fila nula:        s >= n
  2  franja de h:      s + 2 min(V, n floor(h/2)) >= nh
  3  bloque k:         s >= km - L1_k  y  2V + s >= km - L2_k
  4  fila nula y k:    s >= (n - k) + km - L1_k  y  2V + s >= (n - k) + km - L2_k
  5  franja h y k:     2V + s >= h(n - k) + km - L2_k
O = celdas (s, V) de la franja donde ningún movimiento cumple su condición. O está dentro del residuo.
El programa compara O con los núcleos T1, T2 y con las celdas llenas del residuo.

  python3 obstruccion.py m [m ...]
"""
import sys, json, collections
sys.dont_write_bytecode = True
import numpy as np
import teorema_f as fr
import bloques as bq   # teorema_f.py ya agregó la carpeta segmentos a sys.path


def maximos(m):
    L1, L2 = {}, {}
    for k in range(1, 5):
        cs = bq.Familia(bq.GEN, m, 0, k, False).conteos
        L1[k] = max(D + 2 * w + 2 * a for (D, W, a, w) in cs)
        L2[k] = max(D + 2 * w + 2 * W for (D, W, a, w) in cs)
    return L1, L2


def algun_mov(n, m, s, V, L1, L2):
    if m - 1 >= 2 and s >= n:
        return 1
    for h in range(2, m - 1):
        if s + 2 * min(V, n * (h // 2)) >= n * h:
            return 2
    for k in range(1, 5):
        if n - k >= 2 * m + 1 and s >= k * m - L1[k] and 2 * V + s >= k * m - L2[k]:
            return 3
    if m - 1 >= 2:
        for k in range(1, 5):
            r = (n - k) + k * m
            if n - k >= 2 * m - 1 and s >= r - L1[k] and 2 * V + s >= r - L2[k]:
                return 4
    for h in range(2, m - 1):
        for k in range(1, 5):
            if n - k >= 2 * (m - h) + 1 and 2 * V + s >= h * (n - k) + k * m - L2[k]:
                return 5
    return 0


def nucleo(n, m, s, V):
    if n == 2 * m + 1:
        return s <= 2 * m - 4 and 2 * V + s <= 4 * m - 13
    if n == 2 * m + 2:
        return 2 * V + s <= m - 3
    return False


for m in map(int, sys.argv[1:]):
    L1, L2 = maximos(m)
    d = json.load(open(f'residuo_m{m}.json'))
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        r = collections.Counter((x['e'], x['v'][5]) for x in d['residuo'] if x['v'][0] == n)
        F = fr.rnox(n, m)
        H3, C, H, V = np.nonzero(F)
        s = n * m - (3 * H3 + 4 * C + 2 * H + 2 * V)
        f = collections.Counter(zip(s.tolist(), V.tolist()))
        llenas = {c for c in f if r[c] == f[c]}
        O = {c for c in f if algun_mov(n, m, c[0], c[1], L1, L2) == 0}
        T = {c for c in f if nucleo(n, m, *c)}
        print(f'm={m} n={n}: L1 {L1} L2 {L2}; |O| {len(O)} celdas, {sum(f[c] for c in O)} vectores; '
              f'O = T: {O == T}; O = celdas llenas: {O == llenas}; '
              f'O fuera del residuo: {sum(f[c] - r[c] for c in O)}', flush=True)
        fr._rnox.clear()
