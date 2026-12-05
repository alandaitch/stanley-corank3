"""Planos PG(2,q) completos (q primo chico): certificado para TODAS las ternas.

Para cada terna: mejor certificado PC o F2 (cadenas de D); si no hay umbral 1, pila real R.
Verificador completo con cuatro vectores de pesos. No usa la transitividad de PGL(3,q).
Uso: python3 planos_todas.py q [LIM_R]"""
import os, sys, itertools, time
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
sys.path.insert(0, os.path.join(BASE, 'avances-2026-11-30', 'punto-arriba'))
from caza_pg import pg_puntos, rectas_de          # noqa: E402
from disenos import mejor_certificado, colineales  # noqa: E402
from pila_real import pila_real                   # noqa: E402
from control_simbolico import capas_cert as capas_de   # noqa: E402

PESOS = [(1, 1, 1), (2, 3, 5), (7, 1, 1), (4, 9, 2)]

if __name__ == '__main__':
    q = int(sys.argv[1])
    LIM = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 6
    P = pg_puntos(q)
    G = Geo(len(P), rectas_de(P, q))
    cnt = Counter()
    t0 = time.time()
    for H in itertools.combinations(range(G.m), 3):
        H = list(H)
        tipo = 'colineal' if colineales(G, H) else 'triangulo'
        c = mejor_certificado(G, H)
        if c is None or c['umbral'] > 1:
            r = pila_real(G, H, limite=LIM, primeros=200, lim_ordenes=400)
            c = dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0]) if r else None
        if c is None:
            cnt[(tipo, 'sin certificado')] += 1
            print('SIN CERTIFICADO', H, flush=True)
            continue
        cnt[(tipo, c['diseno'])] += 1
        for p in PESOS:
            capas, a = capas_de(G, H, c, p)
            ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a)) == 'ok'
            cnt['verificador ok' if ok else 'verificador FALLA'] += 1
    print('PG(2,%d): %d puntos, %d ternas, tiempo %.0fs' % (q, G.m, sum(v for k, v in cnt.items() if isinstance(k, tuple)), time.time() - t0))
    for k in sorted(cnt, key=str):
        print('   ', k, cnt[k])
