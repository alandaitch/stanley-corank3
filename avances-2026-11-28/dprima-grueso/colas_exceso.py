# Compara la pérdida L con el exceso P = suma_{j<x} (n_j - 1)^+ y P con x - 1.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from collections import Counter
st = Counter(); rng = random.Random(21)
for it in range(3000):
    q = rng.choice([5, 7, 11]); P, lines = pg_lines(q)
    sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 40)))
    L = [frozenset(y) for y in restrict(sub, lines)]
    if any(len(y) == len(sub) for y in L): continue
    m = len(sub); big = max(len(y) for y in L); L0 = [y for y in L if len(y) == big][0]; x = m - big
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    if ch is None: continue
    fl = pisos_con_cola(m, big, ch, orden=True)
    rs = [r for c, r in fl]; Us = [c.count(1) for c, r in fl]
    Lp = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
    n = Counter()
    for c in ch:
        for lev, l in enumerate(c): n[l] += 2 if lev == 0 else 1
    Pex = sum(max(n[j] - 1, 0) for j in range(1, x))
    st["casos"] += 1; st["L <= P"] += Lp <= Pex; st["P <= x-1"] += Pex <= x - 1; st["max n_j"] = max(st["max n_j"], max(n[j] for j in range(1, x)) if x > 1 else 0)
print(json.dumps(st))
