"""Testigo de T1(m) para todo m >= 4 y resto del residuo tras eje1.

  python3 testigo.py
"""
import os, sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos'))
import induccion as ind
import no_realizables as nr


def testigo(m):
    n = 2 * m + 1
    s = 1 if m % 2 == 0 else 2
    H = ((2 * m + 1) * m - 7 - s) // 2
    return (n, m, 1, 1, H, 0), s


for m in range(4, 21):
    v, s = testigo(m)
    carga = 3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5]
    en_res = None
    if m <= 10:
        d = json.load(open(f'residuo_m{m}.json'))
        en_res = any(tuple(x['v']) == v for x in d['residuo'])
    print(f'm={m}: v={v} s={v[0] * m - carga} (pedido {s}); en R: {ind.en_region(v)}; en X: {nr.lema6(v)}; '
          f'2V+s <= 4m-13: {s <= 4 * m - 13}; s <= 2m-4: {s <= 2 * m - 4}; en el residuo calculado: {en_res}')

for m in range(3, 11):
    d = json.load(open(f'residuo_m{m}.json'))
    K1 = (m - 1) * (m - 2) // 2
    post = [x for x in d['residuo'] if x['eje1'] is None]
    resto = [x for x in post if x['v'][3] + x['v'][5] <= K1]
    print(f'm={m}: tras eje1 {len(post)}; con C + V <= C(m-1,2): {len(resto)}; '
          f'C + V - C(m-1,2) en ese resto: {sorted({x["v"][3] + x["v"][5] - K1 for x in resto})}; '
          f'n: {sorted({x["v"][0] for x in resto})}; H3: {sorted({x["v"][2] for x in resto})}; s: {sorted({x["e"] for x in resto})}')
