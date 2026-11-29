# Variantes de la conjetura de colas: (a) sin tope u0 contra b_ext; (b) min(B, b_ext);
# (c) r_j >= min(u0, x-j) salvo el tope; (d) unidades U_j frente a rectas exteriores.
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from perfiles import lineas
from nucleo import pg_lines, restrict
from collections import Counter
st = Counter(); tes = {}
def probar(m, L):
    big = max(len(x) for x in L)
    for L0 in L:
        if len(L0) != big: continue
        x = m - len(L0)
        ch, why = dprime_chains(m, len(L0), [len(y) for y in L if y != L0 and len(y) >= 3])
        if ch is None: continue
        fl = pisos_con_cola(m, len(L0), ch)
        if fl is None: continue
        bext = sum(1 for y in L if not (y & L0))
        rs = [r for c, r in fl]
        a = sum(min(r, rp) for r, rp in zip(rs, [10**9] + rs[:-1]))
        st["(a)"] += 1
        if a < bext: st["(a) falla"] += 1; tes.setdefault("a", (m, sorted(map(sorted, L)), sorted(L0)))
        for u0 in range(1, x + 2):
            A = sum(min(r, rp, u0) for r, rp in zip(rs, [10**9] + rs[:-1]))
            B = sum(min(u0, i) for i in range(x))
            st["(b)"] += 1
            if A < min(B, bext): st["(b) falla"] += 1; tes.setdefault("b", (m, sorted(map(sorted, L)), sorted(L0), u0))
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_10.pkl", "rb"))
    for m in range(4, int(sys.argv[2]) + 1):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if any(len(y) == m for y in L): continue
            probar(m, L)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 30)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L])
print(json.dumps(st)); print(tes)
