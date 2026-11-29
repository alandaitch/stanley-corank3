# Corre el control del Teorema W sobre el catálogo, con u0 en la cota justa.
import sys, random, itertools, time
from rev_base import catalogo
from rev_w import caso_W, geo_con_unidades, todas_rectas

def main(m, parte, maxcasos, seed, estrategia):
    rnd = random.Random(seed)
    cat = catalogo(m)
    res = {'ok': 0, 'fallaW': 0, 'fallaV': 0, 'omit': 0}
    ejemplos = []
    casos = 0
    t0 = time.time()
    items = [(P, lines) for P in cat for lines in cat[P] if P >= 4]
    rnd.shuffle(items)
    for P, lines in items:
        if any(len(L) == P for L in lines): continue
        R = todas_rectas(P, lines)
        for L0 in R:
            pts = sorted(L0)
            for _ in range(2):
                dob = set(p for p in pts if rnd.random() < 0.5)
                Dn = (P - len(pts)) + len(dob)
                ou = len(pts) - len(dob)
                if parte == 'a':
                    u0 = 4 * Dn + 1
                else:
                    u0 = 7 * Dn + 4
                extra = u0 - ou
                if extra < 0: continue
                g, L0i = geo_con_unidades(P, lines, pts, dob, extra)
                if parte == 'a':
                    # D rango 3 y a0 >= d_L
                    D = [p for p in range(P) if g.pesos[p] == 2]
                    a0 = len(dob)
                    rango3 = not any(set(D) <= set(L) for L in g.rectas)
                    dL = [sum(1 for p in L if g.pesos[p] == 2) for i, L in enumerate(g.rectas) if i != L0i]
                    if not rango3 or max(dL) > a0: res['omit'] += 1; continue
                ok, msg = caso_W(g, L0i, parte, estrategia, rnd)
                casos += 1
                if ok is True:
                    res['ok'] += 1
                    if msg[2] > 0: res['conlad'] = res.get('conlad', 0) + 1
                    if msg[3] >= 2: res['prof2'] = res.get('prof2', 0) + 1
                elif ok is False: res['fallaV'] += 1; ejemplos.append((P, lines, pts, sorted(dob), extra, msg))
                else: res['fallaW'] += 1; ejemplos.append((P, lines, pts, sorted(dob), extra, msg))
                if casos >= maxcasos or time.time() - t0 > 150: break
            if casos >= maxcasos or time.time() - t0 > 150: break
        if casos >= maxcasos or time.time() - t0 > 150: break
    print('m=%d parte=%s estrategia=%s seed=%d:' % (m, parte, estrategia, seed), res, 'tiempo %.0fs' % (time.time() - t0))
    for e in ejemplos[:5]: print('  EJ', e)

if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
