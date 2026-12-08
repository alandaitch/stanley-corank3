# ¿Existe un patrón simbólico válido para todo w >= a en la estrella
# (a) sin ninguna unidad (M0 uniforme), (b) solo con unidades de G_T, (c) solo con la unidad de G_Q?
import z3, signal
from lib import *
from estrella import star
signal.alarm(900)
n, m = 5, 8
VALS = [Z, A_, A2, W_, WA]
CNT = {Z: 12, A_: 12, A2: 8, W_: 4, WA: 4}

def search(gq_unit, gt_units, cTmax=2):
    X = [[{v: z3.Bool('x_%d_%d_%s' % (j, i, v)) for v in VALS} for i in range(m)] for j in range(n)]
    S = z3.Solver(); S.set('timeout', 300000)
    U = [z3.Bool('u_%d' % i) for i in range(m)]  # unidad de G_T usada en la fila i
    for j in range(n):
        for i in range(m):
            S.add(z3.PbEq([(X[j][i][v], 1) for v in VALS], 1))
            b = (n - 1 - j, m - 1 - i)
            for v in VALS:
                if not universal_le0(sub(v, b)):
                    S.add(z3.Not(X[j][i][v]))
    for v in VALS:
        S.add(z3.PbEq([(X[j][i][v], 1) for j in range(n) for i in range(m)], CNT[v]))
    for j in range(n):
        for i in range(m):
            for v1 in VALS:
                for v2 in VALS:
                    if j < n - 1 and not universal_le0(sub(sub(v1, v2), W_)):
                        S.add(z3.Not(z3.And(X[j][i][v1], X[j + 1][i][v2])))
                    if i < m - 1 and not universal_le0(sub(sub(v1, v2), A_)):
                        S.add(z3.Not(z3.And(X[j][i][v1], X[j][i + 1][v2])))
            # bordes
            if i == m - 1:
                for v in VALS:
                    if not universal_le0(sub(v, W_)): S.add(z3.Not(X[j][i][v]))
            if j == n - 1:
                for v in VALS:
                    if v == A2 and i % 3 == 0 and i // 3 < cTmax: continue
                    if not universal_le0(sub(v, A_)): S.add(z3.Not(X[j][i][v]))
            # pureza universal
            b = (n - 1 - j, m - 1 - i)
            for v in VALS:
                if v == Z or sub(b, v) == (0, 0):
                    continue
                opts = []
                if j < n - 1:
                    tgt = sub(v, W_)
                    if tgt in X[j + 1][i]: opts.append(X[j + 1][i][tgt])
                if i < m - 1:
                    tgt = sub(v, A_)
                    if tgt in X[j][i + 1]: opts.append(X[j][i + 1][tgt])
                if gq_unit and j == n - 3 and i == m - 1 and v == W_:
                    opts.append(z3.BoolVal(True))
                if gt_units and j == n - 1 and v == A_:
                    opts.append(U[i])
                S.add(z3.Implies(X[j][i][v], z3.Or(opts) if opts else z3.BoolVal(False)))
    res = S.check()
    if res != z3.sat:
        return str(res), None, None
    mdl = S.model()
    g = [[next(v for v in VALS if z3.is_true(mdl.eval(X[j][i][v]))) for j in range(n)] for i in range(m)]
    units = [i for i in range(m) if z3.is_true(mdl.eval(U[i]))]
    return 'sat', g, units

names = {Z: '0', A_: 'a', A2: '2a', W_: 'w', WA: 'w+a'}
for lab, gq, gt in [('sin unidades', False, False), ('solo G_T', False, True), ('solo G_Q', True, False)]:
    st, g, units = search(gq, gt)
    print(lab, st, 'unidades G_T' if gt else '', units if gt else '')
    if g:
        for row in g: print('   ', [names[x] for x in row])
        if gt:
            d = [[g[i][j] for i in range(m)] for j in range(n)]
            need = [(0, m - 3 - i, i) for i in range(m) if d[n - 1][i] == A_ and (i == m - 1 or d[n - 1][i + 1] != Z)]
            out = [(0, m - 3 - i, i) for i in range(m) if d[n - 1][i] == A2]
            for variant in (False, True):
                lines = all_lines(n + m, star(variant))
                hT = unit_hvector(list(range(n, n + m)), lines); hQ = unit_hvector(list(range(n)), lines)
                GT = unit_ideal(m - 3, hT, must_in=need, must_out=out)
                print('    variante' if variant else '    estrella', 'G_T^0 con', need, 'sin', out, ':', 'existe' if GT not in (None, 'unknown') else GT)
                if GT not in (None, 'unknown'):
                    GQ = unit_ideal(n - 3, hQ)
                    oks = []
                    for (w, a) in [(1, 1), (3, 2), (2, 1), (5, 2), (7, 2), (4, 1), (9, 2)]:
                        wts = [w] * n + [a] * m
                        S_ = build_ideal(n, m, w, a, d, GQ, GT)
                        oks.append(((w, a), verify_ideal(S_, sum(wts), expected_third_diff(wts, lines))[0]))
                    print('     ideales 3D', oks)
