"""Estrés de la forma numérica de la proposición 4 de INF.
Datos al azar (K, k, m_L) con las cuatro propiedades del lema 1; corre D', cadenas, pisos y ventanas.
Uso: python3 p1_numD.py SEMILLA CANTIDAD KMAX kMAX
"""
import sys, random
from p1_dprima import *

seed, cnt, KM, kM = map(int, sys.argv[1:5])
rng = random.Random(seed)
tried = good = 0
fails = []
while good < cnt and tried < cnt * 200:
    tried += 1
    K = rng.randint(3, KM)
    k = rng.randint(2, kM)
    nl = rng.randint(1, 3 * K + k)
    top = rng.randint(2, K - 1)
    mode = rng.random()
    ms = []
    for _ in range(nl):
        if mode < 0.5:
            ms.append(rng.randint(2, top))
        else:
            ms.append(top if rng.random() < 0.6 else rng.randint(2, top))
    ok, J, b, det = lemma1_props(K, k, ms)
    if not ok:
        continue
    good += 1
    ch, err = dprima(K, k, ms)
    if err:
        fails.append((K, k, sorted(ms), err)); continue
    e2 = check_chains(K, k, ms, ch)
    if e2:
        fails.append((K, k, sorted(ms), e2)); continue
    for order in ('bricks_first', 'units_first', 'random'):
        try:
            fl = floors(K, k, ch, order, rng)
        except AssertionError as e:
            fails.append((K, k, sorted(ms), 'pisos ' + str(e))); break
        w = window_ok(fl)
        if w is not None:
            fails.append((K, k, sorted(ms), 'ventana %s' % order)); break
        # conteo de partes
        for c in range(2, J + 3):
            tc = sum(1 for comp in fl for (wd, _) in comp if wd == c)
            want = sum(1 for m in ms if m + 1 >= c + 1)
            if tc != want:
                fails.append((K, k, sorted(ms), 'conteo c=%d' % c)); break
print('intentos', tried, 'con hipótesis', good, 'fallas', len(fails))
for f in fails[:10]:
    print(f)
