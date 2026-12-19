"""¿Los núcleos T1 y T2 son exactamente las celdas (s, V) llenas del residuo?
Una celda (s, V) está llena si todo vector de la franja con esa s y esa V queda en el residuo."""
import sys, json, collections
sys.dont_write_bytecode = True
import numpy as np
import teorema_f as fr

for m in map(int, sys.argv[1:]):
    d = json.load(open(f'residuo_m{m}.json'))
    for n, enT in ((2 * m + 1, lambda s, V: s <= 2 * m - 4 and 2 * V + s <= 4 * m - 14 + (s % 2)),
                   (2 * m + 2, lambda s, V: 2 * V + s <= m - 3)):
        r = collections.Counter((x['e'], x['v'][5]) for x in d['residuo'] if x['v'][0] == n)
        R, X = fr.region_mask(n, m)
        idx = np.argwhere(R & ~X)
        H3, C, H, V = idx.T
        s = n * m - (3 * H3 + 4 * C + 2 * H + 2 * V)
        f = collections.Counter(zip(s.tolist(), V.tolist()))
        llenas = {c for c in f if r[c] == f[c]}
        nucleo = {c for c in f if enT(*c)}
        print(f'm={m} n={n}: celdas llenas {len(llenas)}, celdas del núcleo {len(nucleo)}, '
              f'iguales: {llenas == nucleo}; llenas fuera del núcleo {sorted(llenas - nucleo)[:8]}; '
              f'núcleo no lleno {sorted(nucleo - llenas)[:8]}', flush=True)
