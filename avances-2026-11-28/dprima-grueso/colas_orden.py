# Regla de orden por primera etiqueta decreciente: unidades del medio, U_1 >= x y conjetura de colas.
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from perfiles import lineas
from collections import Counter
st = Counter()
def probar(m, L):
    big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]; x = m - big
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    if ch is None: return
    fl = pisos_con_cola(m, big, ch, orden=True)
    if fl is None: st["sin pisos"] += 1; return
    rs = [r for c, r in fl]; Us = [c.count(1) for c, r in fl]
    st["casos"] += 1
    st["sin unidades del medio"] += all(U == r for U, r in zip(Us, rs))
    st["U_1 >= x"] += Us[0] >= x
    lab = [l for c in ch for l in c if l < x]
    st["etiquetas < k distintas"] += len(lab) == len(set(lab))
    bext = sum(1 for y in L if not (y & L0))
    for u0 in range(1, x + 1):
        A = sum(min(r, rp, u0) for r, rp in zip(rs, [10**9] + rs[:-1]))
        st["u0"] += 1; st["colas ok"] += A >= min(sum(min(u0, i) for i in range(x)), u0*(x//2), bext)
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(5, 10):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if not any(len(y) == m for y in L): probar(m, L)
else:
    rng = random.Random(3)
    for it in range(int(sys.argv[2])):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 30)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L])
print(json.dumps(st))
