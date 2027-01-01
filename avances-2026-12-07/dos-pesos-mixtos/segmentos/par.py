"""Teorema m par (TEOREMA_PAR.md): con m par, todo vector del modelo por punto cumple R, R-es o R-ew.

Sea n = 2p + 1 >= 5, m >= 4 par, C >= 1 y V3 >= 1. Ponemos M = m // 3 y r = m % 3.
Lema R par (§1): vale R con la F de f_R(), salvo en dos casos:
  (a1) r = 2, V = 0, V3 >= M y holgura <= 1;
  (a2) r = 1, V <= 1, V3 >= M y holgura = 0.
Teorema (§2): en a1 y a2, alguna elección de candidatos() cumple R-es o R-ew.
La prueba de la §2 usa z3 sobre los parámetros (p, M, P, H, C, V, V3, T, D).
P hace de p M, con tres consecuencias lineales: así la fórmula es de Presburger.

Uso:
  python3 par.py z3                     compara las fórmulas con el programa y prueba a1 y a2
  python3 par.py modelo NMAX MMAX [NMIN]       recorre m par: R por la regla, o a1/a2 por los candidatos
  python3 par.py cuadriculas NMAX MMAX [NMIN]  construye y verifica una cuadrícula por vector del modelo
"""
import sys
import collections

import reduccion_r as R  # importa ds_alineada, que fija las rutas
import reduccion_es as E


# ---------- §1: la F de la hipótesis R ----------

def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


def caso(n, m, H, C, V, V3):
    """'a1', 'a2' o None."""
    M, r, D = m // 3, m % 3, holgura(n, m, H, C, V, V3)
    if V3 < M:
        return None
    if r == 2 and V == 0 and D <= 1:
        return 'a1'
    if r == 1 and V <= 1 and D == 0:
        return 'a2'
    return None


