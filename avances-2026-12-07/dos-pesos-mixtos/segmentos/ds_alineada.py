"""DS: disposición con segmentos y ternas alineadas (primer intento; falla en 14 vectores).

Pares k = (2k, 2k+1). En L_k un segmento al pie: [H si t_k] S^{s_k} H^{h_k - t_k}.
En R_k el frente: [a;0] por S y [0] por H. Arriba, ternas desde la fila 0
(alineadas), pares y ceros sueltos. t_k: la H superior da +1 a R_k.
g_k: colgante (la última terna de R_k termina en el frente de la S superior).
Columna libre si n es impar. es / ew: cadena en el último par con la unidad de G_Q.
"""
import os
import sys
import z3

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'busquedas_cuadrados'))
from control_cuadrados_uno_tres import verificar_patron_uniforme, exigir, FORMA, cumple_siempre  # noqa


def resolver(n, m, H, C, V, V3, usar_es=True, usar_ew=True, usar_colg=True, tope=20):
    p, eps = divmod(n, 2)
    s = z3.Solver()
    s.set('timeout', tope * 1000)
    I = lambda nom: z3.Int(nom)
    sk = [I(f's{k}') for k in range(p)]
    hk = [I(f'h{k}') for k in range(p)]
    tk = [I(f't{k}') for k in range(p)]
    gk = [I(f'g{k}') for k in range(p)]
    c = [I(f'c{j}') for j in range(n)]
    v = [I(f'v{j}') for j in range(n)]
    z = [I(f'z{j}') for j in range(n)]
    es = I('es')
    ew = I('ew')
    gl = I('gl')  # colgante en la columna libre (con es)
    for x in sk + hk + c + v + z:
        s.add(x >= 0)
    for x in tk + gk + [es, ew, gl]:
        s.add(x >= 0, x <= 1)
    if not usar_colg:
        s.add(*[g == 0 for g in gk], gl == 0)
    if eps == 0 or p == 0 or not usar_es:
        s.add(es == 0)
    if eps == 0 or p == 0 or not usar_ew:
        s.add(ew == 0)
    s.add(es + ew <= 1)
    s.add(z3.Implies(es == 0, gl == 0))
    seg = [2 * sk[k] + hk[k] for k in range(p)]
    for k in range(p):
        s.add(seg[k] <= m, tk[k] <= hk[k], gk[k] + tk[k] <= 1, gk[k] <= sk[k])
        L, R = 2 * k, 2 * k + 1
        EL = m - seg[k]
        ER = m - seg[k] + tk[k] + 2 * gk[k]
        if k == p - 1 and eps == 1:
            # ew: la w de (n-2, m-1) reemplaza el frente; se pierde el +1 si seg = 1
            s.add(z3.Implies(ew == 1, seg[k] >= 1))
            s.add(z3.Implies(ew == 1, z3.Or(hk[k] - tk[k] >= 1, z3.And(sk[k] == 0, hk[k] >= 1))))
            ER = ER - z3.If(z3.And(ew == 1, seg[k] == 1, tk[k] == 1), 1, 0)
            # es: la S inferior de L es S; su frente pasa a ser una S de R
            s.add(z3.Implies(es == 1, z3.And(sk[k] >= 1, hk[k] == tk[k])))
            s.add(z3.Implies(z3.And(es == 1, gk[k] == 1), sk[k] >= 2))
        s.add(3 * c[L] + 2 * v[L] + z[L] == EL)
        s.add(3 * c[R] + 2 * v[R] + z[R] == ER)
        s.add(z3.Implies(gk[k] == 1, z3.And(v[R] == 0, z[R] == 0)))
    if eps == 1:
        j = n - 1
        E = z3.If(es == 1, m - 2 + 2 * gl, m)
        s.add(3 * c[j] + 2 * v[j] + z[j] == E)
        s.add(z3.Implies(gl == 1, z3.And(v[j] == 0, z[j] == 0)))
    for j in range(n - 1):
        s.add(c[j] <= c[j + 1])
    s.add(z3.Sum(sk) + es == C, z3.Sum(hk) + ew == H, z3.Sum(c) == V3)
    s.add(z3.Sum(v) == V + z3.Sum(gk) + es + gl)
    r = s.check()
    if r != z3.sat:
        return None if r == z3.unsat else 'tope'
    mo = s.model()
    ev = lambda x: mo.eval(x).as_long()
    return dict(n=n, m=m, s=[ev(x) for x in sk], h=[ev(x) for x in hk], t=[ev(x) for x in tk],
                g=[ev(x) for x in gk], c=[ev(x) for x in c], v=[ev(x) for x in v], z=[ev(x) for x in z],
                es=ev(es), ew=ev(ew), gl=ev(gl))


