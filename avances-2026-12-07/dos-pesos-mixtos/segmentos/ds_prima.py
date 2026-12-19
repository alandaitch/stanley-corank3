"""DS': disposición con segmentos y colgante con relleno.

Igual que ds_modelo.py, con dos cambios:
1. Orden en cada zona libre: ternas arriba, pares, ceros y, si hay colgante,
   la terna colgante al fondo (termina en el frente de la S superior).
2. La regla c no decreciente se reemplaza por la regla exacta de enfrentamiento:
   cada 2a enfrenta a su derecha una celda alta (a, 2a, w o w+a).
En la última columna las ternas quedan arriba y seguidas (Lema 3).
"""
import sys
import z3
from ds_alineada import verificar, exigir


def resolver2(n, m, H, C, V, V3, tope=30, forzar=None):
    p, eps = divmod(n, 2)
    s = z3.Solver()
    s.set('timeout', tope * 1000)
    I = lambda nom: z3.Int(nom)
    sk = [I(f's{k}') for k in range(p)]
    hk = [I(f'h{k}') for k in range(p)]
    tk = [I(f't{k}') for k in range(p)]
    gk = [I(f'g{k}') for k in range(p)]
    ct = [I(f'c{j}') for j in range(n)]   # ternas de arriba
    ga = [I(f'ga{j}') for j in range(n)]  # terna colgante (0 o 1)
    v = [I(f'v{j}') for j in range(n)]
    z = [I(f'z{j}') for j in range(n)]
    es, ew, gl = I('es'), I('ew'), I('gl')
    for x in sk + hk + ct + v + z:
        s.add(x >= 0)
    for x in tk + gk + ga + [es, ew, gl]:
        s.add(x >= 0, x <= 1)
    if eps == 0 or p == 0:
        s.add(es == 0, ew == 0)
    s.add(es + ew <= 1)
    s.add(z3.Implies(es == 0, gl == 0))
    seg = [2 * sk[k] + hk[k] for k in range(p)]
    E = [None] * n
    for k in range(p):
        s.add(seg[k] <= m, tk[k] <= hk[k], gk[k] + tk[k] <= 1, gk[k] <= sk[k])
        L, R = 2 * k, 2 * k + 1
        E[L] = m - seg[k]
        ER = m - seg[k] + tk[k] + 2 * gk[k]
        if k == p - 1 and eps == 1:
            s.add(z3.Implies(ew == 1, seg[k] >= 1))
            s.add(z3.Implies(ew == 1, z3.Or(hk[k] - tk[k] >= 1, z3.And(sk[k] == 0, hk[k] >= 1))))
            ER = ER - z3.If(z3.And(ew == 1, seg[k] == 1, tk[k] == 1), 1, 0)
            s.add(z3.Implies(es == 1, z3.And(sk[k] >= 1, hk[k] == tk[k])))
            s.add(z3.Implies(z3.And(es == 1, gk[k] == 1), sk[k] >= 2))
        E[R] = ER
        s.add(ga[L] == 0, ga[R] == gk[k])
    if eps == 1:
        E[n - 1] = z3.If(es == 1, m - 2 + 2 * gl, m)
        s.add(ga[n - 1] == gl)
    for j in range(n):
        s.add(3 * ct[j] + 2 * v[j] + z[j] + 3 * ga[j] == E[j])
    # última columna: ternas arriba y seguidas
    s.add(z3.Implies(ga[n - 1] == 1, z3.And(v[n - 1] == 0, z[n - 1] == 0)))

    def es2a(j, r):
        return z3.Or(z3.And(r < 3 * ct[j], r % 3 == 0), z3.And(ga[j] == 1, E[j] - 3 == r))

    def alta(j, r):
        """Celda (j, r) con rebaja a, 2a, w o w+a."""
        libre = r < E[j]
        enT = z3.And(r < 3 * ct[j], r % 3 != 2)
        enP = z3.And(r >= 3 * ct[j], r < 3 * ct[j] + 2 * v[j], (r - 3 * ct[j]) % 2 == 0)
        enG = z3.And(ga[j] == 1, z3.Or(E[j] - 3 == r, E[j] - 2 == r))
        alto_libre = z3.Or(enT, enP, enG)
        if j < 2 * p:
            k = j // 2
            if j % 2 == 0:
                fuera = z3.BoolVal(True)  # segmento de L: w o w+a
                if k == p - 1 and eps == 1:
                    fuera = z3.BoolVal(True)
            else:
                # frente de R: a en la fila superior de cada S
                d = r - (m - seg[k]) - tk[k]
                fuera = z3.And(d >= 0, d < 2 * sk[k], d % 2 == 0)
                if k == p - 1 and eps == 1:
                    # es: filas m-2, m-1 de R son una S (w+a, w); ew: w en m-1
                    if r >= m - 2:
                        fuera = z3.If(es == 1, z3.BoolVal(True),
                                      z3.If(z3.And(ew == 1, r == m - 1), z3.BoolVal(True), fuera))
        else:
            fuera = z3.BoolVal(r == m - 2) if r >= m - 2 else z3.BoolVal(False)
            fuera = z3.And(es == 1, fuera)
        return z3.If(libre, alto_libre, fuera)

    for j in range(n - 1):
        for r in range(m):
            s.add(z3.Implies(es2a(j, r), alta(j + 1, r)))
    s.add(z3.Sum(sk) + es == C, z3.Sum(hk) + ew == H, z3.Sum(ct) + z3.Sum(ga) == V3)
    s.add(z3.Sum(v) == V + z3.Sum(gk) + es + gl)
    if forzar == 'relleno':
        s.add(z3.Or([z3.And(ga[j] == 1, v[j] + z[j] >= 1) for j in range(n)]))
    elif forzar == 'salto':
        s.add(z3.Or([ct[j] > ct[j + 1] for j in range(n - 1)]))
    r = s.check()
    if r != z3.sat:
        return None if r == z3.unsat else 'tope'
    mo = s.model()
    ev = lambda x: mo.eval(x).as_long()
    ct_, ga_ = [ev(x) for x in ct], [ev(x) for x in ga]
    return dict(n=n, m=m, s=[ev(x) for x in sk], h=[ev(x) for x in hk], t=[ev(x) for x in tk],
                g=[ev(x) for x in gk], ct=ct_, ga=ga_, c=[a + b for a, b in zip(ct_, ga_)],
                v=[ev(x) for x in v], z=[ev(x) for x in z], es=ev(es), ew=ev(ew), gl=ev(gl))


