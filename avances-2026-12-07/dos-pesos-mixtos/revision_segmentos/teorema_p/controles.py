# Controles negativos del Teorema P.
# Cada control rompe una regla de la construcción y cuenta las cuadrículas que fallan.
# Un control que falla muestra que el verificador detecta el defecto.
# También muestra si la regla del borrador hace falta.
# Uso: python3 controles.py SEG NMAX MMAX
import sys, os, signal, time
from collections import Counter
from itertools import combinations_with_replacement as cwr
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.dirname(AQUI))
from lib_seg import Z, A, A2, W, WA, verifica, enfrentamiento_ok
from construccion import Falla, parejas, disposicion_maxima, quita, tipo

SEG, NMAX, MMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
signal.alarm(SEG)
t0 = time.time()


def construye_libre(sol):
    """Como construye de lib_seg, sin las condiciones de DS′. Solo detecta choques."""
    n, m = sol['n'], sol['m']
    p = n // 2
    d = [[None] * m for _ in range(n)]

    def pon(j, i, x):
        if not 0 <= i < m:
            raise ValueError('fila fuera')
        if d[j][i] is not None and d[j][i] != x:
            raise ValueError('choque')
        d[j][i] = x
    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        i = m - 2 * sol['s'][k]
        for _ in range(sol['s'][k]):
            pon(L, i, WA); pon(L, i + 1, W); pon(R, i, A); pon(R, i + 1, Z)
            i += 2
    for j in range(n):
        i = 0
        for _ in range(sol['c'][j]):
            pon(j, i, A2); pon(j, i + 1, A); pon(j, i + 2, Z)
            i += 3
        for _ in range(sol['v'][j]):
            pon(j, i, A); pon(j, i + 1, Z)
            i += 2
        for _ in range(sol['z'][j]):
            pon(j, i, Z)
            i += 1
        if sol['gam'][j]:
            pon(j, i, A2); pon(j, i + 1, A); pon(j, i + 2, Z)
            i += 3
    for j in range(n):
        for i in range(m):
            if d[j][i] is None:
                raise ValueError('celda vacía')
    return d


def juzga(sol):
    """'ok', 'falla_reglas' o 'choque'. Solo mira las reglas locales para todo w >= a."""
    try:
        d = construye_libre(sol)
    except ValueError:
        return 'choque'
    f, usa = verifica(sol['n'], sol['m'], d, unidades_q=())
    return 'falla_reglas' if (f or usa) else 'ok'


def reordena(disp, orden):
    """Disposición máxima con los pares en otro orden."""
    n = disp['n']
    nueva = dict(disp)
    nueva['s'] = [disp['s'][k] for k in orden]
    nueva['tipos'] = [disp['tipos'][k] for k in orden]
    c, v, z = [0] * n, [0] * n, [0] * n
    for k2, k in enumerate(orden):
        for off in (0, 1):
            c[2 * k2 + off] = disp['c'][2 * k + off]
            v[2 * k2 + off] = disp['v'][2 * k + off]
            z[2 * k2 + off] = disp['z'][2 * k + off]
    nueva['c'], nueva['v'], nueva['z'] = c, v, z
    nueva['g'] = [disp['g'][k] for k in orden]
    return nueva


def quita_derecha(disp, V3):
    """Quita ternas de derecha a izquierda. Suelta un colgante cuando su R queda sin ternas."""
    n, m = disp['n'], disp['m']
    p = n // 2
    s = disp['s']
    c, v, g = list(disp['c']), list(disp['v']), list(disp['g'])
    R = sum(c) + sum(g) - V3
    for j in range(n - 1, -1, -1):
        while R > 0 and c[j] > 0:
            c[j] -= 1
            R -= 1
        if R > 0 and j % 2 == 1 and g[j // 2]:
            g[j // 2] = 0
            v[j - 1] -= 1
            R -= 1
    assert R == 0
    gam = [0] * n
    for k in range(p):
        gam[2 * k + 1] = g[k]
    z = [0] * n
    for k in range(p):
        for j, Ej in ((2 * k, m - 2 * s[k]), (2 * k + 1, m - 2 * s[k] + 2 * g[k])):
            z[j] = Ej - 3 * c[j] - 2 * v[j] - 3 * gam[j]
    return dict(n=n, m=m, s=list(s), h=[0] * p, t=[0] * p, g=g, c=c, v=v, z=z, gam=gam,
                es=0, ew=0, gl=0)


def disp_p1_con_colgante(n, m, s):
    """n = 2 y par G: disposición G con colgante, en lugar de la de F."""
    E = m - 2 * s
    c = [(E - 2) // 3, (E - 2) // 3]
    return dict(n=n, m=m, s=[s], tipos=['G'], c=c, v=[1, 0], z=[0, 1], g=[1], W=1)


res = {k: Counter() for k in ('base', 'G_al_final', 'U_decreciente', 'G_antes_de_U_menor',
                              'p1_G_con_colgante', 'quita_derecha')}
for n in range(2, NMAX + 1, 2):
    for m in range(3, MMAX + 1):
        kmax = min(n - 1, m // 2)
        for ks in cwr(range(kmax + 1), n):
            if sum(ks) % 2 or sum(ks) < 2:
                continue
            vmax = sum((m - 2 * k) // 3 for k in ks)
            if vmax < 1:
                continue
            disp = disposicion_maxima(n, m, parejas(ks, 'orden'), 'orden')
            p = n // 2
            to, E = disp['tipos'], [m - 2 * x for x in disp['s']]
            variantes = []
            if p >= 2 and 'G' in to:
                kg = to.index('G')
                orden = [k for k in range(p) if k != kg] + [kg]
                variantes.append(('G_al_final', reordena(disp, orden)))
                menores = [k for k in range(p) if to[k] == 'U' and E[k] < E[kg]]
                if menores:
                    u = max(menores, key=lambda k: E[k])
                    resto = [k for k in range(p) if k not in (kg, u)]
                    variantes.append(('G_antes_de_U_menor', reordena(disp, resto + [kg, u])))
            Us = [k for k in range(p) if to[k] == 'U']
            if len(set(E[k] for k in Us)) >= 2:
                Ud = sorted(Us, key=lambda k: -E[k])
                orden = Ud + [k for k in range(p) if k not in Us]
                variantes.append(('U_decreciente', reordena(disp, orden)))
            if p == 1 and tipo(m, disp['s'][0]) == 'G':
                variantes.append(('p1_G_con_colgante', disp_p1_con_colgante(n, m, disp['s'][0])))
            # 'max': la disposición máxima, sin quita (V3 = T_max). Una vez por multiconjunto.
            res['base']['max ' + juzga(quita(disp, sum(disp['c']) + sum(disp['g'])))] += 1
            for nom, dv in variantes:
                res[nom]['max ' + juzga(quita(dv, sum(dv['c']) + sum(dv['g'])))] += 1
            # 'todos': todo V3 del rango, con la quita del Paso 7.
            for V3 in range(1, vmax + 1):
                res['base']['todos ' + juzga(quita(disp, V3))] += 1
                for nom, dv in variantes:
                    try:
                        sol = quita(dv, V3)
                    except Falla:
                        res[nom]['sin_ternas'] += 1
                        continue
                    res[nom]['todos ' + juzga(sol)] += 1
                res['quita_derecha']['todos ' + juzga(quita_derecha(disp, V3))] += 1
    print('n=%d listo %.0fs' % (n, time.time() - t0))
    sys.stdout.flush()
for k, v in res.items():
    print('%-20s' % k, dict(sorted(v.items())))
print('FIN %.0fs' % (time.time() - t0))
