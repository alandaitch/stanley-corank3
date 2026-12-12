"""DS'': DS' con bandas. La banda del par k pone una S (w+a, w) al pie de R_k.

La banda exige que L_k termine en S. A la derecha de R_k va:
  - una S al pie de L_{k+1} (pide la unidad de la cara z = 0 en la columna 2k+1), o
  - un L_{k+1} sin segmento cuya zona termina en (a, 0), o
  - la columna libre n-1 (n impar), que recibe (a, 0) como en la cadena es.
La w de L_k en la fila m-1 enfrenta la w de la banda: pide la unidad en la columna 2k.
La banda del último par con n impar es la cadena es de DS'.

Uso:
  python3 bandas.py ejemplos
  python3 bandas.py cobertura SEGUNDOS NS MMIN MMAX DMAX     (NS: lista como 5,7)
"""
import sys
import z3
from ds_alineada import FORMA, cumple_siempre  # noqa: E402  (fija las rutas)


def exigir(c, *msg):
    if not c:
        raise AssertionError(msg)


def resolver3(n, m, H, C, V, V3, tope=60, bandas=True, max_unid=None):
    p, eps = divmod(n, 2)
    s = z3.Solver()
    s.set('timeout', tope * 1000)
    I = z3.Int
    sk = [I(f's{k}') for k in range(p)]
    hk = [I(f'h{k}') for k in range(p)]
    tk = [I(f't{k}') for k in range(p)]
    gk = [I(f'g{k}') for k in range(p)]
    bk = [I(f'b{k}') for k in range(p)]   # banda en R_k
    xk = [I(f'x{k}') for k in range(p)]   # la banda enfrenta una S de L_{k+1}
    ct = [I(f'c{j}') for j in range(n)]
    ga = [I(f'ga{j}') for j in range(n)]
    v = [I(f'v{j}') for j in range(n)]
    z = [I(f'z{j}') for j in range(n)]
    ew, gl = I('ew'), I('gl')
    for x in sk + hk + ct + v + z:
        s.add(x >= 0)
    for x in tk + gk + ga + bk + xk + [ew, gl]:
        s.add(x >= 0, x <= 1)
    if not bandas:
        for k in range(p - 1):
            s.add(bk[k] == 0)
    if eps == 0 and p >= 1:
        s.add(bk[p - 1] == 0)          # R_{p-1} es la última columna
    if eps == 0 or p == 0:
        s.add(ew == 0)
    seg = [2 * sk[k] + hk[k] for k in range(p)]
    E = [None] * n
    for k in range(p):
        s.add(seg[k] <= m, tk[k] <= hk[k], gk[k] + tk[k] <= 1, gk[k] <= sk[k])
        s.add(z3.Implies(bk[k] == 1, z3.And(sk[k] >= 1, hk[k] == tk[k])))
        s.add(z3.Implies(z3.And(bk[k] == 1, gk[k] == 1), sk[k] >= 2))
        s.add(z3.Implies(bk[k] == 0, xk[k] == 0))
        L, R = 2 * k, 2 * k + 1
        E[L] = m - seg[k]
        ER = m - seg[k] + tk[k] + 2 * gk[k]
        if k == p - 1 and eps == 1:
            s.add(z3.Implies(ew == 1, seg[k] >= 1))
            s.add(z3.Implies(ew == 1, z3.Or(hk[k] - tk[k] >= 1, z3.And(sk[k] == 0, hk[k] >= 1))))
            ER = ER - z3.If(z3.And(ew == 1, seg[k] == 1, tk[k] == 1), 1, 0)
            s.add(ew + bk[k] <= 1)
            s.add(xk[k] == 0)
        E[R] = ER
        s.add(ga[L] == 0, ga[R] == gk[k])
    if eps == 1:
        bes = bk[p - 1] if p >= 1 else z3.IntVal(0)
        s.add(z3.Implies(bes == 0, gl == 0))
        E[n - 1] = z3.If(bes == 1, m - 2 + 2 * gl, m)
        s.add(ga[n - 1] == gl)
    else:
        s.add(gl == 0)
    for j in range(n):
        s.add(3 * ct[j] + 2 * v[j] + z[j] + 3 * ga[j] == E[j])
    s.add(z3.Implies(ga[n - 1] == 1, z3.And(v[n - 1] == 0, z[n - 1] == 0)))
    # lo que enfrenta la banda de R_k para k < p - 1
    for k in range(p - 1):
        c = 2 * k + 2
        conS = z3.And(sk[k + 1] >= 1, hk[k + 1] == tk[k + 1])
        conA = z3.And(seg[k + 1] == 0, z[c] == 0, v[c] + ct[c] >= 1)
        s.add(z3.Implies(bk[k] == 1, z3.Or(z3.And(xk[k] == 1, conS), z3.And(xk[k] == 0, conA))))

    def es2a(j, r):
        return z3.Or(z3.And(r < 3 * ct[j], r % 3 == 0), z3.And(ga[j] == 1, E[j] - 3 == r))

    def alta(j, r):
        libre = r < E[j]
        enT = z3.And(r < 3 * ct[j], r % 3 != 2)
        enP = z3.And(r >= 3 * ct[j], r < 3 * ct[j] + 2 * v[j], (r - 3 * ct[j]) % 2 == 0)
        enG = z3.And(ga[j] == 1, z3.Or(E[j] - 3 == r, E[j] - 2 == r))
        alto_libre = z3.Or(enT, enP, enG)
        if j < 2 * p:
            k = j // 2
            if j % 2 == 0:
                fuera = z3.BoolVal(True)
            else:
                d = r - (m - seg[k]) - tk[k]
                fuera = z3.And(d >= 0, d < 2 * sk[k], d % 2 == 0)
                if r >= m - 2:
                    fuera = z3.Or(fuera, bk[k] == 1)
                if k == p - 1 and eps == 1 and r == m - 1:
                    fuera = z3.Or(fuera, ew == 1)
        else:
            fuera = z3.And(bk[p - 1] == 1, z3.BoolVal(r == m - 2)) if (p >= 1 and r >= m - 2) else z3.BoolVal(False)
        return z3.If(libre, alto_libre, fuera)

    for j in range(n - 1):
        for r in range(m):
            s.add(z3.Implies(es2a(j, r), alta(j + 1, r)))
    ext = bk[p - 1] if (eps == 1 and p >= 1) else z3.IntVal(0)
    s.add(z3.Sum(sk) + z3.Sum(bk) == C, z3.Sum(hk) + ew == H, z3.Sum(ct) + z3.Sum(ga) == V3)
    s.add(z3.Sum(v) == V + z3.Sum(gk) + gl + 2 * z3.Sum(bk) - ext)
    if max_unid is not None:
        unid = [bk[k] + xk[k] for k in range(p)]
        s.add(z3.Sum(unid) + ew <= max_unid)
    r = s.check()
    if r != z3.sat:
        return None if r == z3.unsat else 'tope'
    mo = s.model()
    ev = lambda x: mo.eval(x).as_long()
    ct_, ga_ = [ev(x) for x in ct], [ev(x) for x in ga]
    sol = dict(n=n, m=m, s=[ev(x) for x in sk], h=[ev(x) for x in hk], t=[ev(x) for x in tk],
               g=[ev(x) for x in gk], b=[ev(x) for x in bk], x=[ev(x) for x in xk],
               ct=ct_, ga=ga_, c=[a + b for a, b in zip(ct_, ga_)],
               v=[ev(x) for x in v], z=[ev(x) for x in z], ew=ev(ew), gl=ev(gl))
    U = set()
    for k in range(p):
        if sol['b'][k]:
            U.add(2 * k)
            if sol['x'][k]:
                U.add(2 * k + 1)
    if sol['ew']:
        U.add(n - 3)
    sol['U'] = sorted(U)
    return sol


