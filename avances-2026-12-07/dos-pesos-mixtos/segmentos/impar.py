"""Teorema m impar (TEOREMA_IMPAR.md): con m impar y delta > p, todo vector del modelo por punto
cumple R, R′, R-es o R-ew.

Sea n = 2p + 1 >= 5, m = 2 mu + 1 >= 5, C >= 1, V3 >= 1 y delta = p mu + 1 - C > p.
Ponemos M = m // 3, r = m % 3 y D la holgura.
candidatos() da diez elecciones: seis F para R y R′, tres para R-es y una para R-ew.
La prueba usa z3 sobre los parámetros (p, M, P, H, C, V, V3, T, D). Separa quince casos:
la parte A (no valen a la vez V <= 1 y D <= 1) con cada r, y la parte B con cada r, V y D.
P hace de p M, con consecuencias lineales: así cada fórmula es de Presburger.

Uso:
  python3 impar.py z3                            compara las fórmulas con el programa y prueba los quince casos
  python3 impar.py modelo NMAX MMAX [NMIN]       recorre m impar con delta > p
  python3 impar.py cuadriculas NMAX MMAX [NMIN]  construye y verifica una cuadrícula por vector del modelo
"""
import sys
import collections

import reduccion_r as R  # importa ds_alineada, que fija las rutas
import reduccion_es as E
import r_prima as RP
from par import acc_cumple, acc_es_cumple


def _z3():
    import z3
    return z3


def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


# ---------- la familia de candidatos, con enteros o con z3 ----------

def _es_int(*xs):
    return all(isinstance(x, int) for x in xs)


def mn(a, b):
    return min(a, b) if _es_int(a, b) else _z3().If(a < b, a, b)


def dv(a, k):
    """Parte entera de a / k, con k > 0. z3 usa la misma división en enteros."""
    return a // k if isinstance(a, int) else a / k


def candidatos_gen(par, r):
    """Las diez elecciones (modo, F, Z*). par tiene p, M, m, H, C, V, V3, D y dR; r es concreto."""
    p, M, m, H, C, V, V3, D, dR = (par[k] for k in ('p', 'M', 'm', 'H', 'C', 'V', 'V3', 'D', 'dR'))
    cero = 0 * M
    c0 = mn(V3, M)
    out = [('R', (c0, cero, m - 3 * c0), None), ('R', (c0, cero + 1, m - 3 * c0 - 2), None)]
    c1 = c0 - 1
    v1 = mn(V, dv(m - 3 * c1, 2))
    out.append(('R', (c1, v1, m - 3 * c1 - 2 * v1), None))
    c2 = dR + 1
    v2 = mn(V, dv(m - 3 * c2, 2))
    out.append(('Rp', (c2, v2, m - 3 * c2 - 2 * v2), None))
    v3 = mn(V, dv(m - 3 * c0, 2))
    out.append(('Rp', (c0, v3, m - 3 * c0 - 2 * v3), None))
    out.append(('Rp', (c0, v3 - 1, m - 3 * c0 - 2 * v3 + 2), None))
    if r == 0:
        return out
    if r == 1:
        Fes, Few = (M - 1, cero + 1, cero), (M, cero, cero + 1)
    else:
        Fes, Few = (M, cero, cero), (M, cero, cero + 2)
    K = 2 * p - 2
    c = Fes[0]
    y0 = mn(M, dv(V3 - c, 2))
    y1 = mn(M, dv(V3 - c - K + D + 2 * H, 2))
    for y in (y0, y1, y1 - 1):
        Ry = m - 3 * y
        s = mn(C - 1, dv(Ry, 2))
        out.append(('es', Fes, (s, Ry - 2 * s, cero)))
    y = mn(M, dv(V3 - M, 2))
    out.append(('ew', Few, (cero, m - 3 * y, cero)))
    return out


def par_entero(n, m, H, C, V, V3):
    mu = m // 2
    return dict(p=n // 2, M=m // 3, m=m, H=H, C=C, V=V, V3=V3, D=holgura(n, m, H, C, V, V3),
                dR=2 * (n * mu - 2 * C - V - V3))


def candidatos(n, m, H, C, V, V3):
    return candidatos_gen(par_entero(n, m, H, C, V, V3), m % 3)


