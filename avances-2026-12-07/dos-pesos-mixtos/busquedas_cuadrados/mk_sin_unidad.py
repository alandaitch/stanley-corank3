import sys, signal
signal.alarm(int(sys.argv[1]))
sys.path.insert(0, '.')
from grid import buscar
n, m, H, C, V, V3 = 5, 8, 0, 4, 0, 8
for (w, a) in [(1, 1), (3, 2), (2, 1), (5, 2), (3, 1), (7, 2), (4, 1), (5, 1)]:
    c = {}
    for v, k in ((w, H + C), (a, V + C + V3), (w + a, C), (2 * a, V3)):
        c[v] = c.get(v, 0) + k
    D = buscar(n, m, w, a, c, filas2a=(0, 3), tope=900)
    r = 'SAT' if isinstance(D, list) else D
    print("w,a", w, a, "sin unidad:", r, flush=True)
    if isinstance(D, list):
        print(D, flush=True)