def llenar(col, hasta, ct, v, z, ga):
    i = 0
    for _ in range(ct):
        col[i], col[i + 1], col[i + 2] = 2, 1, 0
        i += 3
    for _ in range(v):
        col[i], col[i + 1] = 1, 0
        i += 2
    i += z
    if ga:
        exigir(i + 3 == hasta, 'colgante', i, hasta)
        col[i] = 2
        exigir(col[i + 1] == 1 and col[i + 2] == 0, 'frente del colgante', i)
        i += 3
    exigir(i == hasta, 'llenado', i, hasta)


def construir3(sol):
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    P = [[0] * m for _ in range(n)]
    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        sk, hk, tk, gk = sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k]
        pal = ['H'] * tk + ['S'] * sk + ['H'] * (hk - tk)
        i = m - len(pal) - sk
        for e in pal:
            if e == 'H':
                P[L][i], P[R][i] = 3, 0
                i += 1
            else:
                P[L][i], P[L][i + 1], P[R][i], P[R][i + 1] = 4, 3, 1, 0
                i += 2
        l = m - (2 * sk + hk)
        ER = l + tk + 2 * gk
        if k == p - 1 and eps == 1 and sol['ew'] and len(pal) == 1 and tk == 1:
            ER -= 1
        if sol['b'][k]:
            P[R][m - 2], P[R][m - 1] = 4, 3
        if k == p - 1 and eps == 1 and sol['ew']:
            P[R][m - 1] = 3
        llenar(P[L], l, sol['ct'][L], sol['v'][L], sol['z'][L], sol['ga'][L])
        llenar(P[R], ER, sol['ct'][R], sol['v'][R], sol['z'][R], sol['ga'][R])
    if eps == 1:
        j = n - 1
        hasta = m
        if p >= 1 and sol['b'][p - 1]:
            P[j][m - 2], P[j][m - 1] = 1, 0
            hasta = m - 2 + 2 * sol['gl']
        llenar(P[j], hasta, sol['ct'][j], sol['v'][j], sol['z'][j], sol['ga'][j])
    return P


