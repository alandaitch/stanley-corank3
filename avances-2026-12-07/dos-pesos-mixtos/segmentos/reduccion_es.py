"""Teoremas R-es y R-ew (TEOREMA_R_ES.md): n impar con la cadena es o el arreglo ew y un último par designado.

El último par Z* = (s*, h*, nu*) es de tipo Z: sus dos columnas llevan x*/3 ternas y nu*/2 verticales,
con x* = m - 2s* - h* - nu*, x* múltiplo de 3 y nu* en {0, 2}. Su L tiene acceso infinito.
  es: L de Z* termina en S (palabra H^h* S^s*), s* >= 1. La columna libre tiene altura m - 2.
  ew: L de Z* termina en H (palabra S^s* H^h*), h* >= 1. La columna libre tiene altura m.
Las otras n - 3 columnas salen de P+, P o solo cuadrados, como en el Teorema R.

Hipótesis para (n, m, H, C, V, V3), F = (c, v, z) y Z* (ver la nota):
  (E*) W >= max(0, O(n-3, m, tau*) - 2H*), con W = Delta - z (es) o Delta + 2 - z (ew)
  (F*) x*/3 <= acceso de F (con la cadena en es)
  (P*) si H* = V* = 0 y tau* >= 1: C* >= 1, y n >= 7 o m - 2C* no es 2 módulo 3 (Teorema P)

Uso:
  python3 reduccion_es.py residuo NS MMIN MMAX   residuo de R y R′: ¿cumple R-es o R-ew? Construye con toda (F, Z*)
  python3 reduccion_es.py todos NS MMIN MMAX     todo vector con holgura >= 0: construye con toda (F, Z*) admitida
NS es una lista de n impares >= 5 separados por comas.
"""
import sys
import collections
import reduccion_r as R  # importa ds_alineada, que fija las rutas
import r_prima as RP
import p_mas as PM
import par_constructivo as PC
from ds_alineada import verificar
from ds_prima import llenar2
from barrido import factible

INF = 10 ** 9


def acc_es(c, v, z):
    """Acceso de F con la cadena: sus dos filas de abajo llevan (a, 0)."""
    if v == 0:
        return c if z >= 1 else INF
    if v == 1:
        return INF if z == 1 else c + 1
    return c + 1


