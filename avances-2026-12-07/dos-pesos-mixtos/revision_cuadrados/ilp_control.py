# Controles positivos del ILP: instancias fuera de la hipótesis que la DFS resuelve (deben ser factibles).
import signal; signal.alarm(110)
from ilp_m0 import m0_ilp
for (n, m, C, V3) in [(4, 4, 4, 0), (2, 4, 2, 0), (4, 3, 0, 4), (3, 6, 0, 6), (5, 6, 3, 6), (6, 8, 6, 8), (7, 9, 6, 13)]:
    st, msg = m0_ilp(n, m, 7, 2, C, V3, borders=False, time_limit=60)
    print((n, m, C, V3), {0: 'factible', 2: 'infactible'}.get(st, st), flush=True)