def verificar_cuadricula(P, n, m, H, C, V, V3, filas2a, U):
    """Reglas para todo w >= a. U: columnas j con la unidad (j, n-3-j, 0) de G_Q^0."""
    cuenta = [0] * 5
    for col in P:
        for x in col:
            cuenta[x] += 1
    exigir(cuenta[3] == H + C and cuenta[4] == C and cuenta[1] == V + C + V3 and cuenta[2] == V3,
           'multiconjunto', cuenta)
    for j in U:
        exigir(0 <= j <= n - 3, 'unidad fuera de la cara', j)
    for j in range(n):
        for i in range(m):
            al, be = FORMA[P[j][i]]
            exigir(cumple_siempre(al - (n - 1 - j), be - (m - 1 - i)), 'd<=b', j, i)
            if j + 1 < n:
                a2, b2 = FORMA[P[j + 1][i]]
                exigir(cumple_siempre(al - a2 - 1, be - b2), 'horizontal', j, i)
            if i + 1 < m:
                a2, b2 = FORMA[P[j][i + 1]]
                exigir(cumple_siempre(al - a2, be - b2 - 1), 'vertical', j, i)
            if j == n - 1:
                exigir(cumple_siempre(al, be - (2 if i in filas2a else 1)), 'ultima columna', i)
            if i == m - 1:
                exigir(cumple_siempre(al - 1, be), 'fila inferior', j)
            if (al, be) == (0, 0):
                continue
            # celda vacía para todo w >= a: d = b
            if (al, be) == (n - 1 - j, m - 1 - i):
                continue
            ok = False
            if j + 1 < n and (al, be) == (FORMA[P[j + 1][i]][0] + 1, FORMA[P[j + 1][i]][1]):
                ok = True
            if i + 1 < m and (al, be) == (FORMA[P[j][i + 1]][0], FORMA[P[j][i + 1]][1] + 1):
                ok = True
            if i == m - 1 and j in U and (al, be) == (1, 0):
                ok = True
            exigir(ok, 'pureza', j, i, P[j][i])
    return True


