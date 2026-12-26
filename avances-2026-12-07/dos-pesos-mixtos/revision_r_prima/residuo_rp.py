"""Residuo del Teorema R y la hipótesis R′ (tarea 6 de la revisión).

Recorre los vectores con C >= 1, V3 >= 1 y las cotas globales del modelo por punto.
El residuo son los vectores del modelo por punto sin hipótesis R (TEOREMA_R, §1).
El modelo por punto es barrido.factible (z3); lib_seg.modelo_por_punto_dp lo controla.
Para cada vector del residuo con m impar prueba la hipótesis R′ con cota 2 (la de la nota)
y con cota 1. Con cada F de R′ arma la solución del Teorema R′ y la verifica.
Clasifica lo que queda: holgura <= 1, saturado (C >= p*mu - 1) y otros.

Uso: python3 residuo_rp.py n mmin mmax [dp]
Con dp usa solo lib_seg.modelo_por_punto_dp, sin z3.
"""
import sys
import time
from collections import Counter
from rp_lib import hip_R, hip_Rp, holgura, construir_RP, Falla, lib_seg
sys.path.insert(0, lib_seg.__file__.rsplit('/', 2)[0] + '/busquedas_cuadrados')
from barrido import factible  # noqa: E402


def main():
    n, m0, m1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    solo_dp = len(sys.argv) > 4 and sys.argv[4] == 'dp'
    p = (n - 1) // 2
    tot = Counter()
    cacheO = {}
    for m in range(m0, m1 + 1):
        t0 = time.time()
        mu = (m - 1) // 2
        c = Counter()
        otros = []
        for (H, C, V, V3) in lib_seg.candidatos(n, m):
            c['candidatos'] += 1
            if hip_R(n, m, H, C, V, V3, cacheO):
                c['con_R'] += 1
                continue
            f2 = lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3)
            f1 = f2 if solo_dp else factible(n, m, H, C, V, V3)
            if f1 != f2:
                c['modelos_difieren'] += 1
                print('    MODELOS DIFIEREN', (n, m, H, C, V, V3), f1, f2, flush=True)
            if not f1:
                continue
            c['residuo'] += 1
            D = holgura(n, m, H, C, V, V3)
            if m % 2 == 0:
                c['residuo_m_par'] += 1
                continue
            c['residuo_m_impar'] += 1
            Fs2 = hip_Rp(n, m, H, C, V, V3, cota=2)
            Fs1 = hip_Rp(n, m, H, C, V, V3, cota=1)
            for F in Fs1:
                try:
                    construir_RP(n, m, H, C, V, V3, F)
                    c['construidas'] += 1
                except (Falla, AssertionError) as e:
                    c['fallas'] += 1
                    print('    FALLA', (n, m, H, C, V, V3), F, repr(e)[:200], flush=True)
            sat = C >= p * mu - 1
            clase = 'D<=1' if D <= 1 else ('sat' if sat else 'otro')
            if Fs2:
                c['Rp2'] += 1
                c['Rp2_' + clase] += 1
            elif Fs1:
                c['solo_Rp1'] += 1
                c['solo_Rp1_' + clase] += 1
            else:
                c['queda_' + clase] += 1
                if clase == 'otro':
                    otros.append((H, C, V, V3, D))
            # datos de la Proposición R′1 en la parte 3 (holgura >= 2, no saturado)
            if clase == 'otro':
                delta = 2 * (n * mu - 2 * C - V - V3)
                cc = delta + 1
                vv = (m - 3 * cc) // 2 if 3 * cc <= m else -1
                r1 = (delta >= 0 and cc <= V3 and 3 * cc <= m and 0 <= vv <= V and V3 - cc <= n - 1)
                c['otro_total'] += 1
                c['otro_H0'] += (H == 0)
                c['otro_delta0'] += (delta == 0)
                c['otro_V>=mu-1'] += (V >= mu - 1)
                c['otro_V3<=n'] += (V3 <= n)
                c['otro_R1'] += r1
                c['otro_F0mu1'] += ((0, mu, 1) in Fs1)
                if not r1:
                    print('    OTRO SIN R′1', (n, m, H, C, V, V3), 'D', D, 'delta', delta,
                          'R′ cota 2', Fs2, 'cota 1', Fs1, flush=True)
        tot.update(c)
        print('n', n, 'm', m, dict(sorted(c.items())), '| %.1f s' % (time.time() - t0), flush=True)
        for o in otros[:20]:
            print('    queda otro', o, flush=True)
    print('TOTAL n', n, dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main()
