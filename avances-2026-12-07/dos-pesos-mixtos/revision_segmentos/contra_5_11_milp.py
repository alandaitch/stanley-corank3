# Control cruzado de contra_5_11.py con otro método: programa lineal entero (HiGHS, scipy.milp).
# Parte 1. Mismo problema: cuadrícula de un peso del marco para (n,m,H,C,V,V3) = (5,11,0,10,0,5).
# Parte 2. Otros vectores de la familia de familia.py, con w/a = 7/2:
#   con la sola unidad (n-3,0,0) se espera infactible (cota de holgura nula);
#   con la cara z = 0 de G_Q^0 entera se registra el resultado, sin expectativa.
# Variables binarias x[j][i][v], una por celda y rebaja. Reglas como desigualdades lineales.
# Última columna: <= a, o 2a en cualquier fila 3b. Multiconjunto exacto M.
# Uso: python3 contra_5_11_milp.py SEGUNDOS
import sys, signal, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
signal.alarm(SEG + 30)
NV = 5


def cuentas(n, m, H, C, V, V3):
    return {0: n * m - (H + C) - (V + C + V3) - C - V3, 1: V + C + V3, 2: V3, 3: H + C, 4: C}


def resuelve(n, m, vec, w, a, unidades_q=(), gt_filas=(), limite=300):
    CUENTA = cuentas(n, m, *vec)
    val = (0, a, 2 * a, w, w + a)
    idx = lambda j, i, v: (j * m + i) * NV + v
    N = n * m * NV
    filas, lo, hi = [], [], []

    def fila(coefs, l, h):
        r = np.zeros(N)
        for k, c in coefs:
            r[k] += c
        filas.append(r); lo.append(l); hi.append(h)

    ub = np.ones(N)
    for j in range(n):
        for i in range(m):
            fila([(idx(j, i, v), 1) for v in range(NV)], 1, 1)
            b = (n - 1 - j) * w + (m - 1 - i) * a
            for v in range(NV):
                if val[v] > b:
                    ub[idx(j, i, v)] = 0                     # d <= b
                if i == m - 1 and val[v] > w:
                    ub[idx(j, i, v)] = 0                     # borde de fila
                if j == n - 1 and not (v in (0, 1) or (v == 2 and i % 3 == 0)):
                    ub[idx(j, i, v)] = 0                     # borde de columna
            dji = [(idx(j, i, v), val[v]) for v in range(NV)]
            if j < n - 1:                                    # d(j,i) - d(j+1,i) <= w
                fila(dji + [(idx(j + 1, i, v), -val[v]) for v in range(NV)], -np.inf, w)
            if i < m - 1:                                    # d(j,i) - d(j,i+1) <= a
                fila(dji + [(idx(j, i + 1, v), -val[v]) for v in range(NV)], -np.inf, a)
            for v in range(1, NV):                           # pureza
                if val[v] >= b:
                    continue
                if i == m - 1 and j in unidades_q and val[v] == w:
                    continue                                 # sucesor en G_Q
                if j == n - 1 and i in gt_filas and val[v] == a:
                    continue                                 # sucesor en G_T
                apoyo = []
                if j < n - 1:
                    apoyo += [idx(j + 1, i, u) for u in range(NV) if val[u] == val[v] - w]
                if i < m - 1:
                    apoyo += [idx(j, i + 1, u) for u in range(NV) if val[u] == val[v] - a]
                fila([(idx(j, i, v), 1)] + [(k, -1) for k in apoyo], -np.inf, 0)
    for v in range(NV):
        fila([(idx(j, i, v), 1) for j in range(n) for i in range(m)], CUENTA[v], CUENTA[v])
    res = milp(c=np.zeros(N), constraints=LinearConstraint(np.array(filas), lo, hi), integrality=np.ones(N),
               bounds=Bounds(np.zeros(N), ub), options={'time_limit': limite, 'disp': False})
    if res.status == 0:
        x = np.round(res.x).astype(int)
        d = [[next(v for v in range(NV) if x[idx(j, i, v)]) for i in range(m)] for j in range(n)]
        return 'sat', d
    if res.status == 2:
        return 'unsat', None
    return 'desconocido(%d)' % res.status, None