def verificar3(P, sol, H, C, V, V3):
    n, m = sol['n'], sol['m']
    filas2a = tuple(3 * b for b in range(sol['c'][n - 1]))
    return verificar_cuadricula(P, n, m, H, C, V, V3, filas2a, set(sol['U']))


# Los 13 vectores de la familia del Lema H0 (REVISION_SEGMENTOS, §3.6) y el exceso de SEGMENTOS, §7.
EJEMPLOS = [(5, 11, 0, 10, 0, 5), (7, 11, 0, 14, 0, 7), (7, 13, 0, 17, 1, 7), (7, 15, 0, 20, 2, 7),
            (7, 15, 0, 21, 0, 7), (9, 11, 0, 18, 0, 9), (9, 13, 0, 22, 1, 9), (9, 15, 0, 26, 2, 9),
            (9, 15, 0, 27, 0, 9), (11, 11, 0, 22, 0, 11), (11, 13, 0, 27, 1, 11), (11, 15, 0, 32, 2, 11),
            (11, 15, 0, 33, 0, 11), (9, 11, 0, 22, 0, 1)]


def mostrar(P, n, m):
    for i in range(m):
        print('   ', ' '.join(['0', 'A', '2A', 'W', 'WA'][P[j][i]].rjust(2) for j in range(n)))


def ejemplos():
    for vec in EJEMPLOS:
        n, m, H, C, V, V3 = vec
        sol = resolver3(*vec, tope=300)
        exigir(isinstance(sol, dict), 'sin solución', vec, sol)
        P = construir3(sol)
        verificar3(P, sol, H, C, V, V3)
        print(vec, 'ok, U =', sol['U'], 'b =', sol['b'], 'x =', sol['x'], flush=True)
        mostrar(P, n, m)


def cobertura(ns, mmin, mmax, dmax):
    """Primero DS' (ds_prima.resolver2). Si falla, DS''."""
    from ds_prima import resolver2, construir2
    from ds_alineada import verificar
    from barrido import factible
    for n in ns:
        for m in range(mmin, mmax + 1):
            tot = ok2 = ok3 = 0
            fallas, topes, con_banda = [], [], []
            for C in range(1, n * m // 4 + 1):
                for V3 in range(1, n * (m // 3) + 1):
                    for H in range(0, m * (n // 2) + 1):
                        resto = n * m - 4 * C - 3 * V3 - 2 * H
                        if resto < 0:
                            break
                        for V in range(max(0, (resto - dmax + 1) // 2), resto // 2 + 1):
                            if not factible(n, m, H, C, V, V3):
                                continue
                            tot += 1
                            vec = (n, m, H, C, V, V3)
                            sol = resolver2(n, m, H, C, V, V3, tope=60)
                            if isinstance(sol, dict):
                                verificar(construir2(sol), n, m, H, C, V, V3, sol)
                                ok2 += 1
                                continue
                            sol3 = resolver3(n, m, H, C, V, V3, tope=120)
                            if sol3 is None:
                                fallas.append(vec)
                                continue
                            if sol3 == 'tope':
                                topes.append(vec)
                                continue
                            verificar3(construir3(sol3), sol3, H, C, V, V3)
                            ok3 += 1
                            con_banda.append((vec, sol3['U']))
            print('n', n, 'm', m, 'vectores', tot, "DS'", ok2, "DS''", ok3, 'fallas', len(fallas),
                  'topes', len(topes), flush=True)
            for vec, U in con_banda:
                print('  BANDA', *vec, 'U=' + ','.join(map(str, U)), flush=True)
            for vec in fallas:
                print('  FALLA', *vec, flush=True)
            for vec in topes:
                print('  TOPE', *vec, flush=True)


if __name__ == '__main__':
    import signal
    if sys.argv[1] == 'ejemplos':
        ejemplos()
    else:
        signal.alarm(int(sys.argv[2]))
        cobertura([int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
