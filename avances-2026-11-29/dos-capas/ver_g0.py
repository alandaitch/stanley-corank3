# Muestra la simulación del Algoritmo V en las fallas más chicas de exp_g0_*.log.
import json, sys
from alg_v import *
from base import *
fallas = [json.loads(l) for l in open(sys.argv[1]) if '"falla' in l]
fallas.sort(key=lambda o: o["n"])
for o in fallas[:int(sys.argv[2])]:
    q, pts = o["q"], o["pts"]; U = set(o["unidades"])
    w = {p: (1 if p in U else 2) for p in pts}
    P, la = pg_lines(q)
    lines = [frozenset(x) for x in restrict(pts, la)]
    L0 = [L for L in lines if U <= L and sum(w[p] for p in L) == o["K"]][0]
    n, K, sec = perfil(lines, w, L0)
    g = (n - K)//2
    E = lambda c: sum(1 for x in sec if x % 2 == 0 and x >= 2*c + 2)
    O = lambda c: sum(1 for x in sec if x % 2 == 1 and x >= 2*c + 3)
    print("n", n, "K", K, "u0", o["u0"], "a0", o["a0"], "x", g, "sec", sec)
    print(" unos", O(0), "doses", E(1), "treses", O(1), "marcas", [O(c) for c in range(2, 6)])
    ch, T, pisos = simular(n, K, sec, 0)
    print(" cadenas", ch)
    imp = 0
    for j, st in enumerate(pisos):
        print("  piso", j + 1, "total", n - 2*(j + 1), [(t, (T(v, j + 1) if t == "B" else v)) for t, v in st])
        imp += sum(1 for t, v in st if t == "C" and v % 2 == 1)
    print(" bolsillos impares", imp, "| partes impares disponibles", O(0) + O(1))
