"""Todos los perfiles de N cajas con la estructura del Lema J (tarea 4 y controles).

Una caja es (k, h, v, x, delta) con h + 2k + 2v + 3x + delta = m y m impar.
Clases:
  justo:  x + delta <= 1 y suma de delta = max(0, N - T - 2H). Son todos los perfiles
          de un empaque justo (la prueba del Lema E produce perfiles de esta forma).
  amplia: x + delta <= 1, sin pedir la igualdad. Solo usa la consecuencia del Lema J.
Para cada perfil con C >= 1 corre la vía de la prueba del Teorema R′ (P+ con la regla del
Lema S, P o solo cuadrados). Agrega F1 = (0, 2, m-4), con acc(F1) = 1, y verifica la
cuadrícula de n = N + 1 columnas celda por celda. Prueba además la regla de enfrentamiento
contra F2 = (1, 0, m-3), también con acc = 1, y contra F0 = (0, 0, m), con acc = 0.

Uso: python3 todos_perfiles.py clase N mmin mmax [contar]
"""
import sys
import time
import itertools
from collections import Counter
from rp_lib import (resolver_N, completar, verificar_todo, salida_col, enfrenta_ultima,
                    construir2, acc_F, Falla, chequear)


def cajas(m, clase):
    out = []
    for x in (0, 1):
        for delta in (0, 1):
            if x + delta > 1:
                continue
            for h in range(0, m - 3 * x - delta + 1):
                r = m - 3 * x - delta - h
                if r < 0 or r % 2:
                    continue
                if clase == 'justo' and x == 0 and delta == 1 and h > 0:
                    continue        # nunca está en un perfil justo
                for k in range(0, r // 2 + 1):
                    out.append((k, h, r // 2 - k, x, delta))
    return out


def perfiles(N, m, clase):
    tipos = cajas(m, clase)
    for comb in itertools.combinations_with_replacement(tipos, N):
        K = sum(q[0] for q in comb)
        Hs = sum(q[1] for q in comb)
        if K % 2 or Hs % 2 or K == 0:
            continue
        T = sum(q[3] for q in comb)
        D = sum(q[4] for q in comb)
        if clase == 'justo' and D != max(0, N - T - Hs):
            continue
        yield [(q[0], q[1], q[2], q[3]) for q in comb]


def main():
    clase, N, m0, m1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    contar = len(sys.argv) > 5 and sys.argv[5] == 'contar'
    n = N + 1
    for m in range(m0, m1 + 1, 2):
        t0 = time.time()
        if contar:
            print(clase, 'N', N, 'm', m, 'perfiles', sum(1 for _ in perfiles(N, m, clase)), flush=True)
            continue
        c = Counter()
        sal = Counter()
        ult = Counter()
        tipos2 = Counter()
        x2 = Counter()
        regs = Counter()
        fallas = []
        F1 = (0, 2, m - 4) if m >= 5 else None
        F2 = (1, 0, m - 3) if m >= 5 else None
        F0 = (0, 0, m)
        for perfil in perfiles(N, m, clase):
            H = sum(q[1] for q in perfil) // 2
            C = sum(q[0] for q in perfil) // 2
            Vp = sum(q[2] for q in perfil)
            T = sum(q[3] for q in perfil)
            reg = {}
            try:
                via, solN, d = resolver_N(N, m, perfil, 'no_dador', reg)
            except (Falla, AssertionError) as e:
                fallas.append((perfil, 'pares', repr(e)[:200]))
                continue
            c[via] += 1
            if via == 'P+':
                x2[d['x2']] += 1
                for t in d['tipos2']:
                    tipos2[t] += 1
            for key, val in reg.items():
                regs[key] = max(regs[key], val) if key in ('xj_max', 'subida_j_max') else regs[key] + val
            for F in (F1, F2, F0):
                if F is None:
                    continue
                cF, vF, zF = F
                sol = completar(solN, n, m, F)
                try:
                    if F == F1:
                        P = verificar_todo(sol, n, m, H, C, Vp + vF, T + cF, independiente=True)
                        c['verificadas'] += 1
                        e = salida_col(P[n - 2])
                        chequear(e is not None, 'última R no contigua')
                        ult[e] += 1
                        sal[max([salida_col(P[j]) or 0 for j in range(1, n - 1, 2)] + [0])] += 1
                    else:
                        P = construir2(sol)
                    ok = enfrenta_ultima(P)
                    if F == F0:
                        c['F0_ok' if ok else 'F0_falla'] += 1
                        if not ok and T >= 1:
                            c['F0_falla_T>=1'] += 1
                    elif not ok:
                        fallas.append((perfil, F, 'enfrentamiento'))
                except (Falla, AssertionError) as e:
                    fallas.append((perfil, F, repr(e)[:200]))
        print(clase, 'N', N, 'n', n, 'm', m, 'perfiles P+/P/solo', c['P+'], c['P'], c['solo'],
              '| verificadas con F1', c['verificadas'], '| salida máx. final', dict(sorted(sal.items())),
              '| última R', dict(sorted(ult.items())), '| fallas', len(fallas),
              '| F0 falla', c['F0_falla'], 'de', c['F0_falla'] + c['F0_ok'], '| %.0f s' % (time.time() - t0), flush=True)
        print('    x máx. tras el Paso 2', dict(sorted(x2.items())), '| tipos tras el Paso 2', dict(sorted(tipos2.items())),
              '| registro', dict(sorted(regs.items())), flush=True)
        for f in fallas[:10]:
            print('    FALLA', f, flush=True)


if __name__ == '__main__':
    main()