def f_R(n, m, H, C, V, V3):
    """La F de la prueba del Lema R par, o None en a1 y a2."""
    M, r, D = m // 3, m % 3, holgura(n, m, H, C, V, V3)
    if V3 < M:
        v = min(V, (m - 3 * V3) // 2)
        return (V3, v, m - 3 * V3 - 2 * v)
    if r == 0:
        return (M, 0, 0)
    if r == 2:
        if V >= 1:
            return (M, 1, 0)
        return (M, 0, 2) if D >= 2 else None
    if V >= 2:
        return (M - 1, 2, 0)
    return (M, 0, 1) if D >= 1 else None


# ---------- §2: candidatos de R-es y R-ew ----------

def candidatos(n, m, H, C, V, V3):
    """Familia finita de elecciones (modo, F, Z*) en a1 y a2. Es la misma de candidatos_z3()."""
    M = m // 3
    if caso(n, m, H, C, V, V3) == 'a1':
        Fes, ymax, Fews = (M, 0, 0), M, [(M, 0, 2)]
    else:
        Fes, ymax, Fews = (M - 1, 1, 0), M - 1, [(M, 0, 1), (M - 1, 1, 2)]
    out = []
    y0 = min(ymax, (V3 - Fes[0]) // 2)
    for dy in range(3):
        Ry = m - 3 * (y0 - dy)
        s0 = min(C - 1, Ry // 2)
        for s in (s0, s0 - 1, s0 - 2, 1, 2, 3):
            out.append(('es', Fes, (s, Ry - 2 * s, 0)))
    for F in Fews:
        y1 = min(M, (V3 - F[0]) // 2)
        for dy in range(3):
            Ry = m - 3 * (y1 - dy)
            for s in (0, 1, 2, min(C, (Ry - 1) // 2)):
                out.append(('ew', F, (s, Ry - 2 * s, 0)))
    return out


def eleccion(n, m, H, C, V, V3):
    """Primera elección de candidatos() que cumple su hipótesis, o None."""
    adm = {}
    for modo, F, Z in candidatos(n, m, H, C, V, V3):
        if modo not in adm:
            adm[modo] = set(E.admitidas(n, m, H, C, V, V3, modo))
        if (F, Z) in adm[modo]:
            return modo, F, Z
    return None


# ---------- §2: la prueba con z3 ----------

def _z3():
    import z3
    return z3


def omin_par_z3(K, KM, KM1, M_impar, tau):
    """O(K, m, tau) con m par y K par: (finito, valor). KM = K M y KM1 = K (M - 1)."""
    z3 = _z3()
    par = tau % 2
    if M_impar:
        return tau <= KM, z3.If(tau - KM1 > par, tau - KM1, par)
    return tau + par <= KM, par


def acc_cumple(c, v, z, b):
    """b <= acc(F); el acceso infinito no pone cota."""
    z3 = _z3()
    return z3.If(v == 0, z3.Or(z == 0, b <= c), z3.If(v == 1, z3.Or(z <= 1, b <= c + 1), b <= c + 1))


def acc_es_cumple(c, v, z, b):
    """b <= acc_es(F)."""
    z3 = _z3()
    return z3.If(z3.And(v == 0, z >= 1), b <= c,
                 z3.Or(z3.And(v == 0, z == 0), z3.And(v == 1, z == 1), b <= c + 1))


def hipotesis_z3(modo, par, F, Z):
    """Hipótesis R-es o R-ew para (F, Z*), como reduccion_es.admitidas, con m par."""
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
    fin, O = omin_par_z3(K, KM, KM1, par['M_impar'], T)
    return z3.And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == alto, c <= V3, 3 * c <= alto, v <= V0, z <= W0,
                  C0 >= smin, H0 >= hmin, s >= smin, s <= C0, h >= hmin, h <= H0, z3.Or(nu == 0, nu == 2),
                  x >= 0, x % 3 == 0, ac(c, v, z, x / 3), Vs >= 0, T >= 0, fin,
                  W0 - z >= O - 2 * Hs,
                  z3.Not(z3.And(Hs + Vs == 0, T >= 1, z3.Or(Cs < 1, z3.And(p == 2, (m - 2 * Cs) % 3 == 2)))))


def candidatos_z3(c_caso, par):
    """candidatos() con parámetros simbólicos."""
    z3 = _z3()
    M, m, C, V3 = par['M'], par['m'], par['C'], par['V3']
    mn = lambda a, b: z3.If(a < b, a, b)
    if c_caso == 'a1':
        Fes, ymax, Fews = (M, 0, 0), M, [(M, 0, 2)]
    else:
        Fes, ymax, Fews = (M - 1, 1, 0), M - 1, [(M, 0, 1), (M - 1, 1, 2)]
    out = []
    y0 = mn(ymax, (V3 - Fes[0]) / 2)
    for dy in range(3):
        Ry = m - 3 * (y0 - dy)
        s0 = mn(C - 1, Ry / 2)
        for s in (s0, s0 - 1, s0 - 2, z3.IntVal(1), z3.IntVal(2), z3.IntVal(3)):
            out.append(('es', Fes, (s, Ry - 2 * s, z3.IntVal(0))))
    for F in Fews:
        y1 = mn(M, (V3 - F[0]) / 2)
        for dy in range(3):
            Ry = m - 3 * (y1 - dy)
            for s in (z3.IntVal(0), z3.IntVal(1), z3.IntVal(2), mn(C, (Ry - 1) / 2)):
                out.append(('ew', F, (s, Ry - 2 * s, z3.IntVal(0))))
    return out


def hechos_z3(c_caso):
    """Parámetros y hechos del modelo por punto (TEOREMA_PAR.md, §1, H1 a H6)."""
    z3 = _z3()
    p, M, P, H, C, V, V3, T, D = z3.Ints('p M P H C V V3 T D')
    r = 2 if c_caso == 'a1' else 1
    m = 3 * M + r
    n = 2 * p + 1
    hechos = [p >= 2, M >= 1, H >= 0,
              P >= 2 * M, P >= p, P - p - 2 * M + 2 >= 0,                          # P = p M: (p - 2)(M - 1) >= 0
              C >= 1, V >= 0, V3 >= M, T >= 0, T <= n, D >= 0,
              4 * C + 2 * H + 2 * V + 3 * V3 + D == 6 * P + 2 * p * r + 3 * M + r,   # = n m
              2 * C + H <= 3 * P + p * r,                                            # (H2) <= p m
              V3 <= 2 * P + M - 2 * p - 1 + T]                                       # (H5) <= n (M - 1) + T
    if c_caso == 'a1':
        hechos += [M % 2 == 0, V == 0, D <= 1]
    else:
        hechos += [M % 2 == 1, V <= 1, D == 0, T <= 2 * H + D, T <= n - 2]       # (H6)
    par = dict(p=p, M=M, P=P, m=m, H=H, C=C, V=V, V3=V3, D=D, M_impar=(c_caso == 'a2'))
    return hechos, par


def par_concreto(n, m, H, C, V, V3):
    z3 = _z3()
    p, M = n // 2, m // 3
    return dict(p=z3.IntVal(p), M=z3.IntVal(M), P=z3.IntVal(p * M), m=z3.IntVal(m), H=z3.IntVal(H),
                C=z3.IntVal(C), V=z3.IntVal(V), V3=z3.IntVal(V3), D=z3.IntVal(holgura(n, m, H, C, V, V3)),
                M_impar=(M % 2 == 1))


def compara():
    """Compara hipotesis_z3 con reduccion_es.admitidas en toda (F, Z*) de vectores chicos,
    y candidatos_z3 con candidatos() en todo vector a1/a2 con n <= 9 y m <= 16."""
    z3 = _z3()
    total = malos = 0
    for n in (5, 7):
        for m in (4, 8, 10):
            for C in range(1, 7):
                for H in range(0, 7):
                    for V in range(0, 3):
                        for V3 in range(1, 10):
                            D = holgura(n, m, H, C, V, V3)
                            if D < 0 or D > 2:
                                continue
                            par = par_concreto(n, m, H, C, V, V3)
                            for modo in ('es', 'ew'):
                                adm = set(E.admitidas(n, m, H, C, V, V3, modo))
                                alto = m - 2 if modo == 'es' else m
                                for c in range(0, alto // 3 + 1):
                                    for v in range(0, (alto - 3 * c) // 2 + 1):
                                        z = alto - 3 * c - 2 * v
                                        for s in range(0, C + 1):
                                            for h in range(0, H + 1):
                                                for nu in (0, 2):
                                                    F, Z = (c, v, z), (s, h, nu)
                                                    f = z3.is_true(z3.simplify(hipotesis_z3(
                                                        modo, par, tuple(map(z3.IntVal, F)), tuple(map(z3.IntVal, Z)))))
                                                    total += 1
                                                    if f != ((F, Z) in adm):
                                                        malos += 1
                                                        print('DISTINTAS', modo, (n, m, H, C, V, V3), F, Z, f, flush=True)
    print('hipótesis: fórmulas y programa coinciden en', total - malos, 'de', total, 'elecciones', flush=True)
    t2 = m2 = 0
    for n in (5, 7, 9):
        for m in range(4, 17, 2):
            M = m // 3
            for C in range(1, n * m // 4 + 1):
                for H in range(0, (n * m - 4 * C) // 2 + 1):
                    for V in range(0, 2):
                        for V3 in range(max(1, M), (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                            v = (n, m, H, C, V, V3)
                            cc = caso(*v)
                            if cc is None:
                                continue
                            par = par_concreto(*v)
                            ent = lambda x: x if isinstance(x, int) else z3.simplify(x).as_long()
                            simb = [(mo, tuple(ent(x) for x in F), tuple(ent(x) for x in Z))
                                    for mo, F, Z in candidatos_z3(cc, par)]
                            t2 += 1
                            if simb != [(mo, tuple(F), tuple(Z)) for mo, F, Z in candidatos(*v)]:
                                m2 += 1
                                print('CANDIDATOS DISTINTOS', v, flush=True)
    print('candidatos: coinciden en', t2 - m2, 'de', t2, 'vectores a1/a2', flush=True)
    return malos == 0 and m2 == 0


def prueba_z3():
    """Niega el teorema en a1 y en a2: hechos del modelo y ningún candidato sirve. Espera unsat."""
    z3 = _z3()
    ok = compara()
    for c_caso in ('a1', 'a2'):
        hechos, par = hechos_z3(c_caso)
        s = z3.Solver()
        s.add(hechos)
        s.add(z3.And([z3.Not(hipotesis_z3(mo, par, F, Z)) for mo, F, Z in candidatos_z3(c_caso, par)]))
        r = s.check()
        print(c_caso, 'negación del teorema:', r, flush=True)
        if r == z3.sat:
            print('   contraejemplo', s.model(), flush=True)
        ok = ok and r == z3.unsat
    return ok


# ---------- recorridos ----------

def vectores(nmax, mmax, nmin=5):
    """m par con 4 <= m <= mmax, nmin <= n <= nmax, C >= 1, V3 >= 1, holgura >= 0, 2C + H <= p m y V3 <= n M."""
    for n in range(nmin, nmax + 1, 2):
        p = n // 2
        for m in range(4, mmax + 1, 2):
            M = m // 3
            for C in range(1, n * m // 4 + 1):
                for H in range(0, min(p * m - 2 * C, (n * m - 4 * C) // 2) + 1):
                    for V in range(0, (n * m - 4 * C - 2 * H) // 2 + 1):
                        for V3 in range(1, min(n * M, (n * m - 4 * C - 2 * H - 2 * V) // 3) + 1):
                            yield n, m, H, C, V, V3


def modelo(nmax, mmax, nmin=5):
    est = collections.Counter()
    for v in vectores(nmax, mmax, nmin):
        n, m = v[0], v[1]
        F = f_R(*v)
        if F is not None:
            if F in R.admitidas(m, v[4], v[5]) and R.hipotesis(*v, F):
                est['R por la regla'] += 1
            elif not R.factible(*v):
                est['fuera del modelo'] += 1
            else:
                est['FALLA R'] += 1
                print('FALLA R', v, F, flush=True)
            continue
        if any(R.hipotesis(*v, G) for G in R.admitidas(m, v[4], v[5])):
            est['R en a1/a2: CONTRADICE EL LEMA'] += 1
            print('R EN a1/a2', v, flush=True)
            continue
        if not R.factible(*v):
            est['fuera del modelo'] += 1
            continue
        el = eleccion(*v)
        if el is None:
            est['FALLA ' + caso(*v)] += 1
            print('FALLA', caso(*v), v, flush=True)
        else:
            est[caso(*v) + ' por ' + el[0]] += 1
    print(nmin, '<= n <=', nmax, 'm <=', mmax, dict(sorted(est.items())), flush=True)


def cuadriculas(nmax, mmax, nmin=5):
    est = collections.Counter()
    for v in vectores(nmax, mmax, nmin):
        F = f_R(*v)
        if F is not None:
            if not (F in R.admitidas(v[1], v[4], v[5]) and R.hipotesis(*v, F)):
                continue
            R.construir(*v, F)
            est['R'] += 1
            continue
        if not R.factible(*v):
            continue
        modo, F, Z = eleccion(*v)
        E.construir(*v, modo, F, Z)
        est[modo] += 1
    print(nmin, '<= n <=', nmax, 'm <=', mmax, 'cuadrículas verificadas', dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'z3':
        prueba_z3()
    else:
        {'modelo': modelo, 'cuadriculas': cuadriculas}[sys.argv[1]](*[int(x) for x in sys.argv[2:]])
