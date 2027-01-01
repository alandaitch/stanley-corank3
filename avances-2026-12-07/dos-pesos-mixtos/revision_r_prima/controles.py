"""Controles negativos de la revisión del Teorema R′ (tarea 5).

Modos:
  a N mmin mmax   La regla del Lema S fuera de sus hipótesis. Perfiles con x + delta <= 1
                  por caja y m PAR (allí la paridad no excluye G, S ni P). Compara la regla
                  'no_dador' (Lema S) con 'dador' (j entre los dadores) y 'primero' (p_mas).
                  Verifica cada solución de N columnas celda por celda.
  b n mmin mmax   Empaque con celdas de sobra: (E) estricta, T <= N. Empaque de la prueba
                  del Lema E, P+ con la regla del Lema S. Mide la salida de la última R y
                  prueba la regla de enfrentamiento contra F con acc(F) = min(2, T).
  c n mmin mmax   F0 = (0, 0, m), con acc = 0, en los vectores donde F0 da un empaque justo.
"""
import sys
import time
import itertools
from collections import Counter
from rp_lib import (resolver_pmas, resolver_N, completar, construir2, verificar, verificar_todo,
                    salida_col, enfrenta_ultima, acc_F, columnas, holgura, vectores, es_justo,
                    empaque_justo, Falla, chequear)


# ---------------------------------------------------------------------------
# (a) m par, x + delta <= 1
# ---------------------------------------------------------------------------

