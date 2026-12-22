#!/usr/bin/env python3
# cruce11.py -- revisor: cruza con fuerza bruta literal (cruce10) una muestra de los casos finales
# del Teorema de la anfitriona con c=11: una ventana de cada 7, de las 140.
import itertools, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
c = 11; m, n = c - 3, c - 2
wins = []
for y in range(3, c - 3):
    for x in range(2, y):
        for v in range(1, x):
            for u in range(0, v):
                for h in range(1, c - 3):
                    for p in range(0, h):
                        if h <= y: continue
                        for b in range(1, c - 3):
                            for a in range(0, b):
                                if {u, v, x, y, p, h, a, b} != set(range(c - 3)): continue
                                wins.append(((a, b), (p, h), (u, v), (x, y)))
print('casos finales con c=11:', len(wins))
paso = int(sys.argv[1]) if len(sys.argv) > 1 else 7
sel = wins[::paso]
def run(w):
    (a, b), (p, h), (u, v), (x, y) = w
    r = subprocess.run(['./cruce10', str(c), '%d,%d' % (a, b), '%d,%d;%d,%d' % (p, h, m, n), '%d,%d;%d,%d' % (u, v, x, y), '1'], capture_output=True, text=True)
    return r.stdout.strip()
with ThreadPoolExecutor(max_workers=4) as ex:
    outs = list(ex.map(run, sel))
dif = 0
for o in outs:
    print(o)
    if 'diferencias con el programa rapido=0' not in o: dif += 1
print('ventanas cruzadas=%d con diferencias=%d' % (len(sel), dif))
