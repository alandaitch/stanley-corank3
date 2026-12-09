"""Controles de los pasos de la prueba de TEOREMA_R_ES.md, uno por afirmación.

Uso: python3 controles.py
1. acc_es y acc contra el recorrido directo de la columna armada.
2. El acceso de la L de Z* es infinito.
3. O(N, m, tau) contra fuerza bruta y contra reduccion_r.omin.
4. Lema E: criterio contra fuerza bruta; el empaque propio sale si y solo si vale el criterio.
5. Holguras del resto: Delta - z (R-es) y Delta + 2 - z (R-ew), con sympy.
6. Sensibilidad del verificador: sin (F*), sin la unidad, sin la cadena.
7. Caso n = 5 de (P*): la cuenta 2E = 3 tau* + D y la capacidad de ternas.
8. (P*) sin C* >= 1: construcción con C* = 0.
9. Última columna del resto: sus 2a están en las filas 3b.
10. Caso n = 5 de (P*) con E = 2 mod 3: ¿qué falla si se quita la exclusión?
"""
import itertools
import random
from collections import Counter
import sympy as sp
import lib_es as L
import reduccion_r as RR


def control_acceso():
    casos = Counter()
    for m in range(2, 41):
        for (c, v, z) in L.columnas_libres(m - 2):
            col = L.zona(m - 2, c, v, z, 0) + [1, 0]
            L.exigir(L.acc_columna(col) == L.acc_es(c, v, z), 'acc_es', m, c, v, z)
            casos['acc_es'] += 1
        for (c, v, z) in L.columnas_libres(m):
            col = L.zona(m, c, v, z, 0)
            L.exigir(L.acc_columna(col) == L.acc_plano(c, v, z), 'acc', m, c, v, z)
            casos['acc'] += 1
    print('1. acceso: fórmula = recorrido en', dict(casos), flush=True)


