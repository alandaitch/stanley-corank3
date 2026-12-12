"""Control independiente de los controles simbolicos (ventanas para todo peso de una region).

Para certificados al azar (disenos PC, F2 y pilas reales R) arma la pila numerica para TODOS los pesos
(a1, a2, a3) de la grilla [1, 9]^3 dentro de la region del certificado y controla el Lema 4 numerico
(control_capas: anidamiento entre capas seguidas y dos partes por capa). No usa formas lineales.
Ademas corre el verificador completo en 6 pesos por certificado."""
import os, sys, pickle, random, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, control_capas, capas_numericas, verifica, multicomplejo_rapido, hvec
from disenos import certificados, verificar_cert
from fusion import certificados_F2, numerica_F2
from pila_real import pila_real, capas_pila_real

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
GRILLA = list(itertools.product(range(1, 10), repeat=3))
PESOS = [(1, 1, 1), (2, 3, 5), (7, 1, 1), (1, 9, 2), (13, 1, 4), (6, 6, 6)]


def capas_cert(G, H, c, p):
    a = [1] * G.m
    for h, x in zip(H, p):
        a[h] = x
    if c['diseno'] == 'R':
        return capas_pila_real(c['pisos'], a), a
    if c['diseno'] == 'F2':
        d = c['fa']
        capas = [(numerica_F2(q, a, d), 1) for q in c['pisosA']]
        for q, cl in c['cp']:
            capas.append(([sum(a[x] for x in cc) for cc in cl], a[q]))
        return capas, a
    return capas_numericas(c['pisosA'], c['cp'], a), a


def en_region(c, H, p):
    return c['w'] is None or p[H.index(c['w'])] >= c['umbral']


if __name__ == '__main__':
    rng = random.Random(7)
    cnt = Counter()
    for m, N in ((7, 150), (8, 200), (9, 200), (10, 300)):
        for _ in range(N):
            ig = rng.randrange(len(C10[m]))
            G = Geo(m, todas_las_rectas(m, C10[m][ig]))
            H = sorted(rng.sample(range(m), 3))
            certs = []
            for c in certificados(G, H, todos=True):
                certs.append(c)
                if len(certs) >= 3:
                    break
            for c in certificados_F2(G, H, todos=True):
                certs.append(c)
                break
            r = pila_real(G, H)
            if r is not None:
                certs.append(dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0]))
            for c in certs:
                malos = 0
                for p in GRILLA:
                    if not en_region(c, H, p):
                        continue
                    capas, a = capas_cert(G, H, c, p)
                    if not control_capas(capas):
                        malos += 1
                cnt[(c['diseno'], 'grilla ok' if malos == 0 else 'grilla FALLA')] += 1
                if malos:
                    print('FALLA grilla', m, ig, H, c['diseno'], c.get('umbral'), malos, flush=True)
                for p in PESOS:
                    if not en_region(c, H, p):
                        continue
                    capas, a = capas_cert(G, H, c, p)
                    ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(m, G.L, a), sum(a)) == 'ok'
                    cnt[(c['diseno'], 'verificador ok' if ok else 'verificador FALLA')] += 1
    for k in sorted(cnt):
        print(k, cnt[k])