def llenar2(col, hasta, ct, v, z, ga):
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


def construir2(sol):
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
        if k == p - 1 and eps == 1 and sol['es']:
            P[R][m - 2], P[R][m - 1] = 4, 3
        if k == p - 1 and eps == 1 and sol['ew']:
            P[R][m - 1] = 3
        llenar2(P[L], l, sol['ct'][L], sol['v'][L], sol['z'][L], sol['ga'][L])
        llenar2(P[R], ER, sol['ct'][R], sol['v'][R], sol['z'][R], sol['ga'][R])
    if eps == 1:
        j = n - 1
        hasta = m
        if sol['es']:
            P[j][m - 2], P[j][m - 1] = 1, 0
            hasta = m - 2 + 2 * sol['gl']
        llenar2(P[j], hasta, sol['ct'][j], sol['v'][j], sol['z'][j], sol['ga'][j])
    return P


if __name__ == '__main__':
    import signal
    from collections import Counter
    from barrido import factible
    signal.alarm(int(sys.argv[1]))
    nmax, mmax = int(sys.argv[2]), int(sys.argv[3])
    dmax = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    nmin = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    tot = Counter(); ok = Counter(); topes = []; fallan = []
    usos = Counter()
    for n in range(nmin, nmax + 1):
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
                            sol = resolver2(n, m, H, C, V, V3)
                            if sol is None:
                                fallan.append((n, m, H, C, V, V3))
                                continue
                            if sol == 'tope':
                                topes.append((n, m, H, C, V, V3))
                                continue
                            P = construir2(sol)
                            verificar(P, n, m, H, C, V, V3, sol)
                            ok[n] += 1
                            usos['es'] += sol['es']; usos['ew'] += sol['ew']
                            usos['colg'] += sum(sol['g']) + sol['gl']
                            usos['colg_relleno'] += sum(1 for j in range(n) if sol['ga'][j] and (sol['v'][j] or sol['z'][j]))
        print('n', n, 'tot', tot[n], 'ok', ok[n], flush=True)
    print('TOTAL', sum(tot.values()), 'OK', sum(ok.values()), 'fallan', len(fallan), 'topes', len(topes), dict(usos))
    for f in fallan[:80]:
        print('FALLA', *f)
    for f in topes[:40]:
        print('TOPE', *f)
