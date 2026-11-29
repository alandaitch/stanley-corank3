"""Estrés de la proposición 4 numérica con datos ajustados: se agregan rectas hasta que una
propiedad del lema 1 deja de valer. Así b queda cerca de la cota (2) y (1) queda cerca de la igualdad.
Uso: python3 p1_numD_tight.py SEMILLA CANTIDAD KMAX kMAX
"""
import sys, random
from p1_dprima import *
seed, cnt, KM, kM = map(int, sys.argv[1:5])
rng = random.Random(seed)
fails = []; done = 0; slack = {}
while done < cnt:
    K = rng.randint(3, KM); k = rng.randint(2, kM)
    top = rng.randint(2, K - 1)
    ms = [top]
    if not lemma1_props(K, k, ms)[0]:
        continue
    bias = rng.random()
    for _ in range(500):
        m = top if rng.random() < bias else rng.randint(2, top)
        if lemma1_props(K, k, ms + [m])[0]:
            ms.append(m)
        elif rng.random() < 0.3:
            break
    ok, J, b, _ = lemma1_props(K, k, ms)
    assert ok
    done += 1
    s = b - (k // 2 + J * (J + 1) // 2)
    slack[min(s, 5)] = slack.get(min(s, 5), 0) + 1
    ch, err = dprima(K, k, ms)
    if err:
        fails.append((K, k, sorted(ms), err)); continue
    e2 = check_chains(K, k, ms, ch)
    if e2:
        fails.append((K, k, sorted(ms), e2)); continue
    for order in ('bricks_first', 'random'):
        try:
            fl = floors(K, k, ch, order, rng)
        except AssertionError as e:
            fails.append((K, k, sorted(ms), 'pisos ' + str(e))); break
        if window_ok(fl) is not None:
            fails.append((K, k, sorted(ms), 'ventana')); break
print('casos', done, 'holgura de (2):', dict(sorted(slack.items())), 'fallas', len(fails))
for f in fails[:10]: print(f)