def sirve(v, modo, F, Z, cache):
    """¿La elección cumple su hipótesis según los programas de cada teorema?"""
    n, m, H, C, V, V3 = v
    if modo == 'R':
        if 'R' not in cache:
            cache['R'] = set(R.admitidas(m, V, V3))
        return F in cache['R'] and R.hipotesis(*v, F)
    if modo == 'Rp':
        if 'Rp' not in cache:
            cache['Rp'] = set(RP.candidatas(*v))
        return F in cache['Rp']
    if modo not in cache:
        cache[modo] = set(E.admitidas(*v, modo))
    return (F, Z) in cache[modo]


def eleccion(n, m, H, C, V, V3):
    """Primera elección de candidatos() que cumple su hipótesis, o None."""
    v, cache = (n, m, H, C, V, V3), {}
    for modo, F, Z in candidatos(*v):
        if sirve(v, modo, F, Z, cache):
            return modo, F, Z
    return None


# ---------- las hipótesis en z3 ----------

def omin_impar_z3(K, KM, KM1, M_par, tau):
    """O(K, m, tau) con m impar y K par: (finito, valor). KM = K M y KM1 = K (M - 1)."""
    z3 = _z3()
    O = z3.If(K - tau > tau % 2, K - tau, tau % 2)
    if M_par:
        O = z3.If(tau - KM1 > O, tau - KM1, O)
    return tau <= KM, O


def hip_R_z3(par, F):
    """Hipótesis R para F = (c, v, z), como reduccion_r.admitidas e hipotesis."""
    z3 = _z3()
    p, M, P, m, H, V, V3, D = (par[k] for k in ('p', 'M', 'P', 'm', 'H', 'V', 'V3', 'D'))
    c, v, z = F
    tau = V3 - c
    fin, O = omin_impar_z3(2 * p, 2 * P, 2 * P - 2 * p, par['M_par'], tau)
    return z3.And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == m, c <= V3, v <= V,
                  acc_cumple(c, v, z, z3.If(M < tau, M, tau)), fin, D - z >= 0, D - z >= O - 2 * H)


def hip_Rp_z3(par, F):
    """Hipótesis R′ para F, como r_prima.candidatas."""
    z3 = _z3()
    p, m, H, V, V3, D = (par[k] for k in ('p', 'm', 'H', 'V', 'V3', 'D'))
    c, v, z = F
    tau = V3 - c
    N = 2 * p
    return z3.And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == m, c <= V3, v <= V, tau <= N,
                  D - z == z3.If(N - tau - 2 * H > 0, N - tau - 2 * H, 0),
                  acc_cumple(c, v, z, z3.If(tau < 1, tau, 1)))


def hip_es_ew_z3(modo, par, F, Z):
    """Hipótesis R-es o R-ew para (F, Z*), como reduccion_es.admitidas, con m impar."""
    z3 = _z3()
    p, M, P, m, H, C, V, V3, D = (par[k] for k in ('p', 'M', 'P', 'm', 'H', 'C', 'V', 'V3', 'D'))
    c, v, z = F
    s, h, nu = Z
    K, KM, KM1 = 2 * p - 2, 2 * P - 2 * M, 2 * P - 2 * M - (2 * p - 2)
    if modo == 'es':
        alto, C0, H0, V0, W0, smin, hmin, ac = m - 2, C - 1, H, V + 1, D, 1, 0, acc_es_cumple
    else:
        alto, C0, H0, V0, W0, smin, hmin, ac = m, C, H - 1, V, D + 2, 0, 1, acc_cumple
    x = m - 2 * s - h - nu
    Cs, Hs, Vs, T = C0 - s, H0 - h, V0 - v - nu, V3 - c - 2 * (x / 3)
    fin, O = omin_impar_z3(K, KM, KM1, par['M_par'], T)
    return z3.And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == alto, c <= V3, 3 * c <= alto, v <= V0, z <= W0,
                  C0 >= smin, H0 >= hmin, s >= smin, s <= C0, h >= hmin, h <= H0, z3.Or(nu == 0, nu == 2),
                  x >= 0, x % 3 == 0, ac(c, v, z, x / 3), Vs >= 0, T >= 0, fin,
                  W0 - z >= O - 2 * Hs,
                  z3.Not(z3.And(Hs + Vs == 0, T >= 1, z3.Or(Cs < 1, z3.And(p == 2, (m - 2 * Cs) % 3 == 2)))))


def hip_z3(par, modo, F, Z):
    if modo == 'R':
        return hip_R_z3(par, F)
    if modo == 'Rp':
        return hip_Rp_z3(par, F)
    return hip_es_ew_z3(modo, par, F, Z)


