"""Teorema R′ (TEOREMA_R_PRIMA.md): n impar, m impar, empaque justo.

Uso:
  python3 r_prima.py lema_s NS MMIN MMAX    todo vector con holgura >= 0 y alguna F de la hipótesis R′:
                                             construye con cada F, verifica y mide la salida de los pares
  python3 r_prima.py residuo NS MMIN MMAX   vectores del modelo por punto sin hipótesis R: ¿cumplen R′?
NS es una lista de n impares >= 5 separados por comas. Solo recorre m impar.
La construcción sigue el Teorema P+ sin cambios. Mide los pares G y las movidas tras el Paso 2 (Lema S′: no hay).
"""
import sys
import collections
import reduccion_r as R  # importa ds_alineada, que fija las rutas
import p_mas as PM
import par_constructivo as PC
from ds_prima import construir2
from ds_alineada import verificar
from barrido import factible


def resolver_S(n, m, perfil):
    """Teorema P+ sin cambios. Mide lo que el Lema S′ dice que no pasa."""
    V3 = sum(q[3] for q in perfil)
    est, total = PM.armar(m, perfil)
    inf2 = PM.estado_info(m, est)
    pares_G = sum(1 for x in inf2 if x['tipo'] == 'G')
    x_max = max([x['x'] for x in inf2] + [0])
    est3 = PM.normalizar(m, est)
    movidas = tuple(est3) != tuple(est)
    inf = PM.estado_info(m, est3)
    orden = PM.ordenar(inf)
    sol = PM.quitar(n, m, est3, inf, orden, V3)
    smax = max([x['out'] for x in inf] + [0])
    return sol, smax, pares_G, movidas, x_max


def acc_F(c, v, z):
    return R.acc_F(c, v, z)


def candidatas(n, m, H, C, V, V3, cota=1):
    """F de la hipótesis R′: T <= N, (E) con igualdad, acc(F) >= min(cota, T). El Teorema R′ usa cota 1."""
    N, D = n - 1, n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    fs = []
    for c in range(0, min(V3, m // 3) + 1):
        T = V3 - c
        if T > N:
            continue
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            z = m - 3 * c - 2 * v
            if D - z == max(0, N - T - 2 * H) and acc_F(c, v, z) >= min(cota, T):
                fs.append((c, v, z))
    return fs


def construir_S(n, m, H, C, V, V3, F):
    c, v, z = F
    N = n - 1
    Vr, T = V - v, V3 - c
    cajas = R.empacar(N, m, 2 * H, 2 * C + Vr, T)
    assert cajas is not None, 'empaque'
    if H + Vr >= 1:
        sol, smax, pares_G, movidas, x_max = resolver_S(N, m, R.perfil_P_mas(cajas, 2 * C, Vr))
        rama = 'P+'
    elif T >= 1:
        sol = PC.resolver_perfil(N, m, R.perfil_P(cajas, 2 * C))
        assert sol is not None, 'Teorema P'
        smax = max(sol['ct'][j] + sol['ga'][j] for j in range(1, N, 2))
        rama, pares_G, movidas, x_max = 'P', 0, False, None
    else:
        sol = R.solo_cuadrados(N, m, cajas, 2 * C)
        smax, rama, pares_G, movidas, x_max = 0, 'solo S', 0, False, None
    s = dict(sol)
    for key in ('ct', 'ga', 'c', 'v', 'z'):
        s[key] = list(sol[key])
    s['n'] = n
    s['ct'].append(c); s['ga'].append(0); s['c'].append(c); s['v'].append(v); s['z'].append(z)
    s['es'] = s['ew'] = s['gl'] = 0
    ult = s['ct'][N - 1] + s['ga'][N - 1]
    verificar(construir2(s), n, m, H, C, V, V3, s)
    return rama, smax, ult, pares_G, movidas, x_max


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
        p = n // 2
        for m in range(m0, m1 + 1):
            if m % 2 == 0:
                continue
            mu = m // 2
            est = collections.Counter()
            for H, C, V, V3, D in vectores(n, m):
                if modo == 'residuo':
                    if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
                        continue
                    if not factible(n, m, H, C, V, V3):
                        continue
                    est['residuo de R'] += 1
                fs = candidatas(n, m, H, C, V, V3)
                if not fs:
                    if modo == 'residuo':
                        sat = C >= p * mu - 1
                        clase = 'saturado' if sat else ('holgura <= 1' if D <= 1 else 'OTRO')
                        est['queda ' + clase] += 1
                        print('   queda', clase, (n, m, H, C, V, V3), 'D', D, flush=True)
                    continue
                est['con R′'] += 1
                for F in fs:
                    try:
                        rama, smax, ult, pares_G, movidas, x_max = construir_S(n, m, H, C, V, V3, F)
                        est['F construida ' + rama] += 1
                        est['salida máx %d' % smax] += 1
                        if pares_G:
                            est['con par G tras el Paso 2'] += 1
                        if movidas:
                            est['con movidas tras el Paso 2'] += 1
                        if x_max is not None and x_max > 3:
                            est['con x > 3 tras el Paso 2'] += 1
                        if smax > 1:
                            print('SALIDA > 1', (n, m, H, C, V, V3), F, rama, smax, flush=True)
                    except Exception as e:
                        est['FALLA'] += 1
                        print('FALLA', (n, m, H, C, V, V3), F, repr(e)[:100], flush=True)
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
