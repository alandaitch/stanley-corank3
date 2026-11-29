# Grilla a x b con dos unidades en el infinito: tope de tamaño para las partes finas.
import sys, time
from base import *
from milp2 import solve_stack
a, b = int(sys.argv[1]), int(sys.argv[2])
tl = int(sys.argv[3]) if len(sys.argv) > 3 else 60
sec = [2*b + 1]*a + [2*a + 1]*b
pares = (a*b)*(a*b - 1)//2 - a*(b*(b-1)//2) - b*(a*(a-1)//2)
sec += [4]*(pares - 1)
n, K = 2*a*b + 2, 4
p = [1, 1] + [2]*(a*b - 2)
for mf in (2, 3, 4):
    t0 = time.time()
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=patron_tau(p), max_fino=mf, capas_finas=2)
    print("tope fino", mf, why, round(time.time() - t0, 1))
    if fl:
        for t, comp in fl:
            print("  ", int(t), [int(x) for x in comp])
