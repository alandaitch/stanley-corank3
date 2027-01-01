# Proposición E: tope de rebajas w+a. Búsqueda z3 propia.
# Cuadrícula n x m con valores 0, a, 2a, w, w+a y multiconjunto libre.
# Reglas: d <= b, monotonías, bordes (fila m-1 <= w; columna n-1 <= a salvo 2a en filas 3b,
# b < cantidad de 2a), pureza con la sola excepción de la unidad (n-3, 0, 0) de G_Q^0.
# Pide C >= tope + 1 (se espera insatisfacible) y C = tope (se espera satisfacible).
# Uso: python3 prop_e.py SEG SALIDA
import sys, signal, time, json
from collections import Counter
sys.path.insert(0, '.')
from lib_seg import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
SALIDA = sys.argv[2] if len(sys.argv) > 2 else 'prop_e.jsonl'
signal.alarm(SEG + 60)
t0 = time.time()


def modelo(n, m, pesos, unidad, simbolico=False, borde_col=True, timeout_ms=120000):
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    val = [[z3.Int('d_%d_%d' % (j, i)) for i in range(m)] for j in range(n)]
    for j in range(n):
        for i in range(m):
            S.add(val[j][i] >= 0, val[j][i] <= 4)
    cT = z3.Sum([z3.If(val[n - 1][i] == A2, 1, 0) for i in range(m)])
    if borde_col:
        for i in range(m):
            x = val[n - 1][i]
            ok2a = z3.And(x == A2, cT > i // 3) if i % 3 == 0 else z3.BoolVal(False)
            S.add(z3.Or(x == Z, x == A, ok2a))
    familias = []
    if simbolico:
        familias.append(None)
    familias += list(pesos)
    for fam in familias:
        if fam is None:
            # todo w >= a: formas lineales y criterio del cono
            al = lambda x: z3.If(x >= W, 1, 0)
            be = lambda x: z3.If(x == A, 1, z3.If(x == A2, 2, z3.If(x == WA, 1, 0)))
            le0 = lambda p, q: z3.And(p <= 0, p + q <= 0)
            for j in range(n):
                for i in range(m):
                    x = val[j][i]
                    S.add(le0(al(x) - (n - 1 - j), be(x) - (m - 1 - i)))
                    if j < n - 1:
                        y = val[j + 1][i]
                        S.add(le0(al(x) - al(y) - 1, be(x) - be(y)))
                    if i < m - 1:
                        y = val[j][i + 1]
                        S.add(le0(al(x) - al(y), be(x) - be(y) - 1))
                    if i == m - 1:
                        S.add(le0(al(x) - 1, be(x)))
                    vacia = z3.And(al(x) == n - 1 - j, be(x) == m - 1 - i)
                    ok = []
                    if j < n - 1:
                        y = val[j + 1][i]
                        ok.append(z3.And(al(x) - al(y) == 1, be(x) - be(y) == 0))
                    if i < m - 1:
                        y = val[j][i + 1]
                        ok.append(z3.And(al(x) - al(y) == 0, be(x) - be(y) == 1))
                    if unidad and j == n - 3 and i == m - 1:
                        ok.append(x == W)
                    S.add(z3.Or([x == Z, vacia] + ok))
            continue
        w, a = fam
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
                if unidad and j == n - 3 and i == m - 1:
                    ok.append(num(x) == w)
                S.add(z3.Or(ok))
    C = z3.Sum([z3.If(val[j][i] == WA, 1, 0) for j in range(n) for i in range(m)])
    return S, val, C


def tope(n, m, unidad):
    return (n // 2) * (m // 2) + ((n % 2) if unidad else 0)


def corre(n, m, pesos, unidad, objetivo, simbolico=False, borde_col=True, timeout_ms=120000):
    S, val, C = modelo(n, m, pesos, unidad, simbolico, borde_col, timeout_ms)
    S.add(C >= objetivo)
    t1 = time.time()
    r = S.check()
    out = dict(n=n, m=m, pesos=pesos, simb=simbolico, unidad=unidad, C=objetivo,
               borde_col=borde_col, res=str(r), dt=round(time.time() - t1, 2))
    if r == z3.sat:
        mdl = S.model()
        d = [[mdl.eval(val[j][i]).as_long() for i in range(m)] for j in range(n)]
        out['C_hallado'] = sum(1 for col in d for x in col if x == WA)
        out['grilla'] = dibuja(d)
    return out


f = open(SALIDA, 'w')
cnt = Counter()
anomalias = []


def registra(o, esperado):
    f.write(json.dumps(o) + '\n')
    f.flush()
    key = (o['res'], esperado)
    cnt[key] += 1
    if esperado is not None and o['res'] != esperado and o['res'] != 'unknown':
        anomalias.append(o)
        print('ANOMALIA', o)
    sys.stdout.flush()


# Bloque 1: un peso, w/a = 7/2. Tope + 1 con y sin unidad: insatisfacible.
# Tope exacto: satisfacible. Para n impar, tope con unidad sin la unidad: insatisfacible.
tableros = [(n, m) for n in range(2, 9) for m in range(2, 11) if n * m <= 64]
for (n, m) in tableros:
    if time.time() - t0 > SEG * 0.55:
        break
    for unidad in ([False, True] if n >= 3 else [False]):
        T = tope(n, m, unidad)
        registra(corre(n, m, [(7, 2)], unidad, T + 1), 'unsat')
        registra(corre(n, m, [(7, 2)], unidad, T), 'sat')
    if n % 2 == 1 and n >= 3 and m >= 2:
        registra(corre(n, m, [(7, 2)], False, tope(n, m, True)), 'unsat' if m >= 2 else 'sat')
print('bloque 1', dict(cnt), '%.0fs' % (time.time() - t0))

# Bloque 2: otros pesos con w > 3a y varios pesos juntos, en tableros medianos.
otros = [[(13, 4)], [(4, 1)], [(7, 2), (3, 2)], [(7, 2), (4, 1), (13, 4)]]
for (n, m) in [(3, 6), (3, 7), (4, 6), (4, 7), (5, 5), (5, 6), (5, 7), (6, 6), (7, 6)]:
    if time.time() - t0 > SEG * 0.8:
        break
    for pesos in otros:
        for unidad in (False, True):
            T = tope(n, m, unidad)
            registra(corre(n, m, pesos, unidad, T + 1), 'unsat')
print('bloque 2', dict(cnt), '%.0fs' % (time.time() - t0))

# Bloque 3: validez para todo w >= a (criterio del cono). El tope se alcanza.
for (n, m) in [(3, 6), (4, 6), (5, 6), (5, 8), (6, 6), (7, 6)]:
    if time.time() - t0 > SEG * 0.9:
        break
    for unidad in (False, True):
        T = tope(n, m, unidad)
        registra(corre(n, m, [], unidad, T, simbolico=True), 'sat')
        registra(corre(n, m, [], unidad, T + 1, simbolico=True), 'unsat')
print('bloque 3', dict(cnt), '%.0fs' % (time.time() - t0))

# Bloque 4: sin el borde de la última columna (solo d <= b). La prueba no lo usa para C.
for (n, m) in [(3, 6), (4, 6), (5, 6), (5, 7), (6, 6)]:
    if time.time() - t0 > SEG * 0.97:
        break
    for unidad in (False, True):
        T = tope(n, m, unidad)
        registra(corre(n, m, [(7, 2)], unidad, T + 1, borde_col=False), 'unsat')
print('bloque 4', dict(cnt), '%.0fs' % (time.time() - t0))
# Bloque 5 (fuera de la hipótesis): w <= 3a. Solo se registra si el tope cae.
cayo = []
for (n, m) in [(3, 6), (4, 6), (5, 6), (4, 8), (5, 8), (6, 6)]:
    if time.time() - t0 > SEG:
        break
    for pesos in ([(3, 1)], [(5, 2)], [(2, 1)], [(3, 2)], [(1, 1)]):
        o = corre(n, m, pesos, False, tope(n, m, False) + 1)
        registra(o, None)
        if o['res'] == 'sat':
            cayo.append((n, m, pesos, o['C_hallado']))
print('bloque 5: tope superado con w <= 3a en', cayo)
print('RESUMEN', {'%s/esperado %s' % k: v for k, v in cnt.items()})
print('ANOMALIAS', len(anomalias))
print('FIN %.0fs' % (time.time() - t0))