def admitidas(n, m, H, C, V, V3, modo):
    """Pares (F, Z*) que cumplen la hipótesis R-es o R-ew."""
    N = n - 1
    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    if modo == 'es':
        alto, C0, H0, V0, W0, s_min, h_min = m - 2, C - 1, H, V + 1, D, 1, 0
    else:
        alto, C0, H0, V0, W0, s_min, h_min = m, C, H - 1, V, D + 2, 0, 1
    res = []
    if C0 < s_min or H0 < h_min:
        return res
    for c in range(0, min(V3, alto // 3) + 1):
        for v in range(0, min(V0, (alto - 3 * c) // 2) + 1):
            z = alto - 3 * c - 2 * v
            if z > W0:
                continue
            ac = acc_es(c, v, z) if modo == 'es' else R.acc_F(c, v, z)
            for s in range(s_min, C0 + 1):
                for h in range(h_min, H0 + 1):
                    for nu in (0, 2):
                        x = m - 2 * s - h - nu
                        if x < 0 or x % 3 or x // 3 > ac:
                            continue
                        Cs, Hs, Vs, T = C0 - s, H0 - h, V0 - v - nu, V3 - c - 2 * x // 3
                        if Vs < 0 or T < 0:
                            continue
                        if W0 - z < max(0, R.omin(N - 2, m, T) - 2 * Hs):
                            continue
                        if Hs + Vs == 0 and T >= 1 and (Cs < 1 or (n < 7 and (m - 2 * Cs) % 3 == 2)):
                            continue
                        res.append(((c, v, z), (s, h, nu)))
    return res


def resto(n2, m, H, C, V, T):
    """Solución de DS′ para n2 columnas, como el paso 1 del Teorema R."""
    cajas = R.empacar(n2, m, 2 * H, 2 * C + V, T)
    assert cajas is not None, 'empaque'
    if H + V >= 1:
        perfil = R.perfil_P_mas(cajas, 2 * C, V)
        est, total = PM.armar(m, perfil)
        est = PM.normalizar(m, est)
        inf = PM.estado_info(m, est)
        orden = PM.ordenar(inf)
        return PM.quitar(n2, m, est, inf, orden, T), 'P+'
    if T >= 1:
        sol = PC.resolver_perfil(n2, m, R.perfil_P(cajas, 2 * C))
        assert sol is not None, 'Teorema P'
        return sol, 'P'
    return R.solo_cuadrados(n2, m, cajas, 2 * C), 'solo S'


def grilla(n, m, sol, Z, F, modo):
    s_, h_, nu = Z
    x = m - 2 * s_ - h_ - nu
    tot = {k: list(sol[k]) for k in ('s', 'h', 't', 'g', 'ct', 'ga', 'v', 'z')}
    tot['s'].append(s_); tot['h'].append(h_); tot['t'].append(0); tot['g'].append(0)
    for _ in range(2):
        tot['ct'].append(x // 3); tot['ga'].append(0); tot['v'].append(nu // 2); tot['z'].append(0)
    p = (n - 1) // 2
    P = [[0] * m for _ in range(n)]
    for k in range(p):
        L, Rc = 2 * k, 2 * k + 1
        s, h, t, g = tot['s'][k], tot['h'][k], tot['t'][k], tot['g'][k]
        if k < p - 1:
            pal = ['H'] * t + ['S'] * s + ['H'] * (h - t)
        elif modo == 'es':
            pal = ['H'] * h + ['S'] * s
        else:
            pal = ['S'] * s + ['H'] * h
        i = m - 2 * s - h
        for e in pal:
            if e == 'H':
                P[L][i], P[Rc][i] = 3, 0
                i += 1
            else:
                P[L][i], P[L][i + 1], P[Rc][i], P[Rc][i + 1] = 4, 3, 1, 0
                i += 2
        l = m - 2 * s - h
        if k == p - 1 and modo == 'es':
            assert pal[-1] == 'S'
            P[Rc][m - 2], P[Rc][m - 1] = 4, 3
        if k == p - 1 and modo == 'ew':
            assert pal[-1] == 'H'
            P[Rc][m - 1] = 3
        llenar2(P[L], l, tot['ct'][L], tot['v'][L], tot['z'][L], tot['ga'][L])
        llenar2(P[Rc], l + t + 2 * g, tot['ct'][Rc], tot['v'][Rc], tot['z'][Rc], tot['ga'][Rc])
    c, v, z = F
    alto = m
    if modo == 'es':
        P[n - 1][m - 2], P[n - 1][m - 1] = 1, 0
        alto = m - 2
    llenar2(P[n - 1], alto, c, v, z, 0)
    cs = [a + b for a, b in zip(tot['ct'], tot['ga'])] + [c]
    return P, cs


def construir(n, m, H, C, V, V3, modo, F, Z):
    """Construye la solución y la verifica celda por celda. Devuelve la rama del resto."""
    c, v, z = F
    s, h, nu = Z
    x = m - 2 * s - h - nu
    if modo == 'es':
        Cs, Hs, Vs = C - 1 - s, H - h, V + 1 - v - nu
    else:
        Cs, Hs, Vs = C - s, H - 1 - h, V - v - nu
    T = V3 - c - 2 * x // 3
    sol, rama = resto(n - 3, m, Hs, Cs, Vs, T)
    P, cs = grilla(n, m, sol, Z, F, modo)
    verificar(P, n, m, H, C, V, V3, dict(c=cs, es=int(modo == 'es'), ew=int(modo == 'ew')))
    return rama


def vectores(n, m):
    p = n // 2
    for C in range(1, p * m + 1):
        for H in range(0, p * m + 1):
            for V in range(0, n * (m // 2) + 1):
                for V3 in range(1, n * m // 3 + 1):
                    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                    if D < 0:
                        break
                    yield H, C, V, V3, D


def main(modo, ns, m0, m1):
    for n in ns:
        assert n % 2 == 1 and n >= 5
        p = n // 2
        for m in range(m0, m1 + 1):
            mu = m // 2
            est = collections.Counter()
            for H, C, V, V3, D in vectores(n, m):
                if modo == 'residuo':
                    if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
                        continue
                    if not factible(n, m, H, C, V, V3):
                        continue
                    est['residuo de R'] += 1
                    if m % 2 == 1 and RP.candidatas(n, m, H, C, V, V3):
                        est['con R′'] += 1
                        continue
                cubre = []
                for md in ('es', 'ew'):
                    fz = admitidas(n, m, H, C, V, V3, md)
                    if fz:
                        cubre.append(md)
                        est['con R-' + md] += 1
                    for F, Z in fz:
                        try:
                            rama = construir(n, m, H, C, V, V3, md, F, Z)
                            est['construida %s (%s)' % (md, rama)] += 1
                        except Exception as e:
                            est['FALLA'] += 1
                            print('FALLA', md, (n, m, H, C, V, V3), F, Z, repr(e)[:100], flush=True)
                if modo == 'residuo':
                    sat = m % 2 == 1 and C >= p * mu - 1
                    clase = 'saturado' if sat else ('holgura <= 1' if D <= 1 else 'OTRO')
                    if not cubre:
                        est['queda ' + clase] += 1
                        print('   queda', clase, (n, m, H, C, V, V3), 'D', D, flush=True)
                    else:
                        est['cubierto ' + clase] += 1
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