def hechos_z3(r):
    """Parámetros y hechos del modelo por punto con m = 3M + r impar y delta > p (TEOREMA_IMPAR.md, §1)."""
    z3 = _z3()
    p, M, P, H, C, V, V3, T, D = z3.Ints('p M P H C V V3 T D')
    m = 3 * M + r
    n = 2 * p + 1
    nm = 6 * P + 2 * p * r + 3 * M + r      # n m
    pm = 3 * P + p * r                      # p m
    hechos = [p >= 2, M >= 1, H >= 0, C >= 1, V >= 0, V3 >= 1, T >= 0, D >= 0,
              M % 2 == (0 if r == 1 else 1),                                   # m impar
              P >= 2 * M, P >= p, P - p - 2 * M + 2 >= 0,                      # P = p M: (p - 2)(M - 1) >= 0
              4 * C + 2 * H + 2 * V + 3 * V3 + D == nm,                         # (N1): D es la holgura
              2 * C + H <= pm,                                                  # (N3)
              2 * V + 2 * V3 + 4 * C <= nm - n,                                 # (N2): V + V3 <= n mu - 2C
              V3 <= 2 * P + M - 2 * p - 1 + T,                                  # (H5): V3 <= n (M - 1) + T
              2 * C <= pm - p - 2 * p]                                          # delta > p: C <= p mu - p
    if r == 1:
        hechos += [P - 2 * p - 2 * M + 4 >= 0,                                 # M par: (p - 2)(M - 2) >= 0
                   T <= 2 * H + D]                                              # (H6)
    hechos += [T <= n - 2] if r <= 1 else [T <= n]                             # (H6) con r = 1, (H7) con r = 0
    dR = nm - n - 4 * C - 2 * V - 2 * V3
    par = dict(p=p, M=M, P=P, m=m, H=H, C=C, V=V, V3=V3, D=D, T=T, dR=dR, M_par=(r == 1))
    return hechos, par


def par_concreto(n, m, H, C, V, V3):
    z3 = _z3()
    d = par_entero(n, m, H, C, V, V3)
    out = {k: z3.IntVal(x) for k, x in d.items()}
    out['P'] = z3.IntVal(d['p'] * d['M'])
    out['M_par'] = (d['M'] % 2 == 0)
    return out


