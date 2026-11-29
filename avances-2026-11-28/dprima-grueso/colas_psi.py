# Versión numérica de la conjetura de colas: objetivo min(B, C, Psi) con
# Psi = C(x,2) - suma_{i>=1} R_i (cota de E por pares, Prop. 10.1). También por piso.
import sys, json, random, pickle
from math import comb
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from perfiles import lineas
from collections import Counter
st = Counter(); tes = []
def probar(m, L, orden):
    big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]; x = m - big
    sec = [len(y) for y in L if y != L0 and len(y) >= 3]
    ch, why = dprime_chains(m, big, sec)
    if ch is None: return
    fl = pisos_con_cola(m, big, ch, orden=orden)
    if fl is None: return
    rs = [r for c, r in fl]
    Psi = comb(x, 2) - sum(comb(s - 1, 2) for s in sec)
    for u0 in range(1, x + 2):
        A = sum(min(r, rp, u0) for r, rp in zip(rs, [10**9] + rs[:-1]))
        obj = min(sum(min(u0, i) for i in range(x)), u0*(x//2), Psi)
        st["casos"] += 1
        if A < obj:
            st["fallas"] += 1
            if len(tes) < 2: tes.append((m, sorted(map(sorted, L)), sorted(L0), u0, A, obj, rs))
orden = sys.argv[3] == "orden"
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(5, 10):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if not any(len(y) == m for y in L): probar(m, L, orden)
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(2000):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 30)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L], orden)
print(json.dumps(st)); print(tes)
