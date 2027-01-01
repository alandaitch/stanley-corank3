"""Un ejemplo chico por diseno: capas (composicion, grosor) para pesos (2, 3, 5) y resultado del verificador."""
import os, sys, pickle, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
from disenos import certificados                                     # noqa: E402
from fusion import certificados_F2                                   # noqa: E402
from pila_real import pila_real                                      # noqa: E402
from control_simbolico import capas_cert                             # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
P = (2, 3, 5)


def muestra(G, H, c, ig):
    capas, a = capas_cert(G, H, c, P)
    ok = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), sum(a)) == 'ok'
    print('%s: m = %d, espacio %d, rectas largas %s' % (c['diseno'], G.m, ig, [R for R in G.L if len(R) > 2]))
    print('   H = %s, pesos %s, L0 = %s, cola = %s, umbral %s' % (H, P, c['L0'], c.get('cola', '-'), c['umbral']))
    if c['diseno'] != 'R':
        print('   cadenas %s, perfil H_s %s' % (c['ch'], (c['fa'].get('H') or c['fa'].get('C'))[1:]))
    print('   capas:', capas)
    print('   verificador:', 'ok' if ok else 'FALLA')


if __name__ == '__main__':
    hechos = set()
    for m in (6, 7, 8):
        for ig, big in enumerate(C10[m]):
            G = Geo(m, todas_las_rectas(m, big))
            for H in itertools.combinations(range(m), 3):
                H = list(H)
                for c in itertools.chain(certificados(G, H, todos=True), certificados_F2(G, H, todos=True)):
                    if c['umbral'] != 1 or c['diseno'] in hechos:
                        continue
                    if c['diseno'] != 'F2' and not c['ch']:
                        continue
                    hechos.add(c['diseno'])
                    muestra(G, H, c, ig)
            if len(hechos) >= 7:
                break
        if len(hechos) >= 7:
            break
    G = Geo(10, todas_las_rectas(10, C10[10][5238]))
    H = [0, 2, 8]
    r = pila_real(G, H, limite=10 ** 6, primeros=200, lim_ordenes=400)
    muestra(G, H, dict(diseno='R', pisos=r[1], w=None, umbral=1, L0=r[0]), 5238)
