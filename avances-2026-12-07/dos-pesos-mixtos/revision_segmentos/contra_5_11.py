# Pedido extra del coordinador: posible contraejemplo al Lema DS′ con (n,m,H,C,V,V3) = (5,11,0,10,0,5).
#  1. Espacio lineal: pares, tipos, cuentas, modelo por punto.
#  2. Cuadrícula de un peso del marco para w/a = 7/2 y 4: sin unidades, con la unidad (n-3,0,0)
#     y, porque Q es uniforme, con todas las unidades (j, n-3-j, 0) de la cara z = 0.
#  3. Lo mismo con w/a = 3 y 3/2.
#  4. Lo mismo que 2 con unidades de G_T^0 en la última columna (filas 1 a m-3).
#  5. DS′ propio.
#  6. Si aparece una cuadrícula, se busca G_T^0 o G_Q^0 por z3 y se arma el ideal 3D completo.
#     Para todo w >= a: con la unidad (n-3,0,0) y con la cara z = 0.
#  7. La cuadrícula para todo w con la cara z = 0 se prueba en ocho pesos con el ideal 3D.
# Multiconjunto exacto M. Última columna: <= a, o 2a en cualquier fila 3b.
import sys, signal, time, json
from collections import Counter
sys.path.insert(0, '.')
sys.path.insert(1, '../revision_cuadrados')
from lib_seg import *
import lib as libc
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
TOPE = int(sys.argv[2]) if len(sys.argv) > 2 else 600
signal.alarm(SEG + 60)
t0 = time.time()
n, m = 5, 11
H, C, V, V3 = 0, 10, 0, 5
# Q: q1..q5 -> 0..4. T: t0 -> 5, u_k -> 5 + 2k - 1, u_k' -> 5 + 2k.
q = lambda k: k - 1
t0p = 5
u = lambda k: 5 + 2 * k - 1
up = lambda k: 5 + 2 * k
grandes = [frozenset({q(k), t0p, u(k), up(k)}) for k in range(1, 6)]
CUAD = [(4, 5, u(1), u(3)), (2, 3, u(1), up(4)), (2, 4, up(1), up(5)), (3, 5, up(1), u(2)), (1, 4, u(2), up(3)),
        (3, 4, up(2), u(5)), (1, 5, up(2), up(4)), (1, 2, u(3), u(5)), (2, 5, up(3), u(4)), (1, 3, u(4), up(5))]
grandes += [frozenset({q(a_), q(b_), x, y}) for (a_, b_, x, y) in CUAD]
print('1. Espacio')
rectas = completa(n + m, grandes)
cnt = Counter()
for pr in combinations(range(n + m), 2):
    cnt[pr] = sum(1 for L in rectas if set(pr) <= L)
