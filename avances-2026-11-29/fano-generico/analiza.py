"""Defecto de los mejores arreglos: K_A - K_N por masa (masa = n - exponente).

Uso: python3 analiza.py SALIDA.jsonl [k]   (muestra los k mejores)
"""
import json
import os
import sys

import rapido

AQUI = os.path.dirname(os.path.abspath(__file__))
rs = [json.loads(l) for f in sys.argv[1].split(',') for l in open(os.path.join(AQUI, f))]
rs.sort(key=lambda r: r['mejor_dist'])
for r in rs[:int(sys.argv[2]) if len(sys.argv) > 2 else 3]:
    w, n, arr = r['pesos'], r['n'], r['mejor_arreglo']
    h = rapido.hvec_num(7, rapido.FANO, w)
    a = rapido.numerador(rapido.hilbert(arr), n)
    b = rapido.numerador(h, n)
    dif = {n - i: a[i] - b[i] for i in range(n + 1) if a[i] != b[i]}
    print(r['semilla'], 'd=%d' % r['mejor_dist'], 'rectas=%d' % len(arr),
          'pesos', sorted(x[2] for x in arr), 'K_A-K_N por masa:', dif)
    print('   ', arr)
