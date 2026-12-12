import sys, signal
signal.alarm(900)
sys.path.insert(0, '.')
from unif import buscar_unif, mostrar
n, m = 5, 8
cuenta = {'W': 4, 'WA': 4, 'A': 12, '2A': 8}
for fil in [(0, 3), (0, 3, 6), ()]:
    P = buscar_unif(n, m, cuenta, filas2a=fil, unidadQ=n - 3, tope=300)
    print("filas2a", fil, "->", "SAT" if isinstance(P, list) else P, flush=True)
    if isinstance(P, list):
        mostrar(P, n, m)
        print([[P[j][i] for i in range(m)] for j in range(n)])
        break
P = buscar_unif(n, m, cuenta, filas2a=(0, 3, 6), unidadQ=None, tope=300)
print("sin unidad:", "SAT" if isinstance(P, list) else P)
