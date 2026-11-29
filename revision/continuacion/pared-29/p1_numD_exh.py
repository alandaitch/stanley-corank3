"""Exhaustivo: todos los datos (K, k, multiconjunto de m_L>=2) con las cuatro propiedades,
para K<=KMAX, k<=kMAX. Corre D', cadenas, pisos y ventanas. Corta a los 150 s.
Uso: python3 p1_numD_exh.py KMAX kMAX
"""
import sys, time
from math import comb
from p1_dprima import *
KM, kM = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time(); tot = 0; fails = []; cut = False
def gen(vals, i, budget, cur):
    if i == len(vals):
        yield list(cur); return
    m = vals[i]; c = comb(m + 1, 2); j = 0
    while j * c <= budget:
        yield from gen(vals, i + 1, budget - j * c, cur + [m] * j)
        j += 1
done_pairs = []
for K in range(3, KM + 1):
    for k in range(2, kM + 1):
        A = K * k + comb(k, 2)
        vals = list(range(2, min(K - 1, k + 1) + 1))
        for ms in gen(vals, 0, A - k // 2, []):
            if not ms: continue
            ok, J, b, _ = lemma1_props(K, k, ms)
            if not ok: continue
            tot += 1
            ch, err = dprima(K, k, ms)
            if err: fails.append((K, k, ms, err)); continue
            e2 = check_chains(K, k, ms, ch)
            if e2: fails.append((K, k, ms, e2)); continue
            fl = floors(K, k, ch)
            if window_ok(fl) is not None: fails.append((K, k, ms, 'ventana'))
            if time.time() - t0 > 150: cut = True; break
        if cut: break
        done_pairs.append((K, k))
    if cut: break
print('datos', tot, 'fallas', len(fails), 'corte' if cut else 'completo', 'último par completo', done_pairs[-1] if done_pairs else None)
for f in fails[:5]: print(f)
