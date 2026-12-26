"""Catalogo completo m <= 10: certificado por terna {v1, v2, v3}.

Para cada terna busca el mejor certificado (menor umbral) entre los disenos PC (MT3, MTA, MA3, P1, M0, TA3)
y F2. Primero con cadenas de D; si no hay umbral 1, repite con busqueda exacta (PLE).
Umbral 1 = todo peso (Teoremas PC y F2). Umbral t = todo peso con a_w >= t (w: primer pesado de la cola).
Salida: conteos por (m, diseno, umbral, metodo) y la lista de ternas sin umbral 1 (cubre_catalogo_resto.json).
Uso: python3 cubre_catalogo.py [m_min m_max] [procesos]"""
import os, sys, json, pickle, itertools, time
from collections import Counter
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE      # noqa: E402
from disenos import mejor_certificado             # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))


def trabajo(args):
    m, ig = args
    G = Geo(m, todas_las_rectas(m, C10[m][ig]))
    cnt, resto = Counter(), []
    for H in itertools.combinations(range(m), 3):
        H = list(H)
        c = mejor_certificado(G, H)
        if c is None or c['umbral'] > 1:
            c2 = mejor_certificado(G, H, ple=True)
            if c2 is not None and (c is None or c2['umbral'] < c['umbral']):
                c = c2
        if c is None:
            cnt[(m, 'ninguno', 0, '-')] += 1
            resto.append([m, ig, H, None, None])
        else:
            cnt[(m, c['diseno'], c['umbral'], c['metodo'])] += 1
            if c['umbral'] > 1:
                resto.append([m, ig, H, c['diseno'], c['umbral']])
    return cnt, resto


if __name__ == '__main__':
    m0, m1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (4, 10)
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    tareas = [(m, ig) for m in range(m0, m1 + 1) for ig in range(len(C10[m]))]
    t0 = time.time()
    tot, resto = Counter(), []
    with Pool(nproc) as pool:
        for i, (cnt, r) in enumerate(pool.imap_unordered(trabajo, tareas, chunksize=4)):
            tot.update(cnt)
            resto += r
            if (i + 1) % 500 == 0:
                print('  espacios %d de %d, %.0fs' % (i + 1, len(tareas), time.time() - t0), flush=True)
    for m in range(m0, m1 + 1):
        filas = sorted((k, v) for k, v in tot.items() if k[0] == m)
        total = sum(v for k, v in filas)
        uno = sum(v for k, v in filas if k[2] == 1)
        print('m = %d: ternas %d | umbral 1: %d | umbral >= 2: %d | sin certificado: %d'
              % (m, total, uno, sum(v for k, v in filas if k[2] >= 2), sum(v for k, v in filas if k[1] == 'ninguno')))
        for k, v in filas:
            print('    %-8s umbral %d  %-5s %d' % (k[1], k[2], k[3], v))
    resto.sort()
    json.dump(resto, open(os.path.join(AQUI, 'cubre_catalogo_resto_%d_%d.json' % (m0, m1)), 'w'))
    print('ternas sin umbral 1:', len(resto), '| tiempo %.0fs' % (time.time() - t0))