def compara():
    """Compara hip_z3 con los programas en toda elección de vectores chicos,
    y candidatos_gen con z3 contra candidatos() en un recorrido de vectores."""
    z3 = _z3()
    I = z3.IntVal
    es_v = lambda f: z3.is_true(z3.simplify(f))
    tot, mal = collections.Counter(), collections.Counter()
    for n in (5, 7):
        for m in (5, 7, 9, 11):
            for C in range(1, 7):
                for H in range(0, 6):
                    for V in range(0, 4):
                        for V3 in range(1, 9):
                            D = holgura(n, m, H, C, V, V3)
                            if D < 0 or D > 3:
                                continue
                            v = (n, m, H, C, V, V3)
                            par = par_concreto(*v)
                            cache = {}
                            for c in range(0, m // 3 + 1):
                                for vv in range(0, (m - 3 * c) // 2 + 1):
                                    F = (c, vv, m - 3 * c - 2 * vv)
                                    for modo in ('R', 'Rp'):
                                        tot[modo] += 1
                                        if es_v(hip_z3(par, modo, tuple(map(I, F)), None)) != sirve(v, modo, F, None, cache):
                                            mal[modo] += 1
                                            print('DISTINTAS', modo, v, F, flush=True)
                            for modo in ('es', 'ew'):
                                alto = m - 2 if modo == 'es' else m
                                for c in range(0, alto // 3 + 1):
                                    for vv in range(0, (alto - 3 * c) // 2 + 1):
                                        F = (c, vv, alto - 3 * c - 2 * vv)
                                        for s in range(0, C + 1):
                                            for h in range(0, H + 1):
                                                for nu in (0, 2):
                                                    Z = (s, h, nu)
                                                    f = hip_z3(par, modo, tuple(map(I, F)), tuple(map(I, Z)))
                                                    tot[modo] += 1
                                                    if es_v(f) != sirve(v, modo, F, Z, cache):
                                                        mal[modo] += 1
                                                        print('DISTINTAS', modo, v, F, Z, flush=True)
    print('hipótesis: fórmulas y programas coinciden en', dict(tot - mal), 'de', dict(tot), flush=True)
    t2 = m2 = 0
    ent = lambda x: x if isinstance(x, int) else z3.simplify(x).as_long()
    tup = lambda X: None if X is None else tuple(ent(x) for x in X)
    for v in vectores(9, 13):
        par = par_concreto(*v)
        simb = [(mo, tup(F), tup(Z)) for mo, F, Z in candidatos_gen(par, v[1] % 3)]
        conc = [(mo, tup(F), tup(Z)) for mo, F, Z in candidatos(*v)]
        t2 += 1
        if simb != conc:
            m2 += 1
            print('CANDIDATOS DISTINTOS', v, flush=True)
    print('candidatos: coinciden en', t2 - m2, 'de', t2, 'vectores', flush=True)
    return sum(mal.values()) == 0 and m2 == 0


def casos():
    """Los quince casos: (r, None) es la parte A; (r, (V, D)) es la parte B."""
    for r in (0, 1, 2):
        yield r, None
        for v0 in (0, 1):
            for d0 in (0, 1):
                yield r, (v0, d0)


def prueba_z3():
    """Niega el teorema en cada caso: hechos del modelo y ningún candidato sirve. Espera unsat.
    También muestra que los hechos de cada caso son satisfacibles."""
    z3 = _z3()
    ok = compara()
    for r, parte in casos():
        hechos, par = hechos_z3(r)
        if parte is None:
            hechos = hechos + [z3.Not(z3.And(par['V'] <= 1, par['D'] <= 1))]
            nombre = 'r = %d, parte A' % r
        else:
            hechos = hechos + [par['V'] == parte[0], par['D'] == parte[1]]
            nombre = 'r = %d, parte B, V = %d, D = %d' % (r, parte[0], parte[1])
        s = z3.Solver()
        s.add(hechos)
        vacio = s.check()
        s.add(z3.And([z3.Not(hip_z3(par, mo, F, Z)) for mo, F, Z in candidatos_gen(par, r)]))
        res = s.check()
        print(nombre, '| hechos:', vacio, '| negación del teorema:', res, flush=True)
        if res == z3.sat:
            print('   contraejemplo', s.model(), flush=True)
        ok = ok and res == z3.unsat and vacio == z3.sat
    print('teorema m impar:', 'probado' if ok else 'NO PROBADO', flush=True)
    return ok


# ---------- recorridos ----------

def vectores(nmax, mmax, nmin=5):
    """m impar con 5 <= m <= mmax, nmin <= n <= nmax, C >= 1, V3 >= 1, delta > p, (N1) a (N3) y V3 <= n M."""
    for n in range(nmin, nmax + 1, 2):
        p = n // 2
        for m in range(5, mmax + 1, 2):
            M, mu = m // 3, m // 2
            for C in range(1, p * mu - p + 1):
                for H in range(0, min(p * m - 2 * C, (n * m - 4 * C) // 2) + 1):
                    for V in range(0, n * mu - 2 * C + 1):
                        top = min(n * M, n * mu - 2 * C - V, (n * m - 4 * C - 2 * H - 2 * V) // 3)
                        for V3 in range(1, top + 1):
                            yield n, m, H, C, V, V3


def parte(n, m, H, C, V, V3):
    return 'B' if V <= 1 and holgura(n, m, H, C, V, V3) <= 1 else 'A'


def modelo(nmax, mmax, nmin=5):
    est = collections.Counter()
    for v in vectores(nmax, mmax, nmin):
        el = eleccion(*v)
        if el is not None:
            est['parte %s por %s' % (parte(*v), el[0])] += 1
        elif not R.factible(*v):
            est['fuera del modelo'] += 1
        else:
            est['FALLA'] += 1
            print('FALLA', v, flush=True)
    print(nmin, '<= n <=', nmax, 'm <=', mmax, dict(sorted(est.items())), flush=True)


def cuadriculas(nmax, mmax, nmin=5):
    est = collections.Counter()
    for v in vectores(nmax, mmax, nmin):
        el = eleccion(*v)
        if el is None:
            assert not R.factible(*v), v
            continue
        modo, F, Z = el
        if modo == 'R':
            R.construir(*v, F)
        elif modo == 'Rp':
            RP.construir_S(*v, F)
        else:
            E.construir(*v, modo, F, Z)
        est[modo] += 1
    print(nmin, '<= n <=', nmax, 'm <=', mmax, 'cuadrículas verificadas', dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'z3':
        prueba_z3()
    else:
        {'modelo': modelo, 'cuadriculas': cuadriculas}[sys.argv[1]](*[int(x) for x in sys.argv[2:]])
