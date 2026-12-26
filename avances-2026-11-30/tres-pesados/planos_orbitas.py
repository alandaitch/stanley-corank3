"""Planos PG(2,q) completos (q primo): una terna por orbita de PGL(3,q) (colineal y triangulo).

PGL(3,q) es transitivo sobre ternas colineales y sobre ternas no colineales. Un certificado para todo peso
en un representante se transporta a toda la orbita (la colineacion conserva rectas; el certificado cubre
todos los vectores de pesos, asi que el orden de la terna no importa).
Para cada representante: mejor certificado PC o F2; si no hay umbral 1, pila real R (Teorema R).
Verificador completo con seis vectores de pesos. Guarda la pila R hallada en planos_orbitas_q<q>.txt.
Uso: python3 planos_orbitas.py q [limite_nodos]"""
import os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
sys.path.insert(0, os.path.join(BASE, 'avances-2026-11-30', 'punto-arriba'))
from caza_pg import pg_puntos, rectas_de          # noqa: E402
from disenos import mejor_certificado, colineales  # noqa: E402
from pila_real import pila_real                   # noqa: E402
from control_simbolico import capas_cert          # noqa: E402

PESOS = [(1, 1, 1), (2, 3, 5), (7, 1, 1), (1, 9, 2), (13, 1, 4), (6, 6, 6)]

if __name__ == '__main__':
    q = int(sys.argv[1])
    LIM = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 6
    P = pg_puntos(q)
    G = Geo(len(P), rectas_de(P, q))
    L0 = G.L[0]
    fuera = [p for p in range(G.m) if p not in L0][0]
    reps = [('colineal', sorted(L0[:3])), ('triangulo', sorted([L0[0], L0[1], fuera]))]
    salida = open(os.path.join(AQUI, 'planos_orbitas_q%d.txt' % q), 'w')
    for tipo, H in reps:
        assert (colineales(G, H) is not None) == (tipo == 'colineal')
        t0 = time.time()
        c = mejor_certificado(G, H)
        if c is None or c['umbral'] > 1:
            r = pila_real(G, H, limite=LIM, primeros=200, lim_ordenes=400)
            c = dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0]) if r else None
        if c is None:
            print('PG(2,%d) %s %s: sin certificado (%.0fs)' % (q, tipo, H, time.time() - t0), flush=True)
            continue
        res = []
        for p in PESOS:
            capas, a = capas_cert(G, H, c, p)
            ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a)) == 'ok'
            res.append('ok' if ok else 'FALLA')
        print('PG(2,%d) %s %s: diseno %s, umbral %d, L0 %s, verificador %s (%.0fs)'
              % (q, tipo, H, c['diseno'], c['umbral'], c['L0'], res, time.time() - t0), flush=True)
        if c['diseno'] == 'R':
            salida.write('# PG(2,%d) %s H=%s L0=%s\n' % (q, tipo, H, c['L0']))
            for qq, cl in c['pisos']:
                salida.write('%d: %s\n' % (qq, ' | '.join(' '.join(map(str, cc)) for cc in cl)))
    salida.close()
