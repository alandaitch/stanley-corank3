"""Núcleo del residuo de teorema_f.py y la región que prueba la obstrucción de carga.

s = nm - carga. En n = 2m + 1:
  P1(m) = {2V + s < 2m - 8}                       (Proposición B6, probada: siempre en el residuo)
  T1(m) = {s <= 2m - 4, 2V + s <= 4m - 14 + (s mod 2)}   (núcleo observado)
En n = 2m + 2:
  P2(m) = {2V + s < m - 3}                        (Proposición B6, probada)
  T2(m) = {2V + s <= m - 3}                       (núcleo observado)
"""
import sys, json, collections
sys.dont_write_bytecode = True
import numpy as np
import teorema_f as fr

def franja_sv(m, n):
    R, X = fr.region_mask(n, m)
    idx = np.argwhere(R & ~X)
    H3, C, H, V = idx.T
    s = n * m - (3 * H3 + 4 * C + 2 * H + 2 * V)
    return idx, s, V

for m in map(int, sys.argv[1:]):
    d = json.load(open(f'residuo_m{m}.json'))
    res = {tuple(x['v']) for x in d['residuo']}
    post = {tuple(x['v']) for x in d['residuo'] if x['eje1'] is None}
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        idx, s, V = franja_sv(m, n)
        enres = np.array([(n, m) + tuple(int(y) for y in r) in res for r in idx])
        enpost = np.array([(n, m) + tuple(int(y) for y in r) in post for r in idx])
        if n == 2 * m + 1:
            P = (2 * V + s) < 2 * m - 8
            T = (s <= 2 * m - 4) & ((2 * V + s) <= 4 * m - 14 + (s % 2))
        elif n == 2 * m + 2:
            P = (2 * V + s) < m - 3
            T = (2 * V + s) <= m - 3
            # el mayor c con {2V + s <= c} dentro del residuo
            q = 2 * V + s
            c2 = -1
            while (q <= c2 + 1).any() and enres[q <= c2 + 1].all() and c2 < 200:
                c2 += 1
        else:
            P = np.zeros(len(s), bool); T = np.zeros(len(s), bool)
        assert enres[P].all(), ('Proposición B6 falla', m, n)
        extra = f'; mayor c con 2V + s <= c dentro del residuo: {c2} (m - 3 = {m - 3})' if n == 2 * m + 2 else ''
        print(f'm={m} n={n}: residuo {int(enres.sum())}; P {int(P.sum())} (todos en el residuo); '
              f'núcleo T {int(T.sum())}, T dentro del residuo: {bool(enres[T].all())}; '
              f'residuo fuera de T {int((enres & ~T).sum())}; tras eje1 {int(enpost.sum())}, '
              f'tras eje1 dentro de T {int((enpost & T).sum())}{extra}', flush=True)
