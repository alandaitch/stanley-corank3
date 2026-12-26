"""Barrido de la hipótesis R′ (tareas 3 y 4 de la revisión).

Para cada vector con m impar, C >= 1, V3 >= 1 y holgura >= 0, busca toda F de la hipótesis R′
(cota 2, la de la nota). Con cada F arma la solución de la prueba del Teorema R′:
empaque justo propio, P+ con la regla del Lema S (o P, o solo cuadrados), F al final.
Verifica cada cuadrícula celda por celda con ds_alineada.verificar y con lib_seg.

Mide:
- la salida máxima de los pares sin G antes de la quita (P+);
- la salida máxima de las R en la solución final (todas las vías);
- la salida de la última R en la solución final.
Cuenta además las F que cumplen la hipótesis con cota 1 (acc(F) >= min(1, T)).

Uso: python3 barrido_rp.py n mmin mmax [azar]
  azar: cantidad de empaques al azar extra por F (por defecto 0).
"""
import sys
import time
import random
from collections import Counter
from rp_lib import (vectores, hip_Rp, construir_RP, Falla, holgura)


def main():
    n, m0, m1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    azar = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    rng = random.Random(20261209)
    tot = Counter()
    for m in range(m0, m1 + 1):
        if m % 2 == 0:
            continue
        t0 = time.time()
        c = Counter()
        sal_antes = Counter()
        sal_fin = Counter()
        ult_fin = Counter()
        regs = Counter()
        tipos2 = Counter()
        x2 = Counter()
        fallas = []
        for (H, C, V, V3) in vectores(n, m):
            Fs = hip_Rp(n, m, H, C, V, V3, cota=2)
            Fs1 = hip_Rp(n, m, H, C, V, V3, cota=1)
            if Fs1:
                c['vec_cota1'] += 1
                c['F_cota1'] += len(Fs1)
            if not Fs1:
                continue
            if Fs:
                c['vec'] += 1
            else:
                c['vec_solo_cota1'] += 1
            for F in Fs1:
                corridas = [None] + [rng for _ in range(azar)]
                for k, r in enumerate(corridas):
                    reg = {}
                    try:
                        via, P, d = construir_RP(n, m, H, C, V, V3, F, rng=r, regla='no_dador', reg=reg)
                    except (Falla, AssertionError) as e:
                        fallas.append(((n, m, H, C, V, V3), F, k, repr(e)[:300]))
                        continue
                    if k == 0:
                        if F in Fs:
                            c['F_' + via] += 1
                            if via == 'P+':
                                sal_antes[d['sal_antes']] += 1
                            else:
                                sal_antes[d['sal_fin']] += 1
                        else:
                            c['F_extra_cota1_' + via] += 1
                    else:
                        c['azar'] += 1
                    sal_fin[d['sal_fin']] += 1
                    ult_fin[d['ult_fin']] += 1
                    for key, val in reg.items():
                        if key in ('xj_max', 'subida_j_max'):
                            regs[key] = max(regs[key], val)
                        else:
                            regs[key] += val
                    if via == 'P+':
                        x2[d['x2']] += 1
                        for t in d['tipos2']:
                            tipos2[t] += 1
        tot.update(c)
        print('n', n, 'm', m, 'vectores R′', c['vec'], 'F P+', c['F_P+'], 'P', c['F_P'], 'solo', c['F_solo'],
              '| salida máx. (P+: antes de la quita; P y solo: final)', dict(sorted(sal_antes.items())),
              '| fallas', len(fallas), '| %.1f s' % (time.time() - t0), flush=True)
        print('    cota 1: vectores', c['vec_cota1'], 'F', c['F_cota1'], 'vectores nuevos', c['vec_solo_cota1'],
              'F nuevas P+/P/solo', c['F_extra_cota1_P+'], c['F_extra_cota1_P'], c['F_extra_cota1_solo'],
              '| construcciones al azar', c['azar'], flush=True)
        print('    salida máx. final', dict(sorted(sal_fin.items())), 'última R final', dict(sorted(ult_fin.items())),
              '| x máx. tras el Paso 2', dict(sorted(x2.items())), flush=True)
        print('    tipos tras el Paso 2', dict(sorted(tipos2.items())), '| registro', dict(sorted(regs.items())), flush=True)
        for f in fallas[:10]:
            print('    FALLA', f, flush=True)
    print('TOTAL n', n, dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main()
