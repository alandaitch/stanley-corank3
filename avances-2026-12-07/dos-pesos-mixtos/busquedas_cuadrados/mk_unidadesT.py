import sys, signal
signal.alarm(int(sys.argv[1]))
sys.path.insert(0, '.')
from grid import buscar
n, m, H, C, V, V3 = 5, 8, 0, 4, 0, 8
for (w, a) in [(7, 2), (4, 1)]:
    c = {}
    for v, k in ((w, H + C), (a, V + C + V3), (w + a, C), (2 * a, V3)):
        c[v] = c.get(v, 0) + k
    D = buscar(n, m, w, a, c, filas2a=(0, 3), unidades_T=tuple(range(m - 2)), tope=1200)
    print("w,a", w, a, "sin unidad de G_Q, con todas las unidades de G_T:",
          'SAT' if isinstance(D, list) else D, flush=True)
    if isinstance(D, list):
        print(D, flush=True)
