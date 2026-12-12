# Ideales 3D de las §6 y §7 de MEZCLA.md, con código propio.
# Uso:
#   python3 ideales.py seis MS        las siete configuraciones realizables de la §6
#   python3 ideales.py siete MS       configuraciones de la §7 (m = 2)
import sys
import re
import glob
import os
import random
from nucleo import (espacio, revisar, lema5, controlar_GQ, GT0_para, controlar_3d, texto, PARES,
                    unidad)
from rejillas import unica
from m2 import construccion
from realiza import realizar

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos')


def configuraciones_seis():
    out = []
    for f in sorted(glob.glob(os.path.join(RAIZ, 'mezcla_mapa_*.log'))):
        for linea in open(f, encoding='utf-8'):
            mt = re.match(r'VECTOR (\([^)]*\)) relajada sat realizable sat (\[\[.*\]\]) unidades', linea.strip())
            if mt:
                v = tuple(int(x) for x in mt.group(1)[1:-1].split(','))
                out.append((v, eval(mt.group(2))))
    return out


def controlar_conf(v, lineas, d, pares, rng=None, etiqueta=''):
    n, m = v[0], v[1]
    datos, err = espacio(n, m, lineas)
    if err:
        return 'espacio: ' + err
    if datos['vector'] != v or not datos['mixtas_ok']:
        return 'vector %s distinto de %s' % (datos['vector'], v)
    if not datos['pavimento'] or not datos['rango_Q']:
        return 'Q no es pavimento de rango tres'
    errg, S, K, P = revisar(d, r3p=True)
    if errg or P:
        return 'cuadrícula: %s' % (errg,)
    L3 = datos['L3']
    G = lema5(n, L3, S, rng)
    cols = list(range(n - 2))
    r = 'faltan puntos' if G is None else controlar_GQ(n, L3, G, S, K)
    if r:
        return 'G_Q^0: ' + r
    if m >= 3 and not datos['rango_T']:
        return 'T sin rango tres'
    GT = GT0_para(m, datos['lineas_T'])
    if GT is None:
        return 'no hallé G_T^0'
    res = []
    for (w, a) in pares:
        e, tam = controlar_3d(n, m, lineas, w, a, d, G, GT)
        if e:
            return 'ideal 3D con %s: %s' % ((w, a), e)
        res.append(tam)
    return 'correcto con %d pares (w, a); L3 = %d; S = %s; K = %s; G_T^0 con %d puntos; %d a %d puntos' % (
        len(pares), L3, sorted(S), sorted(K), len(GT), min(res), max(res))


def seis(ms):
    confs = configuraciones_seis()
    print('configuraciones realizables leídas de los registros del mapa:', len(confs))
    for v, lineas in confs:
        e, d = unica(v, 'relajada', ms)
        if e != 'sat':
            print(v, 'sin cuadrícula relajada:', e)
            continue
        print(v, controlar_conf(v, lineas, d, PARES))
        print('   ' + texto(d).replace('\n', '\n   '))
        # una segunda vez con elecciones al azar en el Lema 5
        print('   Lema 5 al azar:', controlar_conf(v, lineas, d, PARES[:4], random.Random(7)))


def ag_mas_dos(diagonales):
    """Q = rejilla 3x3 (0..8) más los puntos 9 y 10; T = {11, 12}."""
    filas = [[3 * x, 3 * x + 1, 3 * x + 2, 11] for x in range(3)]
    cols = [[y, 3 + y, 6 + y, 12] for y in range(3)]
    lineas = filas + cols + [[9, 10, 11, 12]]
    if diagonales:
        for c in range(3):
            lineas.append(sorted(3 * t + (c + t) % 3 for t in range(3)))
            lineas.append(sorted(3 * t + (c + 2 * t) % 3 for t in range(3)))
    return lineas


def siete(ms):
    confs = []
    confs.append(((8, 2, 1, 1, 4, 0), [[0, 1, 2, 8], [3, 4, 8, 9], [2, 5, 9], [0, 6, 9], [1, 7, 9], [5, 6, 8]], 'la de la §4'))
    confs.append(((11, 2, 6, 1, 0, 0), ag_mas_dos(False), 'rejilla 3x3, L3 = 6'))
    confs.append(((11, 2, 6, 1, 0, 0), ag_mas_dos(True), 'AG(2,3) entero, L3 = 12'))
    for v in [(9, 2, 1, 1, 4, 0), (9, 2, 2, 1, 3, 0), (10, 2, 3, 1, 3, 0), (10, 2, 2, 1, 5, 0),
              (11, 2, 4, 1, 3, 0), (12, 2, 5, 1, 2, 0), (12, 2, 6, 1, 3, 0), (13, 2, 7, 1, 2, 0),
              (14, 2, 8, 1, 0, 0)]:
        e, lineas = realizar(v, ms)
        if e == 'sat':
            confs.append((v, lineas, 'realización propia con z3'))
        else:
            print(v, 'realización propia:', e)
    for v, lineas, nota in confs:
        n, H3, H = v[0], v[2], v[4]
        d, S, K, prob = construccion(n, H3, H)
        if prob:
            print(v, nota, 'construcción:', prob)
            continue
        print(v, nota, ':', controlar_conf(v, lineas, d, PARES))


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'seis':
        seis(int(sys.argv[2]))
    elif modo == 'siete':
        siete(int(sys.argv[2]))
