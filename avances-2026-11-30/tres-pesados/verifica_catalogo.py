"""Verificador completo del multicomplejo (ideal de orden, pureza, Hilbert contra hvec) sobre el catalogo.

Modo 'todas' (m <= 8): todas las ternas, doce vectores de pesos.
Modo 'muestra' (m = 9, 10): ternas al azar (semilla fija), doce vectores de pesos.
Para cada terna usa el mejor certificado (cubre_catalogo.py). Pesos bajo el umbral: no se verifican
(con a_w = 1 la terna tiene a lo sumo dos pesados: Corolario C4 de ../dos-pesados-fusion).
Uso: python3 verifica_catalogo.py todas 4 8 | python3 verifica_catalogo.py muestra 9 3000 | ... muestra 10 5000"""
import os, sys, pickle, itertools, random, time
from collections import Counter
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE      # noqa: E402
from disenos import mejor_certificado, verificar_cert   # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
PESOS = [(1, 1, 1), (2, 2, 2), (2, 3, 5), (5, 3, 2), (1, 1, 7), (7, 1, 1), (1, 7, 1),
         (9, 2, 1), (13, 1, 4), (4, 13, 1), (2, 11, 23), (30, 1, 2)]


def trabajo(args):
    m, ig, H = args
    G = Geo(m, todas_las_rectas(m, C10[m][ig]))
    c = mejor_certificado(G, H)
    if c is None or c['umbral'] > 1:
        c2 = mejor_certificado(G, H, ple=True)
        if c2 is not None and (c is None or c2['umbral'] < c['umbral']):
            c = c2
    cnt, fallas = Counter(), []
    if c is None:
        cnt['sin certificado'] += 1
        return cnt, fallas
    cnt[('diseno', c['diseno'])] += 1
    for p in PESOS:
        r = verificar_cert(G, H, c, p)
        cnt[r] += 1
        if r not in ('ok', 'bajo umbral'):
            fallas.append((m, ig, H, c['diseno'], p, r))
    return cnt, fallas


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'todas':
        m0, m1 = int(sys.argv[2]), int(sys.argv[3])
        tareas = [(m, ig, list(H)) for m in range(m0, m1 + 1) for ig in range(len(C10[m]))
                  for H in itertools.combinations(range(m), 3)]
    else:
        m, N = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(20261130 + m)
        tareas = []
        for _ in range(N):
            ig = rng.randrange(len(C10[m]))
            tareas.append((m, ig, sorted(rng.sample(range(m), 3))))
    t0 = time.time()
    tot, fallas = Counter(), []
    with Pool(8) as pool:
        for cnt, f in pool.imap_unordered(trabajo, tareas, chunksize=8):
            tot.update(cnt)
            fallas += f
    print('modo', ' '.join(sys.argv[1:]), '| ternas', len(tareas), '| pesos por terna', len(PESOS))
    for k in sorted(tot, key=str):
        print('   ', k, tot[k])
    print('pilas verificadas ok:', tot['ok'], '| fallas del verificador:', len(fallas), '| tiempo %.0fs' % (time.time() - t0))
    for f in fallas[:30]:
        print('FALLA', f)
