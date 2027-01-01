"""Umbrales de peso de los disenos PC y F2 (todos los certificados, no solo el mejor).

Para una muestra de ternas: lista los umbrales de cada certificado valido por diseno.
Para los certificados con umbral t >= 2 controla que el umbral es real: con a_w = t - 1 la pila numerica
falla el Lema 4 para algun peso de la grilla [1, 6]^3 con a_w = t - 1.
Ademas imprime un ejemplo chico con la falla explicita."""
import os, sys, pickle, random, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, control_capas            # noqa: E402
from disenos import certificados                                      # noqa: E402
from fusion import certificados_F2                                    # noqa: E402
from control_simbolico import capas_cert                              # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))

if __name__ == '__main__':
    rng = random.Random(11)
    cnt, real = Counter(), Counter()
    for m, N in ((7, 300), (8, 300), (9, 300), (10, 600)):
        for _ in range(N):
            ig = rng.randrange(len(C10[m]))
            G = Geo(m, todas_las_rectas(m, C10[m][ig]))
            H = sorted(rng.sample(range(m), 3))
            vistos = 0
            for c in itertools.chain(certificados(G, H, todos=True), certificados_F2(G, H, todos=True)):
                cnt[(c['diseno'], c['umbral'])] += 1
                vistos += 1
                if c['umbral'] >= 2:
                    t = c['umbral']
                    iw = H.index(c['w'])
                    falla = False
                    for p in itertools.product(range(1, 7), repeat=3):
                        if p[iw] != t - 1:
                            continue
                        capas, a = capas_cert(G, H, c, p)
                        if not control_capas(capas):
                            falla = True
                            break
                    real[(c['diseno'], t, 'umbral real' if falla else 'umbral holgado')] += 1
                if vistos >= 40:
                    break
    print('certificados por (diseno, umbral), muestra de 1500 ternas, a lo sumo 40 por terna:')
    for k in sorted(cnt):
        print('   ', k, cnt[k])
    print('control del umbral (con a_w = t - 1 falla el Lema 4 en la grilla [1, 6]^3):')
    for k in sorted(real):
        print('   ', k, real[k])
    # ejemplo chico: m = 7, espacio 6, H = [0, 1, 2]
    G = Geo(7, todas_las_rectas(7, C10[7][6]))
    H = [0, 1, 2]
    for c in certificados(G, H, todos=True, solo=('TA3',)):
        if c['umbral'] == 2:
            print('ejemplo: m = 7, espacio 6, rectas largas', [R for R in G.L if len(R) > 2], 'H', H)
            print('  diseno', c['diseno'], 'L0', c['L0'], 'cola', c['cola'], 'w', c['w'], 'umbral', c['umbral'])
            print('  ultimo piso fino', c['pisosA'][-1])
            print('  primer piso de cola', c['cp'][0])
            for p in ((1, 2, 1), (2, 2, 1), (1, 1, 1)):
                capas, a = capas_cert(G, H, c, p)
                print('  pesos', p, 'capas', capas[-4:], 'Lema 4:', control_capas(capas))
            break
