"""Cobertura de cada diseno por separado en el catalogo m <= 10 (cadenas de D, umbral 1 = todo peso).

Para cada terna y cada diseno (MT3, MA3, M0 si colineal; MTA, P1, TA3, F2 si no) dice si el diseno solo
da un certificado de umbral 1. Ademas, en una muestra, si la pila real R sola certifica la terna.
Uso: python3 por_diseno.py [procesos]"""
import os, sys, pickle, itertools, random, time
from collections import Counter
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE            # noqa: E402
from disenos import certificados, colineales            # noqa: E402
from fusion import certificados_F2                      # noqa: E402
from pila_real import pila_real                         # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))


def uno(it):
    for c in it:
        if c['umbral'] == 1:
            return True
    return False


def trabajo(args):
    m, ig = args
    G = Geo(m, todas_las_rectas(m, C10[m][ig]))
    cnt = Counter()
    for H in itertools.combinations(range(m), 3):
        H = list(H)
        col = colineales(G, H) is not None
        tipo = 'colineal' if col else 'no colineal'
        cnt[(m, tipo, 'ternas')] += 1
        nombres = ('MT3', 'MA3', 'M0') if col else ('MTA', 'P1', 'TA3')
        alguno = False
        for nom in nombres:
            ok = uno(certificados(G, H, solo=(nom,)))
            cnt[(m, tipo, nom)] += ok
            alguno |= ok
        if not col:
            ok = uno(certificados_F2(G, H))
            cnt[(m, tipo, 'F2')] += ok
            alguno |= ok
        cnt[(m, tipo, 'PC o F2')] += alguno
    return cnt


def trabajo_R(args):
    m, ig, H = args
    G = Geo(m, todas_las_rectas(m, C10[m][ig]))
    r = pila_real(G, H)
    if r is None:
        r = pila_real(G, H, limite=10 ** 6, primeros=200, lim_ordenes=400)
    return m, r is not None


if __name__ == '__main__':
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    tareas = [(m, ig) for m in range(4, 11) for ig in range(len(C10[m]))]
    t0 = time.time()
    tot = Counter()
    with Pool(nproc) as pool:
        for cnt in pool.imap_unordered(trabajo, tareas, chunksize=4):
            tot.update(cnt)
    for m in range(4, 11):
        for tipo in ('colineal', 'no colineal'):
            n = tot[(m, tipo, 'ternas')]
            noms = ('MT3', 'MA3', 'M0') if tipo == 'colineal' else ('MTA', 'P1', 'TA3', 'F2')
            print('m = %2d %-12s ternas %6d | ' % (m, tipo, n)
                  + ' | '.join('%s %d' % (k, tot[(m, tipo, k)]) for k in noms + ('PC o F2',)))
    print('tiempo %.0fs' % (time.time() - t0), flush=True)
    rng = random.Random(3)
    muestra = []
    for m, N in ((8, 500), (9, 1000), (10, 3000)):
        for _ in range(N):
            ig = rng.randrange(len(C10[m]))
            muestra.append((m, ig, sorted(rng.sample(range(m), 3))))
    rc = Counter()
    with Pool(nproc) as pool:
        for m, ok in pool.imap_unordered(trabajo_R, muestra, chunksize=8):
            rc[(m, 'R halla pila' if ok else 'R no halla')] += 1
    print('pila real R sola, muestra al azar:', dict(sorted(rc.items())), '| tiempo %.0fs' % (time.time() - t0))
