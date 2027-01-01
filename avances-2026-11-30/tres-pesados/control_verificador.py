"""Control del verificador: debe rechazar pilas saboteadas.

Para las 805 ternas de m = 7 (mejor certificado, pesos (2, 3, 5)):
  - sabotaje de peso: verifica contra hvec con un peso cambiado en 1 (la pila es para otro vector);
  - sabotaje de partes: mueve una unidad entre dos partes vecinas de un piso al azar;
  - sabotaje de orden: permuta al azar las partes del ultimo piso fino.
Cuenta cuantas pilas saboteadas pasan todavia los controles. Mover o permutar puede dar otra pila valida;
cambiar el peso nunca deberia pasar."""
import os, sys, pickle, itertools, random, copy
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tres import Geo, todas_las_rectas, BASE, control_capas, verifica, multicomplejo_rapido, hvec   # noqa: E402
from disenos import mejor_certificado                                  # noqa: E402
from control_simbolico import capas_cert                               # noqa: E402

C10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))

if __name__ == '__main__':
    rng = random.Random(5)
    cnt = Counter()
    m = 7
    p = (2, 3, 5)
    for ig, big in enumerate(C10[m]):
        G = Geo(m, todas_las_rectas(m, big))
        for H in itertools.combinations(range(m), 3):
            H = list(H)
            c = mejor_certificado(G, H)
            if c['w'] is not None and p[H.index(c['w'])] < c['umbral']:
                continue
            capas, a = capas_cert(G, H, c, p)
            n = sum(a)
            ok0 = control_capas(capas) and verifica(multicomplejo_rapido(capas), hvec(m, G.L, a), n) == 'ok'
            cnt[('original', ok0)] += 1
            a2 = list(a)
            a2[H[0]] += 1
            cnt[('sabotaje de peso pasa', verifica(multicomplejo_rapido(capas), hvec(m, G.L, a2), sum(a2)) == 'ok')] += 1
            cap2 = copy.deepcopy(capas)
            i = rng.randrange(len(cap2))
            comp = cap2[i][0]
            if len(comp) >= 2:
                j = rng.randrange(len(comp) - 1)
                if comp[j] > 1:
                    comp[j] -= 1
                    comp[j + 1] += 1
                    ok = control_capas(cap2) and verifica(multicomplejo_rapido(cap2), hvec(m, G.L, a), n) == 'ok'
                    cnt[('sabotaje de partes pasa', ok)] += 1
            if c['diseno'] != 'R' and c['pisosA']:
                cap3 = copy.deepcopy(capas)
                k = len(c['pisosA']) - 1
                if len(cap3[k][0]) >= 3:
                    rng.shuffle(cap3[k][0])
                    ok = control_capas(cap3) and verifica(multicomplejo_rapido(cap3), hvec(m, G.L, a), n) == 'ok'
                    cnt[('sabotaje de orden pasa', ok)] += 1
    for k in sorted(cnt, key=str):
        print(k, cnt[k])
