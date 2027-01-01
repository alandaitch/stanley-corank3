"""Corre induccion_m2.main(6, 9) del autor y cuenta H3 en los vectores sin clase de m = 9.
Uso, desde revision_induccion/: python3 -B alto_h3.py"""
import collections
import os
import sys

# cono/ y segmentos/ están junto a revision_induccion/. Los módulos de cono/ agregan segmentos/.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cono'))
import induccion_m2 as im2

im2.main(6, 9)
irr = [v for (n, m), s in im2.IRR.items() if m == 9 for v in s]
h = collections.Counter(v[2] for v in irr)
print(f'm=9: {len(irr)} vectores sin clase; con H3 = 1: {h[1]}; con H3 >= 42: '
      f'{sum(c for k, c in h.items() if k >= 42)}; otros: {sum(c for k, c in h.items() if 1 < k < 42)}', flush=True)
porn = collections.Counter((v[0], v[2] == 1) for v in irr)
print('por n (n: con H3 = 1 / otros): ' + ', '.join(
    f'{n}: {porn[(n, True)]}/{porn[(n, False)]}' for n in sorted({v[0] for v in irr})), flush=True)
