"""Lista las sigma buenas de una instancia, en rangos de peso (0 = mas pesado)."""
import random
import sys

from base import ag23, fano, pesos, catalogo3
from lider import Lider

nombre, semilla, modo = sys.argv[1], int(sys.argv[2]), sys.argv[3]
tope = int(sys.argv[4]) if len(sys.argv) > 4 else 40
rng = random.Random(semilla)
if nombre == "fano":
    m, R = fano()
elif nombre == "ag23":
    m, R = ag23()
else:
    m, R = rng.choice(catalogo3(int(nombre), int(nombre)))
a = pesos(m, rng, modo)
orden = sorted(range(m), key=lambda x: (-a[x], x))
rango = {x: i for i, x in enumerate(orden)}
L = Lider(m, R, a)
sols = L.buscar(todas=True)
print("rectas", R)
print("pesos por rango", [a[x] for x in orden], "rectas en rangos", sorted(tuple(sorted(rango[x] for x in l)) for l in R))
print("sigmas buenas:", len(sols), "de", "m! =", __import__("math").factorial(m))
por_primero = {}
for s in sols:
    por_primero.setdefault(rango[s[0]], []).append(s)
for r in sorted(por_primero):
    print("primer centro r%d: %d sigmas" % (r, len(por_primero[r])))
dec = [s for s in sols if all(rango[s[i]] < rango[s[i + 1]] for i in range(1, m - 1))]
print("con cola decreciente en peso (R1):", [[rango[x] for x in s] for s in dec])
for s in sols[:tope]:
    print(" ".join("r%d" % rango[x] for x in s))
