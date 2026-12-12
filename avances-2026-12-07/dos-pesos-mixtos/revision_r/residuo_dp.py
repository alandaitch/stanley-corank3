# Hipótesis R y residuo solo con el modelo por punto de lib_seg (programación dinámica).
# Sirve cuando barrido.factible es lento. En todos los rangos de cobertura.py los dos
# modelos coincidieron candidato por candidato.
# Uso: python3 residuo_dp.py n MMIN MMAX. Escribe residuo_dp_n<n>_m<MMIN>-<MMAX>.jsonl.
import sys
import json
import time
from collections import Counter
import lib_r as L


def clase_residuo(n, m, H, C, V, V3):
    # misma clase que cobertura.py
    D = L.holgura(n, m, H, C, V, V3)
    if D <= 1:
        return 'delta<=1'
    if L.saturado(n, m, C):
        return 'saturado'
    return 'otros'


n, m0, m1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
salida = open('residuo_dp_n%d_m%d-%d.jsonl' % (n, m0, m1), 'w')
TOT = Counter()
t0 = time.time()
for m in range(m0, m1 + 1):
    cnt = Counter()
    for C in range(1, n * m // 4 + 1):
        for V3 in range(1, (n * m - 4 * C) // 3 + 1):
            for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                    if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                        continue
                    cnt['vectores'] += 1
                    adm = L.admitidas(n, m, H, C, V, V3)
                    if adm:
                        cnt['hipotesis_R'] += 1
                        cnt['F_admitidas'] += len(adm)
                        continue
                    cl = clase_residuo(n, m, H, C, V, V3)
                    cnt['residuo'] += 1
                    cnt['residuo_' + cl] += 1
                    salida.write(json.dumps(dict(v=[n, m, H, C, V, V3], delta=L.holgura(n, m, H, C, V, V3),
                                                 clase=cl, sat=L.saturado(n, m, C))) + '\n')
    salida.flush()
    TOT.update(cnt)
    print('n', n, 'm', m, dict(cnt), 'vias {} e {}', 'modelo: solo lib_seg', round(time.time() - t0, 1), flush=True)
print('TOTAL n', n, 'm', m0, '-', m1, dict(TOT), flush=True)
