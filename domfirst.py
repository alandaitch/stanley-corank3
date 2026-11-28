"""Estadistica: que puntos pueden ser el primero de una pila por dominancia."""
import random
import sys
from activity import line_table
from canon2 import instance
from domstack import search_dom, relabel
from nested import classes_through

mmax, trials, seed = (int(v) for v in sys.argv[1:4])
kind = sys.argv[4] if len(sys.argv) > 4 else "rand"
rng = random.Random(seed)
st = {"liviano": 0, "pesado": 0, "grado max": 0, "todos": 0, "ninguno": 0}
hist = {}
for tr in range(trials):
    m, lines = instance(kind, mmax, rng)
    sigma = list(range(m))
    rng.shuffle(sigma)
    m, lines = relabel(m, lines, sigma)
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    F = set()
    for x in range(m):
        try:
            if search_dom(m, lines, first=[x], limit=3 * 10**5) is not None:
                F.add(x)
        except TimeoutError:
            pass
    deg = {p: len(classes_through(Q, p, tab)) for p in Q}
    dmax = max(deg.values())
    st["liviano"] += (m - 1) in F
    st["pesado"] += 0 in F
    st["grado max"] += any(deg[p] == dmax and p in F for p in Q)
    st["todos"] += len(F) == m
    st["ninguno"] += len(F) == 0
    hist[m - len(F)] = hist.get(m - len(F), 0) + 1
print(kind, "mmax", mmax, "pruebas", trials, st, "malos por instancia:", sorted(hist.items()))
