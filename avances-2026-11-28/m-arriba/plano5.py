# PG(2,5) con una recta de unidades y todo lo demás doble. a0 = 0, n = 56, K = 6.
# El ajuste es exacto: las etiquetas son 1..24. Sistema de pistas hallado a mano. Verificación contra h.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines
from haz import pisos_finos, anidan, verificar
q = 5; P, lines = pg_lines(q); L0 = lines[0]
w = {p: 2 for p in range(len(P))}; w.update({p: 1 for p in L0})
G = Geo(range(len(P)), lines, w)
pistas = [[24, 19, 15, 12], [23, 18, 14, 6], [22, 17, 13, 5], [21, 16, 8, 4], [20, 11, 7, 2], [10, 9, 3, 1]]
RU = [(q + 1) * q * (q - c) for c in range(1, q)]
assert RU == [sum(t[c] for t in pistas) for c in range(q - 1)]
pf, why = pisos_finos(len(P), q * q, [], pistas)
pisos = [(2, [2*x - (1 if t == 'e' else 0) for x, t, i in piso]) for piso in pf]
assert all(anidan(a[1], b[1], 2) for a, b in zip(pisos, pisos[1:]))
r = {"q": q, "n": G.n, "K": G.wl(frozenset(L0)), "RU": RU, "verificador": verificar(G, pisos)[1], "primer piso": pisos[0][1], "ultimo piso": pisos[-1][1]}
print(json.dumps(r)); open("plano5.log", "w").write(json.dumps(r) + "\n")
