# Teorema I: Teorema B con H' = H + 2C, conversión de §2.2, reglas simbólicas e ideales 3D.
from lib import *


def facts(n, m, big, lines):
    """Comprueba los cinco hechos de §2.1 y las cotas por punto."""
    st, mono = classify(n, m, big)
    H, C, V, V3 = st['H'], st['C'], st['V'], st['V3']
    Hp = H + 2 * C
    Tp = list(range(n, n + m))
    Qp = list(range(n))
    errs = []
    if not 3 * V3 + 2 * Hp + 2 * V <= n * m: errs.append('h1')
    if not Hp <= m * (n // 2): errs.append('h2')
    if not (V3 <= n * (m // 3) and V3 <= L3_of(Tp, lines)): errs.append('h3')
    if V3 >= 1 and not V <= Phi(m, n, V3): errs.append('h4')
    # cotas por punto
    for t in Tp:
        ht = sum(1 for L in big if t in L and sum(1 for x in L if x < n) == 2 and len(L) == 3)
        ct = sum(1 for L in big if t in L and sum(1 for x in L if x < n) == 2 and len(L) == 4)
        if ht + ct > n // 2: errs.append(('pt_t', t))
    for q in Qp:
        c3 = sum(1 for L in big if q in L and len(L) == 4 and sum(1 for x in L if x < n) == 1)
        v2 = sum(1 for L in big if q in L and len(L) == 3 and sum(1 for x in L if x < n) == 1)
        sq = sum(1 for L in big if q in L and len(L) == 4 and sum(1 for x in L if x < n) == 2)
        if 3 * c3 + 2 * v2 + 2 * sq > m: errs.append(('pt_q', q))
    # rango
    rkT = is_rank3(Tp, lines)
    rkQ = is_rank3(Qp, lines)
    if V3 >= 1 and not rkT and m != 3: errs.append('rkT')
    if C >= 1 and n >= 3 and not rkQ: errs.append('rkQ')
    return st, mono, errs, rkQ, rkT


def requirements(n, m, d):
    """Unidades y exclusiones que la cuadrícula pide a G_Q^0 y G_T^0."""
    inQ, outQ, inT, outT = [], [], [], []
    for j in range(n):
        x = d[j][m - 1]
        b = (n - 1 - j, 0)
        if x == W_ and sub(b, x) != (0, 0):
            if j == n - 1 or d[j + 1][m - 1] != Z:
                inQ.append((j, n - 3 - j, 0))
        elif x not in (Z, A_, A2, W_):
            raise ValueError('rebaja grande en la fila m-1')
    for i in range(m):
        x = d[n - 1][i]
        if x == A2:
            outT.append((0, m - 3 - i, i))
        elif x == A_ and (i == m - 1 or d[n - 1][i + 1] != Z):
            inT.append((0, m - 3 - i, i))
        elif x not in (Z, A_, A2):
            raise ValueError('rebaja grande en la columna n-1')
    return inQ, outQ, inT, outT


def run_config(n, m, big, weights_list, fill='greedy', order=None, want_ideals=True):
    lines = all_lines(n + m, big)
    st, mono, errs, rkQ, rkT = facts(n, m, big, lines)
    H, C, V, V3 = st['H'], st['C'], st['V'], st['V3']
    rec = dict(n=n, m=m, H=H, C=C, V=V, V3=V3, mono=sorted(mono.items()), facts=errs)
    assert not errs, errs
    if V3 < 1 or C < 1:
        rec['skip'] = 'V3=0 o C=0'
        return rec
    Hp = H + 2 * C
    sol = theorem_B(n, m, Hp, V3, V, fill=fill)
    K = K_of(n, sol['r'], sol['ew'])
    rec['anom'] = sol['anom']
    assert not sol['anom'], ('anomalía del Teorema B', sol['anom'], sol)
    rec.update(r=sol['r'], ew=sol['ew'], branch=sol['branch'], ord=sol['ord'], K=K,
               corol=(H >= 2 * (n // 2) + 2 * (n % 2)))
    if K < C:
        rec['skip'] = 'K<C'
        return rec
    assert n >= 3 and rkQ
    dB = grid_B(n, m, sol)
    msB = multiset(dB)
    assert msB == Counter({W_: Hp, A_: V + V3, A2: V3}) - Counter(), (msB, Hp, V, V3)
    unitQ = {n - 3} if sol['ew'] else set()
    eB = check_symbolic(n, m, dB, unitQ_cols=unitQ, cT=sol['c'][n - 1])
    assert eB == [], ('Teorema B', eB, sol)
    d = [col[:] for col in dB]
    done = convert(n, m, d, sol, C, order=order)
    assert done == C
    ms = multiset(d)
    target = Counter({W_: H + C, A_: V + C + V3, WA: C, A2: V3})
    target = Counter({k: v for k, v in target.items() if v})
    assert ms == target, (ms, target)
    e = check_symbolic(n, m, d, unitQ_cols=unitQ, cT=sol['c'][n - 1])
    assert e == [], ('conversión', e, sol)
    inQ, outQ, inT, outT = requirements(n, m, d)
    assert set(inQ) <= {(n - 3, 0, 0)} and not outQ and not inT
    assert set(outT) == {(0, m - 3 - 3 * b, 3 * b) for b in range(sol['c'][n - 1])}
    rec['grid'] = [[list(x) for x in col] for col in d]
    if not want_ideals:
        return rec
    Qp = list(range(n))
    Tp = list(range(n, n + m))
    hQ = unit_hvector(Qp, lines)
    hT = unit_hvector(Tp, lines)
    GQ = unit_ideal(n - 3, hQ, must_in=inQ, must_out=outQ) if hQ else set()
    GT = unit_ideal(m - 3, hT, must_in=inT, must_out=outT) if hT else set()
    if GQ in (None, 'unknown') or GT in (None, 'unknown'):
        rec['unit_fail'] = (str(GQ)[:20], str(GT)[:20], inQ, outT, hQ, hT)
        raise AssertionError(('ideal unitario', rec['unit_fail']))
    assert check_unit(GQ, n - 3, hQ) and check_unit(GT, m - 3, hT)
    res = []
    for (w, a) in weights_list:
        wts = [w] * n + [a] * m
        M = sum(wts)
        exp = expected_third_diff(wts, lines)
        S = build_ideal(n, m, w, a, d, GQ, GT)
        ok, info = verify_ideal(S, M, exp)
        res.append(((w, a), ok, info if not ok else len(S)))
        assert ok, ((w, a), info, rec)
    rec['ideals'] = res
    return rec
