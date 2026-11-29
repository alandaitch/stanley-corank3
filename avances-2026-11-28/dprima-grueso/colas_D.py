# Conjetura de colas, enunciado sólo sobre D' de un espacio simple S' con recta máxima L0'.
# A(u0) = suma_j min(r_j, r_{j-1}, u0). Cota objetivo: min(B, C, b_ext), con
# B = suma_{i<x} min(u0, i), C = u0*floor(x/2), b_ext = rectas de S' que no cortan L0'.
import sys, json, pickle, itertools, random
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from perfiles import lineas
from nucleo import pg_lines, restrict
from collections import Counter
st = Counter(); testigo = None
def probar(m, L):
    global testigo
    big = max(len(x) for x in L)
    for L0 in L:
        if len(L0) != big: continue
        x = m - len(L0)
        sec = [len(y) for y in L if y != L0 and len(y) >= 3]
        ch, why = dprime_chains(m, len(L0), sec)
        if ch is None: st["D' falla"] += 1; continue
        fl = pisos_con_cola(m, len(L0), ch)
        if fl is None: st["sin pisos"] += 1; continue
        bext = sum(1 for y in L if not (y & L0))
        for u0 in range(1, x + 2):
            A = 0; rp = 10**9
            for comp, r in fl: A += min(r, rp, u0); rp = r
            obj = min(sum(min(u0, i) for i in range(x)), u0*(x//2), bext)
            st["casos"] += 1
            if A < obj:
                st["fallas"] += 1
                if testigo is None or m < testigo[0]: testigo = (m, sorted(map(sorted, L)), sorted(L0), u0, A, obj)
            break_ = None
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_10.pkl", "rb"))
    for m in range(4, int(sys.argv[2]) + 1):
        for trip in cat[m]:
            L = [frozenset(y) for y in lineas(m, trip)]
            if any(len(y) == m for y in L): continue
            probar(m, L)
else:
    rng = random.Random(1)
    for it in range(int(sys.argv[2])):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 30)))
        L = [frozenset(y) for y in restrict(sub, lines)]
        if any(len(y) == len(sub) for y in L): continue
        idx = {p: i for i, p in enumerate(sub)}
        probar(len(sub), [frozenset(idx[p] for p in y) for y in L])
print(json.dumps(st)); print("testigo", testigo)
