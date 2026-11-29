# Casos ajustados de la conjetura de colas: imprime D', pisos y colas cuando A - objetivo es mínimo.
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from perfiles import lineas
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); mejores = []
for m in range(5, 10):
    for gi, trip in enumerate(cat[m]):
        L = [frozenset(y) for y in lineas(m, trip)]
        if any(len(y) == m for y in L): continue
        big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big][:1]:
            x = m - big
            ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
            fl = pisos_con_cola(m, big, ch)
            rs = [r for c, r in fl]; bext = sum(1 for y in L if not (y & L0))
            for u0 in range(1, x + 1):
                A = sum(min(r, rp, u0) for r, rp in zip(rs, [10**9] + rs[:-1]))
                B = sum(min(u0, i) for i in range(x)); C = u0*(x//2)
                obj = min(B, C, bext)
                mejores.append((A - obj, m, gi, u0, A, B, C, bext, ch, [c for c, r in fl], rs))
mejores.sort(key=lambda t: t[0])
for t in mejores[:8]: print(t)