def verifica(n, m, vec, d, w, a, unidades_q=(), gt_filas=()):
    """Verificador numérico, reescrito aparte del de contra_5_11.py."""
    CUENTA = cuentas(n, m, *vec)
    val = (0, a, 2 * a, w, w + a)
    f = []
    cnt = [sum(1 for j in range(n) for i in range(m) if d[j][i] == v) for v in range(NV)]
    if any(cnt[v] != CUENTA[v] for v in range(NV)):
        f.append(('multiconjunto', cnt))
    for j in range(n):
        for i in range(m):
            dd, b = val[d[j][i]], (n - 1 - j) * w + (m - 1 - i) * a
            if dd > b: f.append(('h<0', j, i))
            if i == m - 1 and dd > w: f.append(('fila', j, i))
            if j == n - 1 and not (d[j][i] in (0, 1) or (d[j][i] == 2 and i % 3 == 0)): f.append(('col', j, i))
            if j < n - 1 and dd - val[d[j + 1][i]] > w: f.append(('mono_h', j, i))
            if i < m - 1 and dd - val[d[j][i + 1]] > a: f.append(('mono_v', j, i))
            if 0 < dd < b:
                ok = (j < n - 1 and dd - val[d[j + 1][i]] == w) or (i < m - 1 and dd - val[d[j][i + 1]] == a)
                ok = ok or (i == m - 1 and j in unidades_q and dd == w)
                ok = ok or (j == n - 1 and i in gt_filas and dd == a)
                if not ok: f.append(('pureza', j, i))
    return f


NOM = ('0', 'A', '2A', 'W', 'WA')


def dibuja(n, m, d):
    return '\n'.join(' '.join('%2s' % NOM[d[j][i]] for j in range(n)) for i in range(m))


t0 = time.time()
anomalias = 0


def caso(n, m, vec, w, a, uq, gt, esperado, muestra=False, limite=300):
    global anomalias
    t1 = time.time()
    r, d = resuelve(n, m, vec, w, a, uq, gt, limite)
    extra = ''
    if d is not None:
        f = verifica(n, m, vec, d, w, a, uq, gt)
        extra = 'verificador: %s' % ('ok' if not f else f[:4])
        if f:
            anomalias += 1
    if esperado is not None and r != esperado:
        anomalias += 1
    print('%s w/a = %d/%d unidades G_Q %s filas G_T %s -> %s (esperado %s) %.1fs %s'
          % ((n, m) + tuple(vec), w, a, list(uq), list(gt) if gt else [], r, esperado, time.time() - t1, extra))
    if muestra and d is not None:
        print('  ' + dibuja(n, m, d).replace('\n', '\n  '))
    sys.stdout.flush()


print('Parte 1: (5,11,0,10,0,5)')
n, m, vec = 5, 11, (0, 10, 0, 5)
GT = tuple(range(1, m - 2))
for (w, a), uq, gt, esperado in [((7, 2), (), (), 'unsat'), ((7, 2), (n - 3,), (), 'unsat'),
                                 ((4, 1), (), (), 'unsat'), ((4, 1), (n - 3,), (), 'unsat'),
                                 ((13, 4), (n - 3,), (), 'unsat'), ((10, 1), (n - 3,), (), 'unsat'),
                                 ((7, 2), (0, 1, 2), (), 'sat'), ((4, 1), (0, 1, 2), (), 'sat'),
                                 ((3, 1), (), (), 'sat'), ((3, 1), (n - 3,), (), 'sat'),
                                 ((3, 2), (), (), 'sat'), ((3, 2), (n - 3,), (), 'sat'),
                                 ((7, 2), (), GT, 'sat'), ((4, 1), (), GT, 'sat'),
                                 ((7, 2), (n - 3,), GT, 'sat'), ((4, 1), (n - 3,), GT, 'sat')]:
    caso(n, m, vec, w, a, uq, gt, esperado)
print('Parte 2: otros vectores de la familia, w/a = 7/2')
for (n, m, vec) in [(7, 11, (0, 14, 0, 7)), (7, 13, (0, 17, 1, 7)), (9, 11, (0, 18, 0, 9))]:
    if time.time() - t0 > SEG * 0.8:
        print('cortado por tiempo')
        break
    caso(n, m, vec, 7, 2, (n - 3,), (), 'unsat', limite=600)
    caso(n, m, vec, 7, 2, tuple(range(n - 2)), (), None, muestra=True, limite=600)
print('ANOMALIAS', anomalias)
print('FIN %.0fs' % (time.time() - t0))
