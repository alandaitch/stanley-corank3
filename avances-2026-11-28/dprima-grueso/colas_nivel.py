# Versión por niveles: para todo t >= 1, #{j : min(r_j, r_{j-1}) >= t} >= min(floor(x/2), floor(b_ext/t)).
# Implica la Conjetura 10.2 para todo u0 (descomposición por unidades). Regla de orden.
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from perfiles import lineas
from collections import Counter
st = Counter(); tes = []
def probar(m, L, orden=True):
    big = max(len(y) for y in L)
    for L0 in [y for y in L if len(y) == big]:
        x = m - big
        ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
        if ch is None: continue
        fl = pisos_con_cola(m, big, ch, orden=orden)
        if fl is None: continue
        rs = [r for c, r in fl]; v = [min(r, rp) for r, rp in zip(rs, [10**9] + rs[:-1])]
        bext = sum(1 for y in L if not (y & L0))
        ok = all(sum(1 for a in v if a >= t) >= min(x // 2, bext // t) for t in range(1, x + 2))
        st["casos"] += 1; st["ok"] += ok
        if not ok and len(tes) < 2: tes.append((m, sorted(map(sorted, L)), sorted(L0), rs, bext))
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, 10):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if not any(len(y) == m for y in L): probar(m, L)
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(int(sys.argv[3])):
        q = rng.choice([5, 7, 11]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 40)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L])
print(json.dumps(st)); print(tes)
