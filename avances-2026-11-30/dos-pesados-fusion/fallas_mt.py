"""Junta las parejas (v1, v2) del catalogo m <= 10 donde falla MT con L_0 = v1 v2.
Usa el mismo criterio que ../dos-pesados/recuento.py (tablero_dos + corre).
Guarda las 661 fallas y una muestra de 2000 parejas que funcionan en fallas_mt.json."""
import os, sys, json, pickle, random, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'dos-pesados')))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'punto-arriba')))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', '..', 'avances-2026-11-29', 'algoritmo-t')))
from dos_pesados import tablero_dos, corre
from tablero_arriba import todas_las_rectas

BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))

if __name__ == '__main__':
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    fallas, buenas = [], []
    for m in range(4, 11):
        for ig, big in enumerate(c10[m]):
            L = todas_las_rectas(m, big)
            for v1, v2 in itertools.combinations(range(m), 2):
                k, u0, holes, nu, L0 = tablero_dos(m, L, v1, v2)
                if k < 1 or len(L0) == m:
                    continue
                ok, razon = corre(k, u0, holes, nu)
                reg = [m, ig, v1, v2, len(L0)]
                (buenas if ok else fallas).append(reg)
        print('m', m, 'fallas acumuladas', len(fallas), 'buenas acumuladas', len(buenas), flush=True)
    rng = random.Random(20261130)
    muestra = rng.sample(buenas, 2000)
    json.dump({'fallas': fallas, 'muestra_buenas': muestra}, open(os.path.join(AQUI, 'fallas_mt.json'), 'w'))
    print('TOTAL fallas', len(fallas), '| con |M| = 2:', sum(1 for r in fallas if r[4] == 2),
          '| con |M| >= 3:', sum(1 for r in fallas if r[4] >= 3), '| buenas', len(buenas))
