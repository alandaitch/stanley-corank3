"""Cruce con el código original: mezcla.controlar_configuracion, sin cambios, en las configuraciones
con T uniforme. La cuadrícula viene de cuadricula_pb.relajado_q (mezcla.relajado_q es más lento).

Uso: nice -n 10 python3 -B cruce.py configs.json
"""
import json
import sys
import time
import control_ideales as ci

mz, cpb = ci.mz, ci.cpb
confs = json.load(open(sys.argv[1]))
hechos = 0
for k, c in enumerate(confs):
    n, m = c['n'], c['m']
    rectas, tipos, v, L3, lQ, lT, largos = ci.analizar(n, m, c['mixtas'])
    if largos:
        continue
    t0 = time.time()

    def construccion(v):
        r, filas = cpb.relajado_q(*v)
        assert r == 'sat'
        S, K = ci.datos_grilla(v[0], v[1], filas)
        return filas, S, K
    w = mz.controlar_configuracion(n, m, c['mixtas'], construccion=construccion)[0]
    assert w == v
    hechos += 1
    print(f'{k} {v}: mezcla.controlar_configuracion aprobó con {len(mz.PARES_PESOS)} pares ({time.time() - t0:.1f} s)', flush=True)
print(f'cruce: {hechos} configuraciones con T uniforme, todas aprobadas', flush=True)