def cajas_par(m):
    out = []
    for x in (0, 1):
        for delta in (0, 1):
            if x + delta > 1:
                continue
            for h in range(0, m - 3 * x - delta + 1):
                r = m - 3 * x - delta - h
                if r < 0 or r % 2:
                    continue
                for k in range(0, r // 2 + 1):
                    out.append((k, h, r // 2 - k, x))
    return out


def modo_a(N, m0, m1):
    for m in range(m0, m1 + 1):
        if m % 2:
            continue
        t0 = time.time()
        c = Counter()
        ej = {}
        tipos = cajas_par(m)
        for comb in itertools.combinations_with_replacement(tipos, N):
            K = sum(q[0] for q in comb)
            Hs = sum(q[1] for q in comb)
            Vp = sum(q[2] for q in comb)
            if K % 2 or Hs % 2 or Hs + Vp == 0:
                continue
            perfil = list(comb)
            H, C, V3 = Hs // 2, K // 2, sum(q[3] for q in comb)
            c['perfiles'] += 1
            res = {}
            for regla in ('no_dador', 'dador', 'primero'):
                reg = {}
                try:
                    sol, d = resolver_pmas(N, m, perfil, regla, reg)
                    P = construir2(sol)
                    verificar(P, N, m, H, C, Vp, V3, sol)
                except (Falla, AssertionError) as e:
                    c['falla_' + regla] += 1
                    ej.setdefault('falla_' + regla, (perfil, repr(e)[:200]))
                    continue
                res[regla] = (d, reg)
                c['sal_antes_%s_%d' % (regla, d['sal_antes'])] += 1
                if reg.get('paso5'):
                    c['paso5_' + regla] += 1
                if reg.get('j_dador'):
                    c['j_dador_' + regla] += 1
                    ej.setdefault('j_dador_' + regla + '_sal%d' % d['sal_antes'], (perfil, d['sal_antes'], reg))
                if reg.get('M1'):
                    c['M1'] += 1
            if 'dador' in res and 'no_dador' in res:
                a, b = res['dador'][0]['sal_antes'], res['no_dador'][0]['sal_antes']
                if a > b:
                    c['dador_peor'] += 1
                    ej.setdefault('dador_peor_%d_%d' % (a, b), (perfil, res['dador'][1], res['no_dador'][1]))
        print('a N', N, 'm', m, dict(sorted(c.items())), '| %.0f s' % (time.time() - t0), flush=True)
        for k, v in sorted(ej.items()):
            print('    ejemplo', k, v, flush=True)


# ---------------------------------------------------------------------------
# (b) empaque con celdas de sobra
# ---------------------------------------------------------------------------

def empaque_E(N, m, H, C, Vp, T, W):
    """Empaque de la prueba del Lema E con T <= N y m impar, sin pedir igualdad.
    Elecciones canónicas: los doses llenan las cajas en orden."""
    O = N - T
    chequear(m % 2 == 1 and 0 <= T <= N and W >= max(0, O - 2 * H), 'empaque E: datos')
    x = [1] * T + [0] * O
    h = [0] * N
    unos1 = min(2 * H, O)
    for i in range(T, T + unos1):
        h[i] = 1
    parte_par = [m - 3 * x[i] - ((m - 3 * x[i]) % 2) for i in range(N)]
    dos = [0] * N
    resto = 2 * C + Vp
    for i in range(N):
        q = min(parte_par[i] // 2, resto)
        dos[i] = q
        resto -= q
    chequear(resto == 0, 'empaque E: doses')
    unos2 = 2 * H - unos1
    for i in range(N):
        libre = m - 3 * x[i] - h[i] - 2 * dos[i]
        q = min(libre, unos2)
        h[i] += q
        unos2 -= q
    chequear(unos2 == 0, 'empaque E: unos')
    k, v, rk = [0] * N, [0] * N, 2 * C
    for i in range(N):
        q = min(dos[i], rk)
        k[i], v[i] = q, dos[i] - q
        rk -= q
    return [(k[i], h[i], v[i], x[i]) for i in range(N)]


def modo_b(n, m0, m1):
    N = n - 1
    for m in range(m0, m1 + 1, 2):
        t0 = time.time()
        c = Counter()
        ej = {}
        for (H, C, V, V3) in vectores(n, m):
            D = holgura(n, m, H, C, V, V3)
            for F in columnas(m, V3, V):
                cF, vF, zF = F
                T = V3 - cF
                if T > N:
                    continue
                W = D - zF
                base = max(0, N - T - 2 * H)
                if W < base or W == base:
                    continue                      # (E) falla, o el empaque es justo
                sobra = W - base
                perfil = empaque_E(N, m, H, C, V - vF, T, W)
                try:
                    via, solN, d = resolver_N(N, m, perfil, 'no_dador', {})
                except (Falla, AssertionError) as e:
                    c['falla_pares'] += 1
                    continue
                sol = completar(solN, n, m, F)
                P = construir2(sol)
                e = salida_col(P[n - 2])
                chequear(e is not None, 'última R no contigua')
                clave = 'sobra%d' % min(sobra, 6)
                c[clave + '_ult%d' % e] += 1
                c['ult%d' % e] += 1
                a = acc_F(*F)
                if a == min(2, T):                # F cumple (F′) con igualdad
                    ok = enfrenta_ultima(P)
                    c['Fp_' + ('ok' if ok else 'falla')] += 1
                    if not ok:
                        c['Fp_falla_' + clave] += 1
                        ej.setdefault('falla_' + clave, ((n, m, H, C, V, V3), F, 'última R', e, 'acc', a, perfil))
                    else:
                        verificar_todo(sol, n, m, H, C, V, V3, independiente=True)
                if e >= 2:
                    ej.setdefault('ult%d_%s' % (e, clave), ((n, m, H, C, V, V3), F, perfil))
        print('b n', n, 'm', m, dict(sorted(c.items())), '| %.0f s' % (time.time() - t0), flush=True)
        for k, v in sorted(ej.items()):
            print('    ejemplo', k, v, flush=True)


# ---------------------------------------------------------------------------
# (c) F0 = (0, 0, m)
# ---------------------------------------------------------------------------

def modo_c(n, m0, m1):
    N = n - 1
    F0 = None
    for m in range(m0, m1 + 1, 2):
        t0 = time.time()
        F0 = (0, 0, m)
        c = Counter()
        ej = None
        for (H, C, V, V3) in vectores(n, m):
            D = holgura(n, m, H, C, V, V3)
            if not es_justo(n, m, H, V3, D, F0):
                continue
            T = V3
            perfil = empaque_justo(N, m, H, C, V, T, D - m)
            via, solN, d = resolver_N(N, m, perfil, 'no_dador', {})
            sol = completar(solN, n, m, F0)
            P = construir2(sol)
            e = salida_col(P[n - 2])
            ok = enfrenta_ultima(P)
            c['casos'] += 1
            c['ult%d_%s' % (e, 'ok' if ok else 'falla')] += 1
            if not ok and ej is None:
                ej = ((n, m, H, C, V, V3), F0, perfil)
            if ok:
                verificar_todo(sol, n, m, H, C, V, V3, independiente=True)
                c['verificadas'] += 1
            else:
                try:
                    verificar(P, n, m, H, C, V, V3, sol)
                    c['verificar_no_detecta'] += 1
                except AssertionError:
                    c['verificar_detecta'] += 1
        print('c n', n, 'm', m, dict(sorted(c.items())), '| %.0f s' % (time.time() - t0), flush=True)
        if ej:
            print('    ejemplo de falla', ej, flush=True)


# ---------------------------------------------------------------------------
# (a2) Teorema P+ con perfiles generales (fuera de las hipótesis del Lema S)
# ---------------------------------------------------------------------------

def modo_a2(N, m0, m1):
    """Perfiles de p_mas.perfiles (x máximo por punto) y todas sus bajadas de x en un punto."""
    import p_mas
    for m in range(m0, m1 + 1):
        t0 = time.time()
        c = Counter()
        ej = {}
        vistos = set()
        for base in p_mas.perfiles(N, m):
            variantes = [base]
            for i in range(N):
                for x in range(base[i][3]):
                    q = list(base)
                    q[i] = (q[i][0], q[i][1], q[i][2], x)
                    variantes.append(q)
            for perfil in variantes:
                clave = tuple(sorted(perfil))
                if clave in vistos:
                    continue
                vistos.add(clave)
                c['perfiles'] += 1
                res = {}
                for regla in ('no_dador', 'dador'):
                    reg = {}
                    try:
                        sol, d = resolver_pmas(N, m, perfil, regla, reg)
                    except (Falla, AssertionError) as e:
                        c['falla_' + regla] += 1
                        ej.setdefault('falla_' + regla, (perfil, repr(e)[:200]))
                        continue
                    res[regla] = (d, reg)
                    if reg.get('paso5'):
                        c['paso5_' + regla] += 1
                    if reg.get('j_dador'):
                        c['j_dador_' + regla] += 1
                        ej.setdefault('j_dador_' + regla, (perfil, d['sal_antes'], d['x2'], reg))
                if len(res) == 2:
                    a, b = res['dador'][0]['ult_antes'], res['no_dador'][0]['ult_antes']
                    if a != b:
                        c['ultima_difiere'] += 1
                        ej.setdefault('ultima_difiere_%d_%d' % (a, b), (perfil, res['dador'][1], res['no_dador'][1]))
        print('a2 N', N, 'm', m, dict(sorted(c.items())), '| %.0f s' % (time.time() - t0), flush=True)
        for k, v in sorted(ej.items()):
            print('    ejemplo', k, v, flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    a1, a2, a3 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    {'a': modo_a, 'a2': modo_a2, 'b': modo_b, 'c': modo_c}[modo](a1, a2, a3)
