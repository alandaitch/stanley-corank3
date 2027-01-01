"""Ternas sin umbral 1 en cubre_catalogo.py: busqueda de pila real anidada para todo peso (diseno R).

Para cada terna del resto: pila_real con region a >= 1. Pasada 1: parametros por defecto.
Pasada 2: 200 ordenes del primer piso, 400 ordenes por piso, un millon de nodos. Si la halla, corre el verificador completo con
doce vectores de pesos. Las ternas que quedan sin R se listan en cubre_resto_sin_R.json.
Uso: python3 cubre_resto.py cubre_catalogo_resto_4_8.json cubre_catalogo_resto_9_10.json"""
import os, sys, json, pickle, time
from collections import Counter
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
from pila_real import pila_real, capas_pila_real    # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
PESOS = [(1, 1, 1), (2, 2, 2), (2, 3, 5), (5, 3, 2), (1, 1, 7), (7, 1, 1), (1, 7, 1),
         (9, 2, 1), (13, 1, 4), (4, 13, 1), (2, 11, 23), (30, 1, 2)]


def trabajo(caso):
    m, ig, H, dis, umb = caso
    G = Geo(m, todas_las_rectas(m, C10[m][ig]))
    r = pila_real(G, H)
    pasada = 1
    if r is None:
        r = pila_real(G, H, limite=10 ** 6, primeros=200, lim_ordenes=400)
        pasada = 2
    if r is None:
        return caso, None, Counter()
    L0, pisos = r
    cnt = Counter()
    for p in PESOS:
        a = [1] * m
        for h, x in zip(H, p):
            a[h] = x
        capas = capas_pila_real(pisos, a)
        ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(m, G.L, a), sum(a)) == 'ok'
        cnt['ok' if ok else 'FALLA'] += 1
    cnt[('pasada', pasada)] += 1
    return caso, (L0, [q for q, _ in pisos]), cnt


if __name__ == '__main__':
    casos = []
    for f in sys.argv[1:]:
        casos += json.load(open(os.path.join(AQUI, f)))
    t0 = time.time()
    tot, sin, ejemplos = Counter(), [], []
    with Pool(8) as pool:
        for caso, r, cnt in pool.imap_unordered(trabajo, casos, chunksize=4):
            m, ig, H, dis, umb = caso
            clase = 'sin certificado' if dis is None else 'umbral %d' % umb
            tot[(m, clase, 'R hallada' if r else 'sin R')] += 1
            tot.update(cnt)
            if r is None:
                sin.append(caso)
            elif len(ejemplos) < 5:
                ejemplos.append((caso, r))
    for k in sorted(tot, key=str):
        print(k, tot[k])
    print('ternas del resto:', len(casos), '| sin pila R:', len(sin), '| tiempo %.0fs' % (time.time() - t0))
    for e in ejemplos:
        print('ejemplo', e)
    json.dump(sorted(sin), open(os.path.join(AQUI, 'cubre_resto_sin_R.json'), 'w'))
