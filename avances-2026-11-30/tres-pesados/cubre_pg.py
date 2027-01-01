"""Tres pesados en restricciones al azar de PG(2,q) (q primo) y en el plano completo.

Por subconjunto de M puntos: hasta 4 ternas colineales (sobre rectas de 4 o mas puntos), hasta 4 ternas
no colineales con los tres lados de 3 o mas puntos, y 2 ternas al azar.
Certificado: disenos PC y F2 con D (mejor_certificado); si no hay umbral 1, busqueda exacta (PLE);
si sigue sin umbral 1 y M <= MR, pila real R.
Verificador completo con cuatro vectores de pesos si n <= NMAX; si no, solo Lema 4 numerico (control_capas).
Uso: python3 cubre_pg.py q M NT semilla [NMAX] [MR] [MPLE]
      [MR2] [LIM_R]
(MR: tope de puntos para la pila real; MPLE: tope para la busqueda exacta de cadenas;
 MR2: tope para la segunda pasada de R; LIM_R: nodos de la primera pasada de R)"""
import os, sys, random, itertools, time
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, BASE, control_capas, verifica, multicomplejo_rapido, hvec, capas_numericas  # noqa: E402
sys.path.insert(0, os.path.join(BASE, 'avances-2026-11-30', 'punto-arriba'))
from caza_pg import pg_puntos, rectas_de                     # noqa: E402
from disenos import mejor_certificado, colineales            # noqa: E402
from fusion import numerica_F2                               # noqa: E402
from pila_real import pila_real, capas_pila_real             # noqa: E402

PESOS = [(1, 1, 1), (2, 3, 5), (7, 1, 1), (5, 5, 5)]


def capas_de(G, H, c, p):
    a = [1] * G.m
    for h, x in zip(H, p):
        a[h] = x
    if c['diseno'] == 'R':
        return capas_pila_real(c['pisos'], a), a
    if c['diseno'] == 'F2':
        capas = [(numerica_F2(q, a, c['fa']), 1) for q in c['pisosA']]
        for q, cl in c['cp']:
            capas.append(([sum(a[x] for x in cc) for cc in cl], a[q]))
        return capas, a
    return capas_numericas(c['pisosA'], c['cp'], a), a


def ternas(G, rng):
    m = G.m
    out = []
    largas = [R for R in G.L if len(R) >= 4]
    rng.shuffle(largas)
    for R in largas[:4]:
        out.append(('colineal', sorted(rng.sample(R, 3))))
    tri = []
    for _ in range(400):
        H = sorted(rng.sample(range(m), 3))
        if colineales(G, H) is None and all(len(G.recta(p, q)) >= 3 for p, q in itertools.combinations(H, 2)):
            tri.append(H)
        if len(tri) >= 4:
            break
    out += [('triangulo largo', H) for H in tri]
    for _ in range(2):
        out.append(('azar', sorted(rng.sample(range(m), 3))))
    return out


if __name__ == '__main__':
    q, M, NT, semilla = (int(x) for x in sys.argv[1:5])
    NMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 120
    MR = int(sys.argv[6]) if len(sys.argv) > 6 else 40
    MPLE = int(sys.argv[7]) if len(sys.argv) > 7 else 60
    MR2 = int(sys.argv[8]) if len(sys.argv) > 8 else 15
    LIM_R = int(sys.argv[9]) if len(sys.argv) > 9 else 200000
    rng = random.Random(semilla)
    P = pg_puntos(q)
    cnt = Counter()
    t0 = time.time()
    for t in range(NT):
        sub = P if M >= len(P) else rng.sample(P, M)
        L = rectas_de(sub, q)
        if max(len(x) for x in L) == len(sub):
            continue
        G = Geo(len(sub), L)
        for clase, H in ternas(G, rng):
            c = mejor_certificado(G, H)
            if (c is None or c['umbral'] > 1) and G.m <= MPLE:
                c2 = mejor_certificado(G, H, ple=True)
                if c2 is not None and (c is None or c2['umbral'] < c['umbral']):
                    c = c2
            if (c is None or c['umbral'] > 1) and G.m <= MR:
                r = pila_real(G, H, limite=LIM_R)
                if r is None and G.m <= MR2:
                    r = pila_real(G, H, limite=10 ** 6, primeros=200, lim_ordenes=400)
                if r is not None:
                    c = dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0])
            if c is None:
                cnt[(clase, 'sin certificado')] += 1
                print('SIN CERTIFICADO', q, len(sub), H, flush=True)
                continue
            cnt[(clase, c['diseno'], 'umbral %d' % c['umbral'])] += 1
            for p in PESOS:
                if c['w'] is not None and p[H.index(c['w'])] < c['umbral']:
                    cnt['bajo umbral'] += 1
                    continue
                capas, a = capas_de(G, H, c, p)
                if not control_capas(capas):
                    cnt['anidamiento FALLA'] += 1
                    print('FALLA', q, len(sub), H, c['diseno'], p, flush=True)
                    continue
                if sum(a) <= NMAX:
                    ok = verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a)) == 'ok'
                    cnt['verificador ok' if ok else 'verificador FALLA'] += 1
                else:
                    cnt['solo anidamiento ok'] += 1
    print('q = %d, M = %s, subconjuntos = %d, tiempo %.0fs' % (q, 'completo' if M >= len(P) else M, NT, time.time() - t0))
    for k in sorted(cnt, key=str):
        print('   ', k, cnt[k])