def llenar(col, desde, hasta, c, v):
    """Ternas desde la fila 'desde', luego pares; el resto ceros. hasta es exclusivo."""
    i = desde
    for _ in range(c):
        col[i], col[i + 1], col[i + 2] = 2, 1, 0
        i += 3
    for _ in range(v):
        col[i], col[i + 1] = 1, 0
        i += 2
    exigir(i <= hasta, 'llenado', desde, hasta, c, v)


def construir(sol):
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
        llenar(P[L], 0, l, sol['c'][L], sol['v'][L])
        ER = l + tk + 2 * gk
        if k == p - 1 and eps == 1 and sol['ew'] and len(pal) == 1 and tk == 1:
            ER -= 1
        llenar(P[R], 0, ER, sol['c'][R], sol['v'][R])
        if gk:
            exigir(P[R][l] == 1 and P[R][l + 1] == 0 and P[R][l - 1] == 2, 'colgante', k)
    if eps == 1:
        j = n - 1
        if sol['es']:
            P[n - 2][m - 2], P[n - 2][m - 1] = 4, 3
            P[j][m - 2], P[j][m - 1] = 1, 0
            llenar(P[j], 0, m - 2 + 2 * sol['gl'], sol['c'][j], sol['v'][j])
        else:
            if sol['ew']:
                P[n - 2][m - 1] = 3
            llenar(P[j], 0, m, sol['c'][j], sol['v'][j])
    return P


def verificar(P, n, m, H, C, V, V3, sol):
    cuenta = [0] * 5
    for col in P:
        for x in col:
            cuenta[x] += 1
    exigir(cuenta[3] == H + C and cuenta[4] == C and cuenta[1] == V + C + V3 and cuenta[2] == V3,
           'multiconjunto', cuenta)
    for j in range(n):
        for i in range(m):
            al, be = FORMA[P[j][i]]
            exigir(cumple_siempre(al - (n - 1 - j), be - (m - 1 - i)), 'd<=b', j, i)
    cu = sol['c'][n - 1]
    filas2a = tuple(3 * b for b in range(cu))
    uq = n - 3 if (sol['es'] or sol['ew']) else None
    verificar_patron_uniforme(P, n, m, filas2a, uq)
    return True


if __name__ == '__main__':
    import signal
    from collections import Counter
    from barrido import factible
    signal.alarm(int(sys.argv[1]))
    nmax, mmax = int(sys.argv[2]), int(sys.argv[3])
    dmax = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    tot = Counter(); ok = Counter(); topes = []; fallan = []
    usos = Counter()
    for n in range(2, nmax + 1):
        for m in range(3, mmax + 1):
            for C in range(1, n * m // 4 + 1):
                for V3 in range(1, n * (m // 3) + 1):
                    for H in range(0, m * (n // 2) + 1):
                        resto = n * m - 4 * C - 3 * V3 - 2 * H
                        if resto < 0:
                            break
                        for V in range(max(0, (resto - dmax + 1) // 2), resto // 2 + 1):
                            if not factible(n, m, H, C, V, V3):
                                continue
                            tot[n] += 1
                            sol = resolver(n, m, H, C, V, V3)
                            if sol is None:
                                fallan.append((n, m, H, C, V, V3))
                                continue
                            if sol == 'tope':
                                topes.append((n, m, H, C, V, V3))
                                continue
                            P = construir(sol)
                            verificar(P, n, m, H, C, V, V3, sol)
                            ok[n] += 1
                            usos['es'] += sol['es']; usos['ew'] += sol['ew']
                            usos['colg'] += sum(sol['g']) + sol['gl']
                            usos['sin_t'] += sum(1 for k in range(n // 2) if sol['s'][k] and not sol['t'][k])
        print('n', n, 'tot', tot[n], 'ok', ok[n], flush=True)
    print('TOTAL', sum(tot.values()), 'OK', sum(ok.values()), 'fallan', len(fallan), 'topes', len(topes), dict(usos))
    for f in fallan[:60]:
        print('FALLA', *f)
    for f in topes[:20]:
        print('TOPE', *f)
