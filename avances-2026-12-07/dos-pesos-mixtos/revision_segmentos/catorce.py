# Los 14 vectores de la §5.
#  a. DS′ los resuelve: constructor, cruce con z3 y verificador.
#  b. DS′ sin colgantes (g = gl = 0): ¿alcanza?
#  c. Una lectura de DS (ternas alineadas, c_j + gamma_j no decreciente, colgante sin relleno
#     ni verticales): ¿falla en los 14 y resuelve una muestra de los demás?
#  d. Realizabilidad por SAT propio, con tope de tiempo.
# Uso: python3 catorce.py SEG TOPE_REALIZ_SEG MUESTRA
import sys, signal, time, random
from collections import Counter
sys.path.insert(0, '.')
from lib_seg import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 2400
TOPE_R = int(sys.argv[2]) if len(sys.argv) > 2 else 120
MUESTRA = int(sys.argv[3]) if len(sys.argv) > 3 else 300
signal.alarm(SEG + 60)
t0 = time.time()
CATORCE = [(4, 6, 0, 5, 0, 1), (4, 7, 0, 3, 0, 5), (4, 10, 0, 3, 0, 9), (5, 10, 1, 1, 4, 12), (6, 8, 0, 8, 0, 5),
           (6, 8, 0, 11, 0, 1), (6, 10, 0, 5, 0, 13), (6, 10, 0, 8, 0, 9), (6, 10, 0, 11, 0, 5), (6, 10, 0, 14, 0, 1),
           (8, 8, 0, 12, 0, 5), (8, 8, 0, 15, 0, 1), (8, 10, 0, 16, 0, 5), (8, 10, 0, 19, 0, 1)]

print('a. DS′ en los 14')
for vec in CATORCE:
    n, m, H, C, V, V3 = vec
    assert modelo_por_punto_dp(*vec)
    r = resuelve_ds(*vec, timeout_ms=120000)
    assert not isinstance(r, str), (vec, r)
    sol, val = r
    d, f, u = comprueba_sol(sol, val, (H, C, V, V3))
    assert not f
    print('  ', vec, 'holgura', n * m - 2 * H - 4 * C - 2 * V - 3 * V3, 'rasgos', dict(rasgos(sol, d)))

print('b. DS′ sin colgantes')
for vec in CATORCE:
    r = resuelve_ds(*vec, timeout_ms=120000, extra=lambda var: [z3.Sum(var['gam']) == 0])
    print('  ', vec, 'sin colgantes:', 'sat' if not isinstance(r, str) else r)


def extra_DS(var):
    n = len(var['c'])
    out = []
    for j in range(n):
        out.append(z3.Implies(var['gam'][j] == 1, z3.And(var['v'][j] == 0, var['z'][j] == 0)))
        if j < n - 1:
            out.append(var['c'][j] + var['gam'][j] <= var['c'][j + 1] + var['gam'][j + 1])
    return out


print('c. Lectura de DS')
res14 = Counter()
for vec in CATORCE:
    r = resuelve_ds(*vec, timeout_ms=120000, extra=extra_DS)
    res14['sat' if not isinstance(r, str) else r] += 1
    if not isinstance(r, str):
        print('   DS resuelve', vec)
print('   en los 14:', dict(res14))
rng = random.Random(3)
otros = []
for n in range(2, 9):
    for m in range(3, 11):
        for v in candidatos(n, m, 1):
            if (n, m) + v not in CATORCE and modelo_por_punto_dp(n, m, *v):
                otros.append((n, m) + v)
print('   vectores del rango (sin los 14):', len(otros))
muestra = rng.sample(otros, min(MUESTRA, len(otros)))
resm = Counter()
for vec in muestra:
    r = resuelve_ds(*vec, timeout_ms=60000, extra=extra_DS)
    k = 'sat' if not isinstance(r, str) else r
    resm[k] += 1
    if k != 'sat':
        print('   DS no resuelve', vec, k)
print('   en la muestra de', len(muestra), ':', dict(resm), '%.0fs' % (time.time() - t0))
sys.stdout.flush()


def realizable(n, m, H, C, V, V3, tope_ms):
    Q = list(range(n))
    T = list(range(n, n + m))
    S = z3.Solver()
    S.set('timeout', tope_ms)
    cubre = {}
    grupos = {'C': [], 'V3': [], 'H': [], 'V': []}

    def nueva(nombre, pts, tipo):
        x = z3.Bool(nombre)
        grupos[tipo].append(x)
        for pr in combinations(sorted(pts), 2):
            cubre.setdefault(pr, []).append(x)
        return x
    if C:
        for qq in combinations(Q, 2):
            for tt in combinations(T, 2):
                nueva('c_%d_%d_%d_%d' % (qq + tt), qq + tt, 'C')
    if V3:
        for q in Q:
            for ttt in combinations(T, 3):
                nueva('x_%d_%d_%d_%d' % ((q,) + ttt), (q,) + ttt, 'V3')
    if H:
        for qq in combinations(Q, 2):
            for t in T:
                nueva('h_%d_%d_%d' % (qq + (t,)), qq + (t,), 'H')
    if V:
        for q in Q:
            for tt in combinations(T, 2):
                nueva('v_%d_%d_%d' % ((q,) + tt), (q,) + tt, 'V')
    for pr, lst in cubre.items():
        if len(lst) > 1:
            S.add(z3.AtMost(*lst, 1))
    for tipo, val in (('C', C), ('V3', V3), ('H', H), ('V', V)):
        if grupos[tipo]:
            S.add(z3.PbEq([(x, 1) for x in grupos[tipo]], val))
    # ruptura de simetría: grados por punto de Q no crecientes (grado = rectas mixtas grandes)
    gr = []
    for q in Q:
        gr.append(z3.Sum([z3.If(x, 1, 0) for pr, lst in cubre.items() if pr[0] == q and pr[1] >= n for x in lst]))
    for q in range(n - 1):
        S.add(gr[q] >= gr[q + 1])
    r = S.check()
    return str(r)


print('d. Realizabilidad')
for vec in CATORCE:
    if time.time() - t0 > SEG - TOPE_R:
        print('   sin tiempo para', vec)
        continue
    t1 = time.time()
    r = realizable(*vec, TOPE_R * 1000)
    print('  ', vec, r, '%.1fs' % (time.time() - t1))
    sys.stdout.flush()
print('FIN %.0fs' % (time.time() - t0))
