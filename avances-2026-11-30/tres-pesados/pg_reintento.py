"""Reintento de las ternas sin certificado de cubre_pg.py, con la misma semilla y R en segunda pasada.

Reproduce la secuencia aleatoria de cubre_pg.py (mismos subconjuntos y ternas). Para cada terna sin umbral 1
en PC o F2 corre pila_real con un millon de nodos (o el tope dado), 200 ordenes del primer piso y 400 por piso.
Uso: python3 pg_reintento.py q M NT semilla [limite_nodos]"""
import os, sys, random, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
sys.path.insert(0, os.path.join(BASE, 'avances-2026-11-30', 'punto-arriba'))
from caza_pg import pg_puntos, rectas_de          # noqa: E402
from disenos import mejor_certificado              # noqa: E402
from pila_real import pila_real                   # noqa: E402
from control_simbolico import capas_cert          # noqa: E402
import importlib.util                             # noqa: E402

spec = importlib.util.spec_from_file_location('cubre_pg_tres', os.path.join(AQUI, 'cubre_pg.py'))
cpg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cpg)
PESOS = [(1, 1, 1), (2, 3, 5), (7, 1, 1), (5, 5, 5)]

if __name__ == '__main__':
    q, M, NT, semilla = (int(x) for x in sys.argv[1:5])
    LIM = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 6
    rng = random.Random(semilla)
    P = pg_puntos(q)
    for t in range(NT):
        sub = P if M >= len(P) else rng.sample(P, M)
        L = rectas_de(sub, q)
        if max(len(x) for x in L) == len(sub):
            continue
        G = Geo(len(sub), L)
        for clase, H in cpg.ternas(G, rng):
            c = mejor_certificado(G, H)
            if c is not None and c['umbral'] == 1:
                continue
            c2 = mejor_certificado(G, H, ple=True)
            if c2 is not None and c2['umbral'] == 1:
                continue
            r1 = pila_real(G, H, limite=50000)
            if r1 is not None:
                continue
            t0 = time.time()
            r = pila_real(G, H, limite=LIM, primeros=200, lim_ordenes=400)
            res = '-'
            if r is not None:
                cc = dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0])
                res = []
                for p in PESOS:
                    capas, a = capas_cert(G, H, cc, p)
                    ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a)) == 'ok'
                    res.append('ok' if ok else 'FALLA')
            print('q=%d M=%d subconjunto %d %s %s: R segunda pasada %s, verificador %s (%.0fs)'
                  % (q, M, t, clase, H, 'halla pila' if r else 'no halla', res, time.time() - t0), flush=True)
