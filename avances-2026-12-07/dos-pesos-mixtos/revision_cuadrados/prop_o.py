# Proposición O: búsqueda SAT (z3) de soluciones del modelo M0, tal como lo define la nota.
# Uso: python3 prop_o.py TOPE_SEG SALIDA
import sys, signal, time, json
import z3

TOPE = int(sys.argv[1]) if len(sys.argv) > 1 else 600
OUT = sys.argv[2] if len(sys.argv) > 2 else 'prop_o.jsonl'
signal.alarm(TOPE + 30)
t0 = time.time()


def m0_model(n, m, w, a, C, V3, H=0, V=0, borders=True, purity='todas', unit=False, gt_units=False,
             cT_max=None, timeout_ms=120000):
    """Modelo M0.
    purity='todas': toda celda con d>0 necesita sucesor en la cuadrícula (texto de la nota).
    purity='h>0': solo celdas con altura positiva (celdas vacías exentas).
    unit=True: la celda (n-3, m-1) con d=w puede usar la unidad de G_Q^0.
    gt_units=True: celdas a de la columna n-1 pueden usar unidades de G_T (fuera de M0)."""
    vals = sorted(set([0, a, 2 * a, w, w + a]))
    cnt = {v: 0 for v in vals}
    cnt[a] += C + V3 + V
    cnt[2 * a] += V3
    cnt[w] += H + C
    cnt[w + a] += C
    nz = sum(cnt[v] for v in vals if v != 0)
    cnt[0] += n * m - nz
    if cnt[0] < 0:
        return 'imposible', None
    X = [[{v: z3.Bool('x_%d_%d_%d' % (j, i, v)) for v in vals} for i in range(m)] for j in range(n)]
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    b = lambda j, i: (n - 1 - j) * w + (m - 1 - i) * a
    for j in range(n):
        for i in range(m):
            S.add(z3.PbEq([(X[j][i][v], 1) for v in vals], 1))
            for v in vals:
                if v > b(j, i):
                    S.add(z3.Not(X[j][i][v]))
    for v in vals:
        S.add(z3.PbEq([(X[j][i][v], 1) for j in range(n) for i in range(m)], cnt[v]))
    for j in range(n):
        for i in range(m):
            for v1 in vals:
                if j < n - 1:
                    for v2 in vals:
                        if v1 - v2 > w:
                            S.add(z3.Not(z3.And(X[j][i][v1], X[j + 1][i][v2])))
                if i < m - 1:
                    for v2 in vals:
                        if v1 - v2 > a:
                            S.add(z3.Not(z3.And(X[j][i][v1], X[j][i + 1][v2])))
    if borders:
        for j in range(n):
            for v in vals:
                if v > w:
                    S.add(z3.Not(X[j][m - 1][v]))
        # columna n-1: <= a, salvo 2a en filas 3b con b < c_{n-1} (prefijo de filas 0,3,6,...)
        for i in range(m):
            for v in vals:
                if v > a and not (v == 2 * a and i % 3 == 0):
                    S.add(z3.Not(X[n - 1][i][v]))
        rows3 = [i for i in range(m) if i % 3 == 0]
        for k in range(1, len(rows3)):
            S.add(z3.Implies(X[n - 1][rows3[k]][2 * a], X[n - 1][rows3[k - 1]][2 * a]))
        if cT_max is not None and cT_max < len(rows3):
            S.add(z3.Not(X[n - 1][rows3[cT_max]][2 * a]))
    for j in range(n):
        for i in range(m):
            for v in vals:
                if v == 0:
                    continue
                if purity == 'h>0' and v == b(j, i):
                    continue
                opts = []
                if j < n - 1 and (v - w) in X[j + 1][i]:
                    opts.append(X[j + 1][i][v - w])
                if i < m - 1 and (v - a) in X[j][i + 1]:
                    opts.append(X[j][i + 1][v - a])
                if unit and j == n - 3 and i == m - 1 and v == w:
                    opts.append(z3.BoolVal(True))
                if gt_units and j == n - 1 and v == a:
                    opts.append(z3.BoolVal(True))
                S.add(z3.Implies(X[j][i][v], z3.Or(opts) if opts else z3.BoolVal(False)))
    res = S.check()
    if res == z3.sat:
        mdl = S.model()
        grid = [[next(v for v in vals if z3.is_true(mdl.eval(X[j][i][v]))) for j in range(n)] for i in range(m)]
        return 'sat', grid
    return str(res), None


def check_grid(n, m, w, a, grid, C, V3, purity='todas'):
    """Comprobación directa de una solución (independiente de la codificación)."""
    d = lambda j, i: grid[i][j]
    from collections import Counter
    c = Counter(grid[i][j] for i in range(m) for j in range(n))
    want = Counter()
    want[a] += C + V3; want[2 * a] += V3; want[w] += C; want[w + a] += C
    want[0] += n * m - sum(want.values())
    if c != want:
        return False
    for j in range(n):
        for i in range(m):
            x = d(j, i)
            if j < n - 1 and x - d(j + 1, i) > w: return False
            if i < m - 1 and x - d(j, i + 1) > a: return False
            bb = (n - 1 - j) * w + (m - 1 - i) * a
            if x > bb: return False
            if x > 0 and not (purity == 'h>0' and x == bb):
                ok = (j < n - 1 and d(j + 1, i) == x - w) or (i < m - 1 and d(j, i + 1) == x - a)
                if not ok: return False
    return True


if __name__ == '__main__':
    f = open(OUT, 'w')
    results = {'unsat': 0, 'sat': 0, 'otro': 0}
    sat_list = []
    W_GT3 = [(7, 2), (4, 1), (10, 3), (13, 4)]
    inst = []
    for n in (1, 3, 5, 7, 9):
        for m in (1, 2, 4, 5, 7, 8, 10, 11):
            if n * m > 90:
                continue
            for C in range(0, n * m // 4 + 1):
                rest = n * m - 4 * C
                if rest % 3:
                    continue
                inst.append((n, m, C, rest // 3))
    inst.sort(key=lambda t: t[0] * t[1])
    print('instancias', len(inst), flush=True)
    for (n, m, C, V3) in inst:
        for (w, a) in W_GT3:
            for borders, purity in ((False, 'todas'), (True, 'todas'), (False, 'h>0')):
                if time.time() - t0 > TOPE:
                    break
                if (w, a) != (7, 2) and not (borders is False and purity == 'todas'):
                    continue
                st, g = m0_model(n, m, w, a, C, V3, borders=borders, purity=purity)
                rec = dict(n=n, m=m, C=C, V3=V3, w=w, a=a, borders=borders, purity=purity, res=st)
                if st == 'sat':
                    rec['grid'] = g
                    rec['check'] = check_grid(n, m, w, a, g, C, V3, purity)
                    sat_list.append(rec)
                    results['sat'] += 1
                elif st == 'unsat':
                    results['unsat'] += 1
                else:
                    results['otro'] += 1
                f.write(json.dumps(rec) + '\n'); f.flush()
    print(json.dumps(results), 'segundos', round(time.time() - t0, 1))
    for r in sat_list[:10]:
        print('SAT', r)
