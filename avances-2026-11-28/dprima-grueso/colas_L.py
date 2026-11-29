# Pérdida L = suma_j (U_j - min(r_j, r_{j-1})) con la regla de orden, frente a x - 1.
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from perfiles import lineas
from collections import Counter
st = Counter(); tes = []
def probar(m, L):
    big = max(len(y) for y in L); L0 = [y for y in L if len(y) == big][0]; x = m - big
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    if ch is None: return
    fl = pisos_con_cola(m, big, ch, orden=True)
    if fl is None: return
    rs = [r for c, r in fl]; Us = [c.count(1) for c, r in fl]
    Lp = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
    st["casos"] += 1; st["L <= x-1"] += Lp <= x - 1
    if Lp > x - 1 and len(tes) < 2: tes.append((m, x, Lp, ch, [c for c, r in fl]))
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_10.pkl", "rb"))
    for m in range(5, int(sys.argv[2]) + 1):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if not any(len(y) == m for y in L): probar(m, L)
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(3000):
        q = rng.choice([5, 7, 11]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 40)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L])
print(json.dumps(st)); print(tes)
