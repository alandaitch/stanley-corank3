# Caso de prueba: grilla a x b de dobles con dos unidades en el infinito.
# Filas pasan por z1, columnas por z2. Las demás rectas son pares de dobles.
import sys, time
from base import *
from pilas_milp import solve_stack
a, b = int(sys.argv[1]), int(sys.argv[2])
tl = int(sys.argv[3]) if len(sys.argv) > 3 else 60
sec = [2*b + 1]*a + [2*a + 1]*b
pares = (a*b)*(a*b - 1)//2 - a*(b*(b-1)//2) - b*(a*(a-1)//2)
sec += [4]*(pares - 1)
n, K = 2*a*b + 2, 4
for p in ([1, 1] + [2]*(a*b - 2), [2]*(a*b - 1)):
    if sum(p) != n - K:
        continue
    t0 = time.time()
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=patron_tau(p))
    print("patron", p, why, round(time.time() - t0, 1))
    if fl:
        for t, comp in fl:
            print("  ", int(t), sorted([int(x) for x in comp], reverse=True), "orden:", [int(x) for x in comp])
