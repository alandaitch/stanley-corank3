#!/usr/bin/env python3
"""Dato del revisor para la seccion 9, camino 1 de FORMA_NORMAL.md.

La seccion 9 dice, sin prueba: en un caso minimo, cada pareja de S esta en una junta.
Este programa lo mira en los casos minimos del regimen que listan los registros de minimos.py.
Una pareja de S en los lugares j y j+1 no esta en una junta si vale una de estas dos cosas:
  (I)  I(j-1), I(j+1) y los lugares j y j+1 de Y son de letras sueltas;
  (II) II(j-1), II(j+1) y los lugares j+1 y j+2 de Y son de letras sueltas.

  python3 juntas.py
"""
import os, re, glob, collections
from lemas import cuentas, men, frontera, suelta_de
from minimos import continuaciones, ID, T9

REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reg')
st = collections.Counter()
vistas = set()
for arch in sorted(glob.glob(os.path.join(REG, 'minimos_k*_todo*.log'))):
    for l in open(arch):
        if not l.startswith('MINIMA'):
            continue
        w = tuple(tuple(int(x) for x in (a or b).split())
                  for a, b in re.findall(r'\[(\d \d)\]|(\d)', l.split('  ', 1)[1]))
        if w in vistas:
            continue
        vistas.add(w)
        N = sum(len(b) for b in w)
        sig = tuple(x for b in w for x in b)
        LS = cuentas(sig, ID, T9)
        st['casos minimos del regimen'] += 1
        st['casos minimos con %d parejas' % sum(len(b) == 2 for b in w)] += 1
        for Y in continuaciones(w):
            eta = tuple(x for b in Y for x in b)
            su = suelta_de(frontera(Y), N)
            LY = cuentas(eta, ID, T9)
            st['continuaciones'] += 1
            j = 1
            for b in w:
                if len(b) == 2:
                    st['parejas de S miradas'] += 1
                    if men(LY[j - 1], LS[j - 1]) and men(LY[j + 1], LS[j + 1]) and su[j] and su[j + 1]:
                        st['parejas fuera de una junta, forma I'] += 1
                    if men(LS[j - 1], LY[j]) and men(LS[j + 1], LY[j + 2]) and su[j + 1] and su[j + 2]:
                        st['parejas fuera de una junta, forma II'] += 1
                j += len(b)
st['parejas fuera de una junta, forma I'] += 0
st['parejas fuera de una junta, forma II'] += 0
print('parejas de S y juntas en los casos minimos del regimen, con a anterior a b')
for k in sorted(st):
    print('  %-44s %d' % (k, st[k]))
