# Suma formal Phi_A de los arreglos hallados por literal.py.
# Muestra si la igualdad K_A = K_N usa cancelaciones por masas iguales.
# Uso: python3 phi.py  (lee literal.log)
import os, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "arreglos"))
from arreglo import celdas, suma_formal

for linea in open(os.path.join(AQUI, "literal.log")):
    r = json.loads(linea)
    if not r["arreglo"]:
        continue
    ap = [(x, y) for x, y, w in r["arreglo"]]
    b = [w for x, y, w in r["arreglo"]]
    phi, caras = suma_formal(celdas(ap))
    print("a =", r["a"], " b =", b, " regiones =", caras)
    pormasa = {}
    for P, c in sorted(phi.items(), key=lambda t: sorted(t[0])):
        m = sum(b[i] for i in P)
        pormasa.setdefault(m, []).append((sorted(P), c))
        print("   P =", sorted(P), " masa =", m, " coef =", c)
    canc = {m: v for m, v in pormasa.items() if len(v) > 1}
    print("   masas con mas de un soporte:", canc)
