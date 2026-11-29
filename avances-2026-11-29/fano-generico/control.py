"""Control: rapido.hilbert contra general_check (arreglos/control_coordinador2.py) en 20 arreglos.

Arreglos de 8 a 12 rectas, pesos chicos, la mitad con apices sobre rayos de otros (superposiciones).
"""
import os
import random

import rapido
import busca

AQUI = os.path.dirname(os.path.abspath(__file__))
ARR = os.path.join(AQUI, '..', 'arreglos')


def cargar_general_check():
    cwd = os.getcwd()
    os.chdir(ARR)
    try:
        src = open('control_coordinador2.py').read().split("random.seed(int(sys.argv[1]))")[0]
        ns = {'__name__': 'cc2'}
        exec(src, ns)
    finally:
        os.chdir(cwd)
    return ns['general_check']


gc = cargar_general_check()

if __name__ == '__main__':
    rng = random.Random(7)
    busca.B = 4
    ok = tot = 0
    while tot < 20:
        m = rng.randint(8, 12)
        arr = []
        for k in range(m):
            if arr and tot % 2 == 1 and rng.random() < 0.6:
                x, y = busca.sobre_rayo(rng.choice(arr), rng)
            else:
                x, y = rng.randint(-6, 6), rng.randint(-6, 6)
            arr.append((x, y, rng.randint(1, 2)))
        arr = busca.normal(arr)
        if len(arr) < 8:
            continue
        a = rapido.hilbert(arr)
        g = gc([(x, y, 0) for x, y, _ in arr], [w for _, _, w in arr])
        gg = None if g is None else tuple(g[0])
        tot += 1
        ok += (a == gg)
        print(tot, len(arr), a == gg, a)
    print("iguales", ok, "de", tot)
