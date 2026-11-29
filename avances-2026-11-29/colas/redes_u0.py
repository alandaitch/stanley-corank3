# Redes de AG(2,q) con r = q clases: A(u0) contra C = u0*floor(x/2) para u0 chico.
# Con una clase faltante, cada unidad puede usar un factor perfecto en cada recta de esa clase:
# E = u0 * x/2 es realizable para u0 <= q-2 (q impar). Así A(u0) < C da una N real que viola el criterio 9.1.
import sys
from base import *
from redes import red

for q in (7, 11, 13):
    m, L = red(q, q)
    L0 = next(y for y in L if len(y) == q)
    K, x, sec, b, bext = datos(m, L, L0)
    tr = []
    ch = dprima(m, K, sec, tr)
    libres = sorted(tr[-1]["final_libres"], reverse=True)
    fl = pisos(m, K, ch, orden=True)
    rs = [a for c, a, U in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    print("q=%d r=%d x=%d b=%d  filas libres más largas: %s" % (q, q, x, b, libres[:8]))
    for u0 in range(1, 8):
        A = sum(min(v, u0) for v in vs)
        C = u0*(x//2)
        lam = sum(libres[:u0])
        print("   u0=%d  A=%d  Lambda=%d  C=%d  %s" % (u0, A, lam, C, "criterio 9.1 FALLA con E=C" if A < C else ""))

# Arma la N de masa 243 (red de 11 clases, una unidad, 55 secantes) y la comprueba con el código de REV (sólo lectura).
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "revision", "continuacion", "dprima-grueso-2"))
from geo import Esp
from t_teo import datos, colas
from dp2 import dprima as dprima_rev, pisos_finos

q = 11
m, L = red(q, q)
P, lines = pg_lines(q)
afin = [i for i, p in enumerate(P) if p[0] == 1]
pos = {g: i for i, g in enumerate(afin)}
inf = [i for i, p in enumerate(P) if p[0] == 0]
falta = inf[q]                                   # la clase que la red no usa
clase = [[pos[g] for g in ln if g in pos] for ln in lines if falta in ln]
clase = [c for c in clase if len(c) == q]
L0p = next(y for y in L if len(y) == q)
u = m
bloques = [sorted(y) for y in L if len(y) >= 3 and y != L0p] + [sorted(L0p) + [u]]
for O in clase:
    fuera = [y for y in O if y not in L0p]
    assert len(fuera) == q - 1
    for i in range(0, q - 1, 2):
        bloques.append([u, fuera[i], fuera[i + 1]])
N = Esp(m + 1, bloques, [2]*m + [1])             # Esp comprueba que ningún par se repite
L0 = next(y for y in N.lines if y == frozenset(list(L0p) + [u]))
d = datos(N, L0)
assert d is not None
maxtr = max(len(T) for T in d["traz"])
print("N de masa %d: u0 = %d, a0 = %d, x = %d, E = %d; recta de S' más larga: %d (hipótesis del 9.1: %s)"
      % (N.n, d["u0"], d["a0"], d["x"], d["E"], maxtr, d["a0"] >= 2 and maxtr <= d["a0"]))
tam = [len(T) for T in d["traz"]]
ch = dprima_rev(d["x"] + d["a0"], d["a0"], tam)
v = colas(pisos_finos(d["x"] + d["a0"], d["a0"], ch, orden10=True))
A1 = sum(min(a, 1) for a in v)
print("criterio del Teorema 9.1 con el D' de REV: suma_j min(r_j, r_{j-1}, 1) = %d, E = %d: %s" % (A1, d["E"], "FALLA" if A1 < d["E"] else "vale"))
