"""Clasifica los vectores que piden el eje partido. Separa n <= 9, donde C2 no está probado.

Usa eje_filas.py del autor como biblioteca: su G, su región y sus movimientos.
Repite su orden: fila nula, franja, bloque a la izquierda, eje1 y eje2.
Para cada vector que llega al eje, dice qué alcanza:
  no llena: eje1 con una fila 2 no llena (2k + l < n - 1);
  llena:    eje1 solo con la fila 2 llena (2k + l = n - 1);
  eje2:     solo eje2.

Cuenta también, con n <= 9, los vectores con una sola opción no llena (k, l).
Uso, desde revision_induccion/: python3 -B eje_llena.py nmax m1 m2 ...
(nmax = 0: todo el cono, n <= 2m + 3)
"""
import os
import sys
import time

# cono/ y segmentos/ están junto a revision_induccion/. Los módulos de cono/ agregan segmentos/.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cono'))
import eje_filas as ef  # noqa: E402

G, bq, ind = ef.G, ef.bq, ef.ind


def clasifica(m, nmax=9):
    t0 = time.time()
    nmax = nmax or 2 * m + 3
    gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
    total = {'no llena': 0, 'llena': 0, 'eje2': 0, 'ninguno': 0}
    solo = {}
    por_n = {}
    ejemplo = {}
    for n in range(4, nmax + 1):
        filas2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in ef.contenidos_filas(n, 2)]
        cnt = {x: 0 for x in total}
        for v in ind.region(n, m):
            _, _, H3, C, H, V = v
            if G((n, m - 1, H3, C, H, V)):
                continue
            if any(G((n, m - h, H3, C, H, V - t))
                   for h in range(2, m - 1) for t in range(0, min(V, n * (h // 2)) + 1)):
                continue
            if any(n - k >= 4 and G((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W)))
                   for k, (D, W, a, w) in gen):
                continue
            opciones = [(k, l) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)
                        if G((n, m - 1, H3 - k, C, H - l, V))]
            no_llenas = {(k, l) for (k, l) in opciones if 2 * k + l < n - 1}
            if no_llenas:
                x = 'no llena'
                if len(no_llenas) == 1:
                    (kl,) = no_llenas
                    solo[(n, kl)] = solo.get((n, kl), 0) + 1
            elif opciones:
                x = 'llena'
            elif m >= 4 and any(G((n, m - 2, H3 - a, C - b, H - d, V - c)) for (a, b, c, d) in filas2):
                x = 'eje2'
            else:
                x = 'ninguno'
            cnt[x] += 1
            if x in ('llena', 'eje2'):
                ejemplo.setdefault(x, v)
        por_n[n] = cnt
        for x in total:
            total[x] += cnt[x]
    for (a, b) in ((4, min(nmax, 9)), (10, nmax)):
        if a > b:
            continue
        t = {x: sum(por_n[n][x] for n in range(a, b + 1)) for x in total}
        print(f'm={m}, {a} <= n <= {b}: piden el eje {t["no llena"] + t["llena"] + t["eje2"]}. '
              f'eje1 con fila 2 no llena: {t["no llena"]}; eje1 solo con fila 2 llena: {t["llena"]}; '
              f'solo eje2: {t["eje2"]}; sin reducción: {t["ninguno"]}.', flush=True)
    print(f'm={m}: ejemplos {ejemplo} ({time.time() - t0:.0f} s)', flush=True)
    for n in range(4, min(nmax, 9) + 1):
        print(f'm={m}, n={n}: vectores con una sola opción no llena, por (k, l): '
              + str({key[1]: c for key, c in sorted(solo.items()) if key[0] == n}), flush=True)
    print(f'm={m}, por n (no llena / llena / eje2): ' + ', '.join(
        f'{n}: {c["no llena"]}/{c["llena"]}/{c["eje2"]}' for n, c in por_n.items()), flush=True)


if __name__ == '__main__':
    for m in map(int, sys.argv[2:]):
        clasifica(m, int(sys.argv[1]))
