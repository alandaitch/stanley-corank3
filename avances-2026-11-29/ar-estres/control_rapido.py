"""Control: rapido.py contra realizar/nucleo.py y arreglos/control_coordinador2.general_check."""
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'realizar'))
import nucleo  # noqa: E402
import rapido  # noqa: E402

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
rng = random.Random(1)
# vectores h
casos = [(7, rapido.FANO, [2, 1, 1, 1, 1, 1, 1]), (7, rapido.FANO, [1, 2, 3, 1, 1, 1, 1]),
         (7, rapido.NOFANO, [2, 2, 1, 1, 1, 1, 1]), (7, rapido.NOFANO, [1, 1, 2, 1, 1, 2, 1]),
         (9, rapido.AG23, [1] * 9), (5, [(0, 1, 2)], [2, 1, 1, 1, 1])]
for m, big, w in casos:
    a, b = rapido.hvec_num(m, big, w), nucleo.hvec(m, big, w)
    print('h', w, a == b, a)
mal = 0
tot = 0
for t in range(300):
    m = rng.randint(3, 7)
    arr = {}
    for _ in range(m):
        p = (rng.randint(0, 6), rng.randint(0, 6))
        arr[p] = arr.get(p, 0) + rng.randint(1, 3)
    arr = [(x, y, w) for (x, y), w in arr.items()]
    if len(arr) < 3:
        continue
    r1 = rapido.hilbert(arr)
    h2, _, art = nucleo.hilbert(arr)
    g = gc([(x, y, 0) for x, y, _ in arr], [w for _, _, w in arr])
    r3 = None if g is None else tuple(g[0])
    tot += 1
    if not (r1 == (h2 if art else None) == r3):
        mal += 1
        if mal < 4:
            print('DIF', arr, r1, h2, r3)
print('arreglos', tot, 'diferencias', mal)
