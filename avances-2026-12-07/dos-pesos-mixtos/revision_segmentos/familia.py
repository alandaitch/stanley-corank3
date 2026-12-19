# Familia del contraejemplo (5,11,0,10,0,5) al Lema DS′.
# Cota de holgura nula: si m es impar, H = 0 y la holgura es 0, entonces para w > 3a,
# sin unidades de G_T^0 y con la sola unidad (n-3,0,0) de G_Q^0, toda cuadrícula cumple
#   C <= p (f - 1) + (n mod 2),  con p = n // 2 y f = m // 2.
# Este programa busca los vectores del modelo por punto que superan esa cota sin exceso
# (C <= p f + n mod 2) y prueba DS′ en cada uno. Se espera unsat en todos.
# En los de n*m <= NMMAX prueba además el marco de un peso (w/a = 7/2) con la unidad (n-3,0,0).
# Uso: python3 familia.py SEG NMAX MMAX NMMAX
import sys, signal, time, json
sys.path.insert(0, '.')
from lib_seg import *
import z3

SEG, NMAX, MMAX, NMMAX = map(int, sys.argv[1:5])
signal.alarm(SEG + 60)
t0 = time.time()


def marco_un_peso(n, m, H, C, V, V3, w=7, a=2, timeout_ms=300000):
    """Marco de un peso, multiconjunto exacto, unidad (n-3,0,0), 2a en cualquier fila 3b de la última columna."""
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    d = [[z3.Int('d_%d_%d' % (j, i)) for i in range(m)] for j in range(n)]
    num = lambda x: z3.If(x == A, a, z3.If(x == A2, 2 * a, z3.If(x == W, w, z3.If(x == WA, w + a, 0))))
    cuenta = lambda x: z3.Sum([z3.If(d[j][i] == x, 1, 0) for j in range(n) for i in range(m)])
    S.add(cuenta(WA) == C, cuenta(W) == H + C, cuenta(A) == V + C + V3, cuenta(A2) == V3)
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            S.add(x >= 0, x <= 4)
            b = (n - 1 - j) * w + (m - 1 - i) * a
            S.add(num(x) <= b)
            if j == n - 1:
                S.add(z3.Or(x == Z, x == A, z3.And(x == A2, i % 3 == 0)))
            if i == m - 1:
                S.add(num(x) <= w)
            if j < n - 1:
                S.add(num(x) - num(d[j + 1][i]) <= w)
            if i < m - 1:
                S.add(num(x) - num(d[j][i + 1]) <= a)
            ok = [x == Z, num(x) == b]
            if j < n - 1:
                ok.append(num(x) - num(d[j + 1][i]) == w)
            if i < m - 1:
                ok.append(num(x) - num(d[j][i + 1]) == a)
            if i == m - 1 and j == n - 3:
                ok.append(x == W)
            S.add(z3.Or(ok))
    return str(S.check())


hallados = []
for n in range(3, NMAX + 1):
    p, eps = n // 2, n % 2
    for m in range(3, MMAX + 1, 2):
        f = m // 2
        for (H, C, V, V3) in candidatos(n, m, 0):
            if H != 0 or n * m - 2 * H - 4 * C - 2 * V - 3 * V3 != 0:
                continue
            if not (p * (f - 1) + eps < C <= p * f + eps):
                continue
            if not modelo_por_punto_dp(n, m, H, C, V, V3):
                continue
            hallados.append((n, m, H, C, V, V3))
print('vectores del modelo por punto sobre la cota de holgura nula y sin exceso:', len(hallados))
sys.stdout.flush()
cnt = {}
out = open('familia.jsonl', 'w')
for vec in hallados:
    if time.time() - t0 > SEG:
        print('cortado por tiempo')
        break
    n, m, H, C, V, V3 = vec
    r = resuelve_ds(n, m, H, C, V, V3, timeout_ms=120000)
    ds = r if isinstance(r, str) else 'sat'
    mr = marco_un_peso(n, m, H, C, V, V3) if n * m <= NMMAX else 'no probado'
    cnt[(ds, mr)] = cnt.get((ds, mr), 0) + 1
    print(vec, 'DS′', ds, ' marco 7/2 con unidad (n-3,0,0):', mr)
    out.write(json.dumps(dict(v=vec, ds=ds, marco=mr)) + '\n')
    sys.stdout.flush()
out.close()
print('RESUMEN', {'%s/%s' % k: v for k, v in cnt.items()})
print('FIN %.0fs' % (time.time() - t0))