def control_L_de_Z():
    casos = 0
    for m in range(2, 41):
        for modo in ('es', 'ew'):
            for (s, h, nu, x) in L.designados(m, modo):
                pal = ['H'] * h + ['S'] * s if modo == 'es' else ['S'] * s + ['H'] * h
                cont = (x // 3, nu // 2, 0, 0)
                Lz, Rz = L.columnas_par(m, L.par_dict(s, h, 0, 0, pal, cont, cont))
                L.exigir(L.acc_columna(Lz) == L.INF, 'acceso de L de Z*', m, s, h, nu)
                filas = [i for i in range(m) if Rz[i] == 2]
                L.exigir(filas == [3 * b for b in range(x // 3)], 'salida de R de Z*', m, s, h, nu)
                casos += 1
    print('2. L de Z* con acceso infinito y R de Z* con 2a en las filas 3b, b < x*/3:', casos, 'casos', flush=True)


def O_bruto(N, m, tau):
    M = m // 3
    mejor = L.INF
    for ts in itertools.product(range(M + 1), repeat=N):
        if sum(ts) == tau:
            mejor = min(mejor, sum((m - 3 * t) % 2 for t in ts))
    return mejor


def control_O():
    casos = 0
    for N in range(1, 5):
        for m in range(1, 13):
            for tau in range(0, N * (m // 3) + 2):
                L.exigir(L.O(N, m, tau) == O_bruto(N, m, tau), 'O bruto', N, m, tau)
                casos += 1
    casos2 = 0
    for N in (2, 4, 6, 8, 10):
        for m in range(3, 20):
            for tau in range(0, N * (m // 3) + 2):
                L.exigir(L.O(N, m, tau) == RR.omin(N, m, tau), 'O autor', N, m, tau)
                casos2 += 1
    print('3. O: igual a fuerza bruta en', casos, 'casos y a reduccion_r.omin en', casos2, flush=True)


def empaque_bruto(N, m, alfa, beta, tau):
    cajas = [(u, d, t) for t in range(m // 3 + 1) for d in range(m // 2 + 1) for u in range(m + 1)
             if u + 2 * d + 3 * t <= m]

    def rec(i, a, b, t):
        if i == N:
            return a == 0 and b == 0 and t == 0
        for (u, d, tt) in cajas:
            if u <= a and d <= b and tt <= t and rec(i + 1, a - u, b - d, t - tt):
                return True
        return False
    return rec(0, alfa, beta, tau)


def control_lema_E():
    casos = Counter()
    for N in (1, 2, 3):
        for m in range(1, 8):
            for tau in range(0, N * (m // 3) + 1):
                for beta in range(0, N * (m // 2) + 1):
                    for alfa in range(0, N * m + 1):
                        if alfa + 2 * beta + 3 * tau > N * m + 1:
                            continue
                        crit = L.lema_E(N, m, alfa, beta, tau)
                        L.exigir(crit == empaque_bruto(N, m, alfa, beta, tau), 'Lema E', N, m, alfa, beta, tau)
                        for var in (0, 1):
                            caj = L.empaque(N, m, alfa, beta, tau, var)
                            L.exigir((caj is not None) == crit, 'empaque', N, m, alfa, beta, tau, var)
                        casos['sí' if crit else 'no'] += 1
    casos2 = 0
    for N in (2, 4, 6, 8):
        for m in range(3, 16):
            for tau in range(0, N * (m // 3) + 1):
                for beta in range(0, N * (m // 2) + 1, 3):
                    for alfa in range(0, 2 * N + 3):
                        crit = L.lema_E(N, m, alfa, beta, tau)
                        for var in (0, 1):
                            caj = L.empaque(N, m, alfa, beta, tau, var)
                            L.exigir((caj is not None) == crit, 'empaque grande', N, m, alfa, beta, tau)
                        casos2 += 1
    print('4. Lema E: criterio = fuerza bruta en', dict(casos), '; empaque propio en', casos2, 'casos más', flush=True)


def control_holguras():
    n, m, H, C, V, V3, c, v, z, s, h, nu = sp.symbols('n m H C V V3 c v z s h nu')
    Delta = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    x = m - 2 * s - h - nu
    # R-es: 3c + 2v + z = m - 2
    Cs, Hs, Vs, ts = C - 1 - s, H - h, V + 1 - v - nu, V3 - c - sp.Rational(2, 3) * x
    om = (n - 3) * m - 2 * Hs - 4 * Cs - 2 * Vs - 3 * ts
    dif = sp.expand((om - (Delta - z)).subs(z, m - 2 - 3 * c - 2 * v))
    L.exigir(dif == 0, 'holgura R-es', dif)
    # R-ew: 3c + 2v + z = m
    Cs, Hs, Vs, ts = C - s, H - 1 - h, V - v - nu, V3 - c - sp.Rational(2, 3) * x
    om = (n - 3) * m - 2 * Hs - 4 * Cs - 2 * Vs - 3 * ts
    dif = sp.expand((om - (Delta + 2 - z)).subs(z, m - 3 * c - 2 * v))
    L.exigir(dif == 0, 'holgura R-ew', dif)
    # conteo de DS′ (R-es): C* + s* + 1 = C, verticales V* + nu* + v = V + 1
    L.exigir(sp.expand(C - 1 - s + s + 1 - C) == 0 and sp.expand((V + 1 - v - nu) + nu + v - (V + 1)) == 0, 'conteo')
    print('5. holguras del resto: Delta - z (R-es) y Delta + 2 - z (R-ew), identidades de sympy', flush=True)


def armar_sin_condicion(n, m, H, C, V, V3, F, Zs, modo, cache):
    """Arma la cuadrícula sin mirar (F*). Devuelve la cuadrícula o None si el resto no sale."""
    Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
    if min(Hs, Cs, Vs, ts) < 0:
        return None
    rama, resto = cache.obtener(n - 3, m, Hs, Cs, Vs, ts)
    if rama == 'FALLA':
        return None
    return L.armar(n, m, resto, Zs, F, modo)


def control_sensibilidad():
    """El verificador rechaza (F*) violada y la falta de la unidad."""
    est = Counter()
    cache = L.Resto()
    for n, m in ((5, 9), (5, 10), (7, 8), (9, 7)):
        for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
            if (H + C + V + V3) % 7:          # muestra: uno de cada siete vectores
                continue
            D = L.holgura(n, m, H, C, V, V3)
            for modo in ('es', 'ew'):
                alto = m - 2 if modo == 'es' else m
                acceso = L.acc_es if modo == 'es' else L.acc_plano
                for (c, v, z) in L.columnas_libres(alto):
                    if D + (2 if modo == 'ew' else 0) - z < 0:
                        continue
                    a = acceso(c, v, z)
                    for (s, h, nu, x) in L.designados(m, modo):
                        if a >= L.INF or x // 3 != a + 1:
                            continue
                        Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, (c, v, z), (s, h, nu), modo)
                        if min(Hs, Cs, Vs, ts) < 0:
                            continue
                        o = L.O(n - 3, m, ts)
                        if o >= L.INF or D + (2 if modo == 'ew' else 0) - z < max(0, o - 2 * Hs):
                            continue
                        if Hs == 0 and Vs == 0 and ts >= 1 and (Cs < 1 or (n == 5 and (m - 2 * Cs) % 3 == 2)):
                            continue
                        P = armar_sin_condicion(n, m, H, C, V, V3, (c, v, z), (s, h, nu), modo, cache)
                        if P is None:
                            continue
                        try:
                            L.verificar_propio(P, n, m, H, C, V, V3, True)
                            est['sin (F*): pasa (no esperado)'] += 1
                        except L.Falla as e:
                            est['sin (F*): rechaza por ' + e.args[0][0]] += 1
        # sin la unidad: toda cuadrícula con es o ew pide la unidad en (n-3, m-1)
        for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
            if (H + 3 * C + V + V3) % 11:
                continue
            for modo in ('es', 'ew'):
                for F, Zs in L.candidatos(n, m, H, C, V, V3, modo)[:3]:
                    Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
                    rama, resto = cache.obtener(n - 3, m, Hs, Cs, Vs, ts)
                    P = L.armar(n, m, resto, Zs, F, modo)
                    L.verificar_propio(P, n, m, H, C, V, V3, True)
                    try:
                        L.verificar_propio(P, n, m, H, C, V, V3, False)
                        est['sin unidad: pasa (no esperado)'] += 1
                    except L.Falla as e:
                        lugar = 'en (n-3, m-1)' if tuple(e.args[0][1:3]) == (n - 3, m - 1) else 'en otra celda'
                        est['sin unidad: rechaza por ' + e.args[0][0] + ' ' + lugar] += 1
                    # cadena sin su (a, 0) en la columna libre: la w + a de (n-2, m-2) enfrenta un 0
                    if modo == 'es':
                        P2 = [list(col) for col in P]
                        P2[n - 1][m - 2] = 0
                        try:
                            L.verificar_propio(P2, n, m, H, C, V, V3, True, contar=False)
                            est['cadena sin la a de la columna libre: pasa (no esperado)'] += 1
                        except L.Falla as e:
                            lugar = 'en (n-2, m-2)' if tuple(e.args[0][1:3]) == (n - 2, m - 2) else 'en otra celda'
                            est['cadena sin la a de la columna libre: rechaza por ' + e.args[0][0] + ' ' + lugar] += 1
    print('6. sensibilidad del verificador:', dict(sorted(est.items())), flush=True)


def control_n5():
    """Caso n = 5 de (P*): resto (C*, 0, 0) con 2E = 3 tau* + D. Recorre toda la caja chica."""
    est = Counter()
    for m in range(2, 40):
        for Cs in range(0, m // 2 + 1):
            E = m - 2 * Cs
            for ts in range(0, 2 * (m // 3) + 1):
                D = 2 * E - 3 * ts
                if D < 0:
                    continue
                cap = 2 * (E // 3) if E % 3 == 0 else (2 * ((E - 1) // 3) if E % 3 == 1 else None)
                if cap is None:
                    est['E = 2 mod 3'] += 1
                    continue
                L.exigir(cap >= ts, 'capacidad n5', m, Cs, ts)
                if ts >= 1:
                    pares = L.par_a_mano_n5(m, Cs, ts)
                    Lc, Rc = L.columnas_par(m, pares[0])
                    L.exigir(sum(1 for x in Lc + Rc if x == 2) == ts, 'ternas n5')
                    L.exigir(all(not (a == 2 and b == 0) for a, b in zip(Lc, Rc)), 'L enfrenta a R en n5')
                    est['E = %d mod 3' % (E % 3)] += 1
    print('7. caso n = 5:', dict(est), flush=True)


def control_sin_PC():
    """(P*) sin C* >= 1: H* = V* = 0, tau* >= 1, C* = 0. ¿Sale la cuadrícula igual?"""
    est = Counter()
    for n, m1 in ((5, 11), (7, 9), (9, 7)):
        for m in range(2, m1 + 1):
            cache = L.Resto()
            for (H, C, V, V3) in L.vectores(n, m):
                for modo in ('es', 'ew'):
                    base = set(L.candidatos(n, m, H, C, V, V3, modo))
                    for F, Zs in L.candidatos(n, m, H, C, V, V3, modo, {'P*C'}):
                        if (F, Zs) in base:
                            continue
                        try:
                            rama = L.construir(n, m, H, C, V, V3, F, Zs, modo, cache)
                            est['n=%d %s %s' % (n, modo, rama)] += 1
                        except (L.Falla, AssertionError) as e:
                            est['n=%d FALLA' % n] += 1
                            if est['n=%d FALLA' % n] <= 3:
                                print('   FALLA sin P*C', (n, m, H, C, V, V3), F, Zs, repr(e)[:120], flush=True)
    print('8. (F, Z*) admitidas solo sin C* >= 1, construidas y verificadas:', dict(sorted(est.items())), flush=True)


def control_ultima_columna_resto():
    """Paso 3 de la prueba: la última columna del resto tiene sus 2a en las filas 3b, b < e.

    Recorre todo resto (H*, C*, V*, tau*) que admite el Lema E, con N - 2 = 2 (m <= 13), 4 (m <= 11)
    y 6 (m <= 9), en las dos variantes de empaque.
    """
    est = Counter()
    salidas = Counter()
    for Np, m1 in ((2, 13), (4, 11), (6, 9)):
        for m in range(2, m1 + 1):
            for Cs in range(0, Np * m // 4 + 1):
                for Hs in range(0, (Np * m - 4 * Cs) // 2 + 1):
                    for Vs in range(0, (Np * m - 4 * Cs - 2 * Hs) // 2 + 1):
                        for ts in range(0, (Np * m - 4 * Cs - 2 * Hs - 2 * Vs) // 3 + 1):
                            if not L.lema_E(Np, m, 2 * Hs, 2 * Cs + Vs, ts):
                                continue
                            if Hs == 0 and Vs == 0 and ts >= 1 and Np == 2 and (m - 2 * Cs) % 3 == 2:
                                continue                      # (P*) con n = 5
                            for var, rep in ((0, 'v primero'), (1, 'k primero')):
                                try:
                                    rama, resto = L.construir_resto(Np, m, Hs, Cs, Vs, ts, var, rep)
                                except (L.Falla, L.PM.Falla, L.PC.Falla, AssertionError) as e:
                                    est['FALLA'] += 1
                                    if est['FALLA'] <= 3:
                                        print('   FALLA resto', (Np, m, Hs, Cs, Vs, ts), repr(e)[:120], flush=True)
                                    continue
                                cols = []
                                for P in resto:
                                    cols += list(L.columnas_par(m, P))
                                ult = cols[-1]
                                filas = [i for i in range(m) if ult[i] == 2]
                                e = len(filas)
                                L.exigir(filas == [3 * b for b in range(e)], 'última columna del resto', Np, m)
                                est['N-2=%d %s' % (Np, rama)] += 1
                                salidas[e] += 1
    print('9. última columna del resto con 2a en las filas 3b:', dict(sorted(est.items())),
          'salidas', dict(sorted(salidas.items())), flush=True)


def control_n5_E2():
    """(P*) con n = 5 sin la exclusión de E = 2 mod 3. Cada columna lleva (E - 2)/3 ternas y dos ceros.

    Toma los (F, Z*) que se admiten solo sin esa exclusión, con n = 5 y m <= 11. Separa por la holgura D
    del resto. Con E = 2 mod 3 vale D = 1 mod 3. Se espera: D = 1 falla por falta de ternas; D >= 4 arma.
    """
    est = Counter()
    cache = L.Resto()
    L.N5_E2 = True
    try:
        n = 5
        for m in range(2, 12):
            for (H, C, V, V3) in L.vectores(n, m, Vmin3=1):
                for modo in ('es', 'ew'):
                    base = set(L.candidatos(n, m, H, C, V, V3, modo))
                    for F, Zs in L.candidatos(n, m, H, C, V, V3, modo, frozenset({'P*5'})):
                        if (F, Zs) in base:
                            continue
                        Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
                        E = m - 2 * Cs
                        Dr = 2 * m - 2 * Hs - 4 * Cs - 2 * Vs - 3 * ts
                        L.exigir(E % 3 == 2 and Hs == 0 and Vs == 0 and ts >= 1, 'n5 E2: caso', m, Cs)
                        clave = modo + (' D = 1' if Dr == 1 else ' D >= 4')
                        L.exigir(Dr % 3 == 1, 'n5 E2: D mod 3', Dr)
                        try:
                            L.construir(n, m, H, C, V, V3, F, Zs, modo, cache)
                            est[clave + ': arma y verifica'] += 1
                        except (L.Falla, AssertionError) as e:
                            est[clave + ': falla'] += 1
                            if Dr != 1:
                                print('   FALLA n5 E2', (n, m, H, C, V, V3), F, Zs, repr(e)[:120], flush=True)
    finally:
        L.N5_E2 = False
    print('10. n = 5 con E = 2 mod 3, admitidas solo sin la exclusión:', dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    random.seed(1)
    control_acceso()
    control_L_de_Z()
    control_O()
    control_lema_E()
    control_holguras()
    control_n5()
    control_sensibilidad()
    control_sin_PC()
    control_ultima_columna_resto()
    control_n5_E2()
