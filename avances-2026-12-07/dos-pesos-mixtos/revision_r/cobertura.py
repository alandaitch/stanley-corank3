# Cobertura de la hipótesis R sobre el modelo por punto (barrido.factible).
# Uso: python3 cobertura.py n MMIN MMAX [construir|residuo]
#   construir: para cada vector con hipótesis R y cada F admitida construye la solución
#              (P o P+ para los pares, F como columna n - 1) dos veces: con elecciones
#              canónicas y con elecciones al azar. Verifica cada cuadrícula con tres
#              verificadores para todo w >= a.
#   residuo:   solo la hipótesis y el residuo.
# Escribe el residuo en residuo_n<n>_m<MMIN>-<MMAX>.jsonl.
import sys
import json
import random
import time
from collections import Counter
import lib_r as L


def clase_residuo(n, m, H, C, V, V3):
    D = L.holgura(n, m, H, C, V, V3)
    if D <= 1:
        return 'delta<=1'
    if L.saturado(n, m, C):
        return 'saturado'
    return 'otros'


def main():
    n, m0, m1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    modo = sys.argv[4] if len(sys.argv) > 4 else 'construir'
    salida = open('residuo_n%d_m%d-%d.jsonl' % (n, m0, m1), 'w')
    TOT = Counter()
    t0 = time.time()
    for m in range(m0, m1 + 1):
        cnt = Counter()
        vias = Counter()
        e_peor = Counter()
        desacuerdo = []
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, (n * m - 4 * C) // 3 + 1):
                for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                        f = L.factible(n, m, H, C, V, V3)
                        g = L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3)
                        if bool(f) != bool(g):
                            desacuerdo.append((n, m, H, C, V, V3, f, g))
                        if not f:
                            continue
                        cnt['vectores'] += 1
                        D = L.holgura(n, m, H, C, V, V3)
                        adm = L.admitidas(n, m, H, C, V, V3)
                        if adm:
                            cnt['hipotesis_R'] += 1
                            cnt['F_admitidas'] += len(adm)
                            if modo == 'construir':
                                rng = random.Random(hash((n, m, H, C, V, V3)) & 0xffffffff)
                                for F in adm:
                                    for r in (None, rng):
                                        dat = L.control_completo(n, m, H, C, V, V3, F, r)
                                        cnt['construcciones'] += 1
                                        vias[dat['via']] += 1
                                        T = V3 - F[0]
                                        if dat['e'] == min(m // 3, T) and dat['e'] > 0:
                                            e_peor['e=min'] += 1
                                        elif dat['e'] > 0:
                                            e_peor['0<e<min'] += 1
                                        else:
                                            e_peor['e=0'] += 1
                            continue
                        cl = clase_residuo(n, m, H, C, V, V3)
                        cnt['residuo'] += 1
                        cnt['residuo_' + cl] += 1
                        if L.saturado(n, m, C):
                            cnt['residuo_saturado_total'] += 1
                        if cl == 'otros':
                            if m % 2 == 1 and H == 0:
                                cnt['otros_m_impar_H0'] += 1
                        salida.write(json.dumps(dict(v=[n, m, H, C, V, V3], delta=D, clase=cl,
                                                     sat=L.saturado(n, m, C))) + '\n')
        salida.flush()
        TOT.update(cnt)
        print('n', n, 'm', m, dict(cnt), 'vias', dict(vias), 'e', dict(e_peor),
              'desacuerdos_modelo', len(desacuerdo), round(time.time() - t0, 1), flush=True)
        for x in desacuerdo[:5]:
            print('   DESACUERDO', x, flush=True)
    print('TOTAL n', n, 'm', m0, '-', m1, dict(TOT), flush=True)


if __name__ == '__main__':
    main()
