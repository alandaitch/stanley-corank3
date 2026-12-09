# Teorema S″: búsqueda adversaria de violaciones, controles negativos y soluciones al azar.
# Uso: python3 teorema_s2.py SEG [NMAX MMAX NMMAX_MULTI PARTES]
#  PARTES: cadena con las partes a correr, por ejemplo 1, 23 o 123 (todas, por omisión).
#  1. Para cada tablero n x m, z3 busca una solución de DS″ (cualquier vector) cuya
#     cuadrícula rompa una regla local. Se espera unsat.
#  1b. Igual para el multiconjunto, en tableros con n m <= NMMAX_MULTI.
#  2. Controles negativos: se quita una condición de DS″ y se espera sat.
#  3. Soluciones al azar con rasgos pedidos: constructor, cruce con z3 y verificador.
import sys, signal, time, random, json
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 9
MMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 13
NMMAX_MULTI = int(sys.argv[4]) if len(sys.argv) > 4 else 36
PARTES = sys.argv[5] if len(sys.argv) > 5 else '123'
signal.alarm(SEG + 120)
t0 = time.time()


def busca_violacion(n, m, omite=(), quita_unidades=(), tiempo_ms=120000, extra=None, tipos=None):
    S, var, cnt = modelo_ds2(n, m, tiempo_ms=tiempo_ms, omite=omite)
    viol = violaciones_z3(n, m, var, quita_unidades=quita_unidades, cnt=cnt)
    if tipos is not None:
        viol = [(e, f) for (e, f) in viol if e[0] in tipos]
    S.add(z3.Or([f for _, f in viol]))
    if extra:
        for f in extra(var):
            S.add(f)
    r = S.check()
    if r != z3.sat:
        return str(r), None
    M = S.model()
    sol, val, U = extrae(n, m, M, var)
    etiquetas = [e for e, f in viol if z3.is_true(M.eval(f, model_completion=True))]
    return 'sat', (sol, val, U, etiquetas)


GRUPOS = [('d>b', 'borde_fila', 'borde_columna'), ('monotonia_h',), ('monotonia_v',), ('pureza',)]
LOCALES = ('d>b', 'borde_fila', 'borde_columna', 'monotonia_h', 'monotonia_v', 'pureza')
if '1' in PARTES:
    print('1. Búsqueda adversaria de violaciones de reglas locales (una consulta por grupo de reglas)')
    res1 = Counter()
    tableros = [(n, m) for n in range(2, NMAX + 1) for m in range(2, MMAX + 1)]
    # primero los tableros chicos; dentro de un tamaño, primero n impar
    tableros.sort(key=lambda x: (x[0] * x[1], x[0] % 2 == 0))
    pendientes = []
    for (n, m) in tableros:
        if time.time() - t0 > SEG * 0.45:
            res1['cortado'] += 1
            pendientes.append((n, m))
            continue
        estados = []
        for g in GRUPOS:
            r, info = busca_violacion(n, m, tiempo_ms=300000, tipos=g)
            estados.append(r)
            if r == 'sat':
                sol, val, U, et = info
                print('  VIOLACIÓN', (n, m), et[:4])
                print(dibuja(val))
                break
        if 'sat' in estados:
            res1['sat'] += 1
        elif all(x == 'unsat' for x in estados):
            res1['unsat'] += 1
        else:
            res1['sin decidir'] += 1
            print('  sin decidir', (n, m), [g[0] for g, x in zip(GRUPOS, estados) if x != 'unsat'])
        sys.stdout.flush()
    print('  tableros', len(tableros), dict(res1), '%.0fs' % (time.time() - t0))
    if pendientes:
        print('  no alcanzados por tiempo:', pendientes)
    sys.stdout.flush()

    print('1b. Búsqueda adversaria de fallas del multiconjunto (tableros chicos)')
    res1b = Counter()
    decididos = []
    for (n, m) in sorted(tableros, key=lambda x: x[0] * x[1]):
        if n * m > NMMAX_MULTI or time.time() - t0 > SEG * 0.6:
            continue
        t1 = time.time()
        r, info = busca_violacion(n, m, tiempo_ms=600000, tipos=('multiconjunto',))
        res1b[r] += 1
        if r == 'sat':
            sol, val, U, et = info
            print('  FALLA DEL MULTICONJUNTO', (n, m), et[:4])
            print(dibuja(val))
        elif r == 'unsat':
            decididos.append((n, m))
        else:
            print('  sin decidir', (n, m))
        sys.stdout.flush()
    print('  tableros', dict(res1b), 'decididos unsat:', decididos, '%.0fs' % (time.time() - t0))
    sys.stdout.flush()

