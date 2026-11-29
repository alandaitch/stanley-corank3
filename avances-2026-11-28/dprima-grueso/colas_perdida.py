# Pérdida L = suma_j (U_j - min(r_j, r_{j-1})) frente a K' y al número de cadenas.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from g0b import pisos_con_cola
from dprima import dprime_chains
from nucleo import pg_lines, restrict
from collections import Counter
rng = random.Random(7); st = Counter(); mx = Counter()
for it in range(1500):
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    sub = rng.sample(range(len(P)), rng.randint(8, min(len(P), 30)))
    L = [frozenset(y) for y in restrict(sub, lines)]
    if any(len(y) == len(sub) for y in L): continue
    m = len(sub); big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    if ch is None: continue
    fl = pisos_con_cola(m, big, ch)
    rs = [r for c, r in fl]; Us = [c.count(1) for c, r in fl]
    perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
    bmid = sum(1 for y in L if y != L0 and (y & L0))
    st["casos"] += 1; st["L<=K'"] += perd <= big; st["L<=cadenas"] += perd <= len(ch); st["L<=bmid"] += perd <= bmid; st["L<=x"] += perd <= m - big; st["D total"] += sum(U - r for U, r in zip(Us, rs)); st["subidas"] += sum(max(r - rp, 0) for r, rp in zip(rs[1:], rs[:-1]))
    mx["L-K' max"] = max(mx["L-K' max"], perd - big); mx["L-bmid max"] = max(mx["L-bmid max"], perd - bmid)
print(json.dumps(st), json.dumps(mx))