assert all(v == 1 for v in cnt.values())
tm = tipos_mixtos(n, rectas)
assert tm == Counter({(2, 2): 10, (1, 3): 5}), tm
monoQ = [L for L in rectas if all(x < n for x in L) and len(L) >= 3]
monoT = [L for L in rectas if all(x >= n for x in L) and len(L) >= 3]
L3T = sum(1 for L in rectas if len(L & set(range(n, n + m))) == 3)
print('   espacio lineal: cada par en una sola recta. Tipos', dict(tm), 'rectas', len(rectas))
print('   rectas monocromas de 3 o más puntos: Q', len(monoQ), 'T', len(monoT), ' L3(T) =', L3T)
print('   modelo por punto:', modelo_por_punto_dp(n, m, H, C, V, V3), ' holgura', n * m - 2 * H - 4 * C - 2 * V - 3 * V3)
hQ = libc.unit_hvector(list(range(n)), rectas)
hT = libc.unit_hvector(list(range(n, n + m)), rectas)
print('   h de Q', hQ, '(símplice completo:', hQ == [(k + 1) * (k + 2) // 2 for k in range(n - 2)], ')  h de T', hT)
print('   tope de la Proposición E con unidad:', (n // 2) * (m // 2) + 1, ' C =', C)
sys.stdout.flush()

VAL = {Z: (0, 0), A: (0, 1), A2: (0, 2), W: (1, 0), WA: (1, 1)}


def marco(w, a, unidades_q=(), gt_filas=(), timeout_ms=600000, simbolico=False):
    """Cuadrícula de un peso (o para todo w >= a si simbolico) con el multiconjunto M."""
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    val = [[z3.Int('d_%d_%d' % (j, i)) for i in range(m)] for j in range(n)]
    for j in range(n):
        for i in range(m):
            S.add(val[j][i] >= 0, val[j][i] <= 4)
    cuenta = lambda x: z3.Sum([z3.If(val[j][i] == x, 1, 0) for j in range(n) for i in range(m)])
    S.add(cuenta(WA) == C, cuenta(W) == H + C, cuenta(A) == V + C + V3, cuenta(A2) == V3)
    for i in range(m):
        x = val[n - 1][i]
        S.add(z3.Or(x == Z, x == A, z3.And(x == A2, i % 3 == 0)) if i % 3 == 0 else z3.Or(x == Z, x == A))
    if simbolico:
        al = lambda x: z3.If(x >= W, 1, 0)
        be = lambda x: z3.If(x == A, 1, z3.If(x == A2, 2, z3.If(x == WA, 1, 0)))
        le = lambda p_, q_: z3.And(p_ <= 0, p_ + q_ <= 0)
        for j in range(n):
            for i in range(m):
                x = val[j][i]
                S.add(le(al(x) - (n - 1 - j), be(x) - (m - 1 - i)))
                if j < n - 1:
                    S.add(le(al(x) - al(val[j + 1][i]) - 1, be(x) - be(val[j + 1][i])))
                if i < m - 1:
                    S.add(le(al(x) - al(val[j][i + 1]), be(x) - be(val[j][i + 1]) - 1))
                if i == m - 1:
                    S.add(le(al(x) - 1, be(x)))
                ok = [x == Z, z3.And(al(x) == n - 1 - j, be(x) == m - 1 - i)]
                if j < n - 1:
                    ok.append(z3.And(al(x) - al(val[j + 1][i]) == 1, be(x) - be(val[j + 1][i]) == 0))
                if i < m - 1:
                    ok.append(z3.And(al(x) - al(val[j][i + 1]) == 0, be(x) - be(val[j][i + 1]) == 1))
                if i == m - 1 and j in unidades_q:
                    ok.append(x == W)
                if j == n - 1 and i in gt_filas:
                    ok.append(x == A)
                S.add(z3.Or(ok))
        return S, val
    num = lambda x: z3.If(x == A, a, z3.If(x == A2, 2 * a, z3.If(x == W, w, z3.If(x == WA, w + a, 0))))
    for j in range(n):
        for i in range(m):
            x = val[j][i]
            b = (n - 1 - j) * w + (m - 1 - i) * a
            S.add(num(x) <= b)
            if j < n - 1:
                S.add(num(x) - num(val[j + 1][i]) <= w)
            if i < m - 1:
                S.add(num(x) - num(val[j][i + 1]) <= a)
            if i == m - 1:
                S.add(num(x) <= w)
            ok = [x == Z, num(x) == b]
            if j < n - 1:
                ok.append(num(x) - num(val[j + 1][i]) == w)
            if i < m - 1:
                ok.append(num(x) - num(val[j][i + 1]) == a)
            if i == m - 1 and j in unidades_q:
                ok.append(num(x) == w)        # sucesor en G_Q: (j, n-3-j, 0)
            if j == n - 1 and i in gt_filas:
                ok.append(num(x) == a)        # sucesor en G_T: (0, m-3-i, i)
            S.add(z3.Or(ok))
    return S, val


def verifica_num(d, w, a, unidades_q=(), gt_filas=()):
    """Verificador numérico propio para un peso. Devuelve fallas y unidades usadas."""
    nu = lambda x: VAL[x][0] * w + VAL[x][1] * a
    f, uq, ut = [], [], []
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            b = (n - 1 - j) * w + (m - 1 - i) * a
            dd = nu(x)
            if dd > b: f.append(('h<0', j, i))
            if j < n - 1 and dd - nu(d[j + 1][i]) > w: f.append(('mono_h', j, i))
            if i < m - 1 and dd - nu(d[j][i + 1]) > a: f.append(('mono_v', j, i))
            if i == m - 1 and dd > w: f.append(('borde_fila', j, i))
            if j == n - 1 and not (x in (Z, A) or (x == A2 and i % 3 == 0)): f.append(('borde_col', j, i))
            if dd > 0 and dd < b:
                ok = (j < n - 1 and dd - nu(d[j + 1][i]) == w) or (i < m - 1 and dd - nu(d[j][i + 1]) == a)
                if not ok and i == m - 1 and j in unidades_q and dd == w:
                    ok = True; uq.append(j)
                if not ok and j == n - 1 and i in gt_filas and dd == a:
                    ok = True; ut.append(i)
                if not ok: f.append(('pureza', j, i))
    return f, uq, ut


def ideal_3d(d, w, a, uq, ut, filas2a):
    """Busca G_Q^0 y G_T^0 por z3 y verifica el ideal 3D completo."""
    GQ = libc.unit_ideal(n - 3, hQ, must_in=[(j, n - 3 - j, 0) for j in uq])
    GT = libc.unit_ideal(m - 3, hT, must_in=[(0, m - 3 - i, i) for i in ut],
                         must_out=[(0, m - 3 - i, i) for i in filas2a], timeout_ms=600000)
    if GQ in (None, 'unknown') or GT in (None, 'unknown'):
        return 'sin ideal unitario: G_Q %s, G_T %s' % (type(GQ).__name__ if GQ not in (None, 'unknown') else GQ,
                                                         type(GT).__name__ if GT not in (None, 'unknown') else GT)
    wts = [w] * n + [a] * m
    S = libc.build_ideal(n, m, w, a, [[VAL[x] for x in col] for col in d], GQ, GT)
    ok, info = libc.verify_ideal(S, sum(wts), libc.expected_third_diff(wts, rectas))
    return ('ideal 3D ok, %d monomios' % info) if ok else ('ideal 3D FALLA %s' % (info,))


resultados = []
CARA = set(range(0, n - 2))   # columnas 0..n-3: unidades (j, n-3-j, 0)
GTF = set(range(1, m - 2))     # filas 1..m-3


def corre(etiqueta, w, a, uq, gtf):
    t1 = time.time()
    S, val = marco(w, a, uq, gtf, timeout_ms=TOPE * 1000)
    r = S.check()
    rec = dict(caso=etiqueta, w=w, a=a, unidades_q=sorted(uq), gt_filas=sorted(gtf), res=str(r), dt=round(time.time() - t1, 1))
    if r == z3.sat:
        mdl = S.model()
        d = [[mdl.eval(val[j][i]).as_long() for i in range(m)] for j in range(n)]
        f, uq_us, ut_us = verifica_num(d, w, a, uq, gtf)
        assert not f, f
        filas2a = [i for i in range(m) if d[n - 1][i] == A2]
        rec.update(grilla=dibuja(d), unidades_q_usadas=sorted(set(uq_us)), gt_usadas=sorted(set(ut_us)), filas2a=filas2a)
        rec['ideal'] = ideal_3d(d, w, a, sorted(set(uq_us)), sorted(set(ut_us)), filas2a)
        # ¿Vale la misma cuadrícula para todo w >= a?
        fs, _ = verifica(n, m, d, unidades_q=set(uq_us))
        rec['vale_para_todo_w'] = (not fs) and not ut_us
    resultados.append(rec)
    print('  ', etiqueta, 'w/a = %d/%d' % (w, a), rec['res'], '%.1fs' % rec['dt'],
          {k: rec[k] for k in ('unidades_q_usadas', 'gt_usadas', 'filas2a', 'ideal', 'vale_para_todo_w') if k in rec})
    if 'grilla' in rec:
        print('   ' + rec['grilla'].replace('\n', '\n   '))
    sys.stdout.flush()


print('2 y 3. Cuadrícula de un peso')
for (w, a) in [(7, 2), (4, 1), (3, 1), (3, 2)]:
    corre('sin unidades', w, a, set(), set())
    corre('unidad (n-3,0,0)', w, a, {n - 3}, set())
    corre('cara z=0 de G_Q', w, a, CARA, set())
print('4. Con unidades de G_T^0 en la última columna')
for (w, a) in [(7, 2), (4, 1)]:
    corre('G_T, sin unidad de G_Q', w, a, set(), GTF)
    corre('G_T y unidad (n-3,0,0)', w, a, {n - 3}, GTF)
print('5. DS′ propio')
r = resuelve_ds(n, m, H, C, V, V3, timeout_ms=TOPE * 1000)
print('   DS′:', 'sat' if not isinstance(r, str) else r)
# Para todo w >= a con las unidades de la cara z = 0 (Q uniforme)
print('6. Para todo w >= a (criterio del cono)')
for etiqueta, uq in [('unidad (n-3,0,0)', {n - 3}), ('cara z=0 de G_Q', CARA)]:
    S, val = marco(1, 1, uq, set(), timeout_ms=TOPE * 1000, simbolico=True)
    rr = S.check()
    print('  ', etiqueta, rr)
    if rr == z3.sat:
        mdl = S.model()
        d = [[mdl.eval(val[j][i]).as_long() for i in range(m)] for j in range(n)]
        fs, us = verifica(n, m, d, unidades_q=uq)
        print('   verificador propio:', fs, 'unidades usadas', us)
        print('   ' + dibuja(d).replace('\n', '\n   '))
        if etiqueta.startswith('cara'):
            # 7. La misma cuadrícula en varios pesos: verificador numérico e ideal 3D completo.
            print('7. Ideales 3D de esa cuadrícula en varios pesos')
            filas2a = [i for i in range(m) if d[n - 1][i] == A2]
            for (w, a) in [(1, 1), (2, 1), (3, 2), (3, 1), (4, 1), (7, 2), (5, 1), (9, 2)]:
                f, uq_us, _ = verifica_num(d, w, a, uq, set())
                res7 = ideal_3d(d, w, a, sorted(set(uq_us)), [], filas2a) if not f else 'falla %s' % f[:3]
                print('   w/a = %d/%d' % (w, a), 'verificador numérico:', 'ok' if not f else f[:3],
                      'unidades', sorted(set(uq_us)), res7)
                resultados.append(dict(caso='cara z=0, todo w', w=w, a=a, ideal=res7, unidades_q_usadas=sorted(set(uq_us))))
                sys.stdout.flush()
with open('contra_5_11.jsonl', 'w') as fo:
    for rec in resultados:
        fo.write(json.dumps(rec) + '\n')
print('FIN %.0fs' % (time.time() - t0))
