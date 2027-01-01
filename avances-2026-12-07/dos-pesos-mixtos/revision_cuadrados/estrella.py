# §4: estrella de Möbius–Kantor. Espacio lineal, tabla, reglas simbólicas e ideales 3D.
import sys, signal, time
from collections import Counter
from lib import *

signal.alarm(int(sys.argv[1]) if len(sys.argv) > 1 else 900)

n, m = 5, 8
Qp = list(range(n))
Tp = list(range(n, n + m))
t = lambda i: n + (i % 8)


def star(variant):
    big = []
    for h in range(1, 5):
        b = h - 1
        big.append(frozenset({0, h, t(b), t(b + 4)}))
        for i in (b + 2, b + 6):
            big.append(frozenset({h, t(i), t(i + 1), t(i + 3)}))
    if variant:
        big.append(frozenset({1, 2, 3, 4}))
    return big


TAB = """2a a a 2a 2a
a 0 0 a a
0 2a a 0 0
2a a 0 2a 2a
a 0 w+a a a
0 2a w 0 0
w+a a w+a w+a a
w 0 w w 0"""
SYM = {'0': Z, 'a': A_, '2a': A2, 'w': W_, 'w+a': WA}
rows = [r.split() for r in TAB.splitlines()]
d = [[SYM[rows[i][j]] for i in range(m)] for j in range(n)]

out = []
# multiconjunto
ms = multiset(d)
out.append(('multiconjunto', dict(ms)))
assert ms == Counter({WA: 4, W_: 4, A_: 12, A2: 8}), ms

# reglas simbólicas con y sin unidad
e1 = check_symbolic(n, m, d, unitQ_cols={n - 3}, cT=2)
e0 = check_symbolic(n, m, d, unitQ_cols=set(), cT=2)
out.append(('fallas con unidad', e1))
out.append(('fallas sin unidad', e0))
assert e1 == [] and e0 == [('pureza', 2, 7, W_)]
# c_{n-1} = cantidad de 2a en la columna 4
assert [i for i in range(m) if d[4][i] == A2] == [0, 3]

tot_ideals = 0
tot_monos = 0
for variant in (False, True):
    big = star(variant)
    lines = all_lines(n + m, big)
    st, mono = classify(n, m, big)
    assert st == dict(H=0, C=4, V=0, V3=8), st
    assert is_rank3(range(n + m), lines)
    # cada par en una sola recta
    cnt = Counter()
    for L in lines:
        for pr in combinations(sorted(L), 2):
            cnt[pr] += 1
    assert all(cnt[pr] == 1 for pr in combinations(range(n + m), 2))
    LT3 = L3_of(Tp, lines)
    hQ = unit_hvector(Qp, lines)
    hT = unit_hvector(Tp, lines)
    out.append(('variante' if variant else 'estrella', 'L3(T)=%d' % LT3, 'hQ', hQ, 'hT', hT, dict(mono)))
    GQ = unit_ideal(n - 3, hQ, must_in=[(2, 0, 0)])
    GT = unit_ideal(m - 3, hT, must_out=[(0, 5, 0), (0, 2, 3)])
    assert GQ not in (None, 'unknown') and GT not in (None, 'unknown')
    assert check_unit(GQ, n - 3, hQ) and check_unit(GT, m - 3, hT)
    assert (2, 0, 0) in GQ and (0, 5, 0) not in GT and (0, 2, 3) not in GT
    for (w, a) in [(1, 1), (2, 2), (2, 1), (3, 2), (4, 3), (5, 2), (5, 3), (3, 1), (6, 2), (7, 2), (4, 1), (9, 2), (5, 1), (11, 3)]:
        wts = [w] * n + [a] * m
        M = sum(wts)
        exp = expected_third_diff(wts, lines)
        S = build_ideal(n, m, w, a, d, GQ, GT)
        ok, info = verify_ideal(S, M, exp)
        out.append((('variante' if variant else 'estrella'), (w, a), ok, info))
        assert ok, info
        tot_ideals += 1
        tot_monos += len(S)
        # control negativo: sin la unidad (2,0,0) en G_Q^0 la pureza debe fallar
        if (w, a) in [(1, 1), (7, 2)]:
            GQb = unit_ideal(n - 3, hQ, must_out=[(2, 0, 0)])
            if GQb not in (None, 'unknown'):
                S2 = build_ideal(n, m, w, a, d, GQb, GT)
                ok2, info2 = verify_ideal(S2, M, exp)
                out.append(('control sin unidad', (w, a), ok2, info2 if not ok2 else ''))
                assert not ok2
            else:
                out.append(('control sin unidad', (w, a), 'G_Q^0 sin (2,0,0) no existe'))
for o in out:
    print(o)
print('IDEALES', tot_ideals, 'MONOMIOS', tot_monos)