if '2' in PARTES:
    print('2. Controles negativos (se espera una violación)')
    controles = [
        ('banda sin "L_k termina en S"', dict(omite=('banda_termina_S',))),
        ('banda con colgante sin s_k >= 2 (la banda pisa el colgante)', dict(omite=('banda_colgante_s2', 'sin_choques'))),
        ('banda sin modo', dict(omite=('modos',))),
        ('modo 2 sin "(a, 0)" al pie', dict(omite=('modo2_sin_a0',))),
        ('modo 1 con L_{k+1} terminada en H o S', dict(omite=('modo1_sin_S',))),
        ('banda en el último par con n par', dict(omite=('n_par_sin_banda',))),
        ('ew junto con la banda del par p-1', dict(omite=('ew_excluye_banda',))),
        ('conteo con un solo sumando por banda', dict(omite=('conteo_sin_2b',))),
        ('sin regla de enfrentamiento', dict(omite=('enfrentamiento',))),
        ('sin regla de la última columna', dict(omite=('ultima_columna',))),
    ]
    tabl_ctrl = [(3, 5), (3, 6), (4, 5), (4, 6), (5, 5), (5, 6), (5, 7), (6, 6), (7, 7), (5, 9), (7, 9)]
    for nombre, kw in controles:
        hallado = None
        for (n, m) in tabl_ctrl:
            tipos = ('multiconjunto',) if 'conteo_sin_2b' in kw['omite'] else LOCALES
            r, info = busca_violacion(n, m, tiempo_ms=60000, tipos=tipos, **kw)
            if r == 'sat':
                hallado = (n, m, info)
                break
        if hallado:
            n, m, (sol, val, U, et) = hallado
            f, _ = verifica(n, m, val, U)
            mc = multiconjunto(val) == multiconjunto_M(*conteos(sol)) if 'conteo_sin_2b' not in kw['omite'] else None
            print('  %s: violación en %dx%d: %s; verificador: %s' % (nombre, n, m, et[:3], f[:3] or ('multiconjunto' if mc is False else 'sin fallas locales')))
            print('   ' + dibuja(val).replace('\n', '\n   '))
        else:
            print('  %s: sin violación en %d tableros' % (nombre, len(tabl_ctrl)))
        sys.stdout.flush()

    print('2b. Unidades negadas (se espera una violación de pureza)')
    for (etq, ex, qu) in [('unidad de la columna 2k de una banda', lambda var: [var['b'][0] == 1], (0,)),
                          ('unidad de la columna 2k+1 en el modo 1', lambda var: [var['b'][0] == 1, var['modo1'][0]], (1,)),
                          ('unidad de la columna n-3 con ew', lambda var: [var['ew'] == 1], None)]:
        hallado = None
        for (n, m) in [(5, 5), (5, 6), (5, 7), (7, 7), (7, 9)]:
            q = qu if qu is not None else (n - 3,)
            r, info = busca_violacion(n, m, quita_unidades=q, extra=ex, tiempo_ms=60000, tipos=('pureza',))
            if r == 'sat':
                hallado = (n, m, info)
                break
        if hallado:
            n, m, (sol, val, U, et) = hallado
            print('  %s: violación en %dx%d: %s' % (etq, n, m, et[:3]))
            print('   ' + dibuja(val).replace('\n', '\n   '))
        else:
            print('  %s: sin violación' % etq)
    sys.stdout.flush()

if '3' in PARTES:
    print('3. Soluciones al azar con rasgos pedidos')
    rng = random.Random(2026)
    rasgos_pedidos = ['banda_modo1', 'banda_modo2', 'banda_modo3', 'banda_colgante', 'banda_t1', 'dos_bandas',
                      'banda_y_ew', 'modo2_terna', 'banda_colgante_libre']
    cnt = Counter()
    fall = 0
    intentos = 0
    while time.time() - t0 < SEG * 0.95 and intentos < 4000:
        intentos += 1
        pide = rasgos_pedidos[intentos % len(rasgos_pedidos)]
        n = rng.choice([4, 5, 6, 7, 8, 9])
        m = rng.choice(range(4, 14))
        p, eps = divmod(n, 2)

        def extra(var, pide=pide, n=n, m=m, p=p, eps=eps):
            b, s, g, t = var['b'], var['s'], var['g'], var['t']
            if pide == 'banda_modo1':
                return [z3.Or([z3.And(b[k] == 1, var['modo1'][k]) for k in range(p - 1)] or [z3.BoolVal(False)])]
            if pide == 'banda_modo2':
                return [z3.Or([z3.And(b[k] == 1, var['modo2'][k]) for k in range(p - 1)] or [z3.BoolVal(False)])]
            if pide == 'banda_modo3':
                return [b[p - 1] == 1] if eps else [z3.BoolVal(False)]
            if pide == 'banda_colgante':
                return [z3.Or([z3.And(b[k] == 1, g[k] == 1) for k in range(p)])]
            if pide == 'banda_t1':
                return [z3.Or([z3.And(b[k] == 1, t[k] == 1) for k in range(p)])]
            if pide == 'dos_bandas':
                return [z3.Sum(b) >= 2]
            if pide == 'banda_y_ew':
                return [z3.Sum(b) >= 1, var['ew'] == 1]
            if pide == 'modo2_terna':
                dd = var['d']
                return [z3.Or([z3.And(b[k] == 1, var['modo2'][k], dd[2 * k + 2][m - 3] == A2) for k in range(p - 1)] or [z3.BoolVal(False)])]
            if pide == 'banda_colgante_libre':
                return [var['gl'] == 1] if eps else [z3.BoolVal(False)]
            return []
        S, var, cntz = modelo_ds2(n, m, semilla=rng.randint(0, 10**6), tiempo_ms=20000)
        S.add(cntz['C'] >= 1, cntz['V3'] >= 1)
        for f in extra(var):
            S.add(f)
        if S.check() != z3.sat:
            continue
        sol, val, U = extrae(n, m, S.model(), var)
        try:
            d, f, UU, us = comprueba(sol, val, U)
        except Exception as ex:
            print('  ERROR', (n, m), pide, repr(ex)[:200])
            fall += 1
            continue
        if f:
            print('  FALLA', (n, m), pide, f[:4])
            fall += 1
            continue
        cnt[pide] += 1
        cnt['total'] += 1
        if us != U:
            cnt['U_no_usada_entera'] += 1
    print('  soluciones', dict(cnt), 'errores o fallas', fall, 'intentos', intentos)

print('FIN %.0fs' % (time.time() - t0))
