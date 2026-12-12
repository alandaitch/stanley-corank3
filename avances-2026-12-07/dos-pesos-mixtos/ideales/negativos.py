"""Controles negativos: el control debe fallar si G_T^0 ignora las rectas largas de T,
si se omiten esas rectas en la serie esperada, o si se altera una celda de la cuadrícula."""
import json, sys
import control_ideales as ci
mz, ct, cpb = ci.mz, ci.ct, ci.cpb
confs = json.load(open('configs.json'))

def falla(f):
    try:
        f()
        return 'aprobado (no falló)'
    except AssertionError as e:
        return 'falla ' + str(e.args[0][0] if e.args and isinstance(e.args[0], tuple) else e)[:60]

for k in (0, 10, 17, 28):
    c = confs[k]
    n, m = c['n'], c['m']
    rectas, tipos, v, L3, lQ, lT, largos = ci.analizar(n, m, c['mixtas'])
    r, filas = cpb.relajado_q(*v)
    S, K = ci.datos_grilla(n, m, filas)
    GQ = ci.ideal_Q(n, L3, S, K)
    GT = ci.ideal_T(m, lT)
    pesos = {q: 2 for q in range(n)}; pesos.update({t: 1 for t in range(n, n + m)})
    ok = lambda G, R: ct.controlar_ideal(G, pesos, R)
    print(k, v, 'T', largos)
    print('   correcto:', falla(lambda: ok(mz.armar_ideal(n, m, filas, GQ, GT, 2, 1), rectas)))
    # G_T^0 de un T uniforme (todas las rectas de T de dos puntos)
    lT_unif = [2] * (m * (m - 1) // 2)
    GTu = ct.construir_ideal_dprima(m, lT_unif)[3]
    print('   G_T^0 de T uniforme:', falla(lambda: ok(mz.armar_ideal(n, m, filas, GQ, GTu, 2, 1), rectas)))
    # serie esperada sin las rectas largas de T (rotas en pares)
    sT = set(range(n, n + m))
    import itertools as it
    rotas = [F for F in rectas if not (F <= sT and len(F) >= 3)]
    rotas += [frozenset(p) for F in rectas if F <= sT and len(F) >= 3 for p in it.combinations(F, 2)]
    print('   serie sin rectas largas de T:', falla(lambda: ok(mz.armar_ideal(n, m, filas, GQ, GT, 2, 1), rotas)))
    # una celda w -> 0
    f2 = [list(f) for f in filas]
    i, j = next((i, j) for i in range(m) for j in range(n) if f2[i][j] == 2)
    f2[i][j] = 0
    print('   celda w -> 0 en', (j, i), ':', falla(lambda: ok(mz.armar_ideal(n, m, f2, GQ, GT, 2, 1), rectas)))
