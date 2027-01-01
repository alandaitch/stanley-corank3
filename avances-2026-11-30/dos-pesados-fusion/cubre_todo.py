"""Catalogo completo m <= 10: para cada pareja {p, q} cruza MT (L_0 = p q, criterio de recuento.py) con MA y F.
MA y F: prueban v1 in {p, q} y toda recta L_0 por v1 distinta de M = p q (de la mas larga a la mas corta).
Cuenta solo el tablero y D (C1)+(C2) y el umbral de a2; el verificador completo corre en cubre_catalogo.py.
Guarda en sin_ma.json las parejas sin opcion MA con umbral 1."""
import os, sys, json, pickle, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'dos-pesados')))
from construccion import geometria, tablero_MA, cadenas, umbral_T, recta_por, a2_minimo
from construccion_f import plan_F
from dos_pesados import tablero_dos, corre
from tablero_arriba import todas_las_rectas

BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))


def estado(m, L, p, q, cual):
    """'T<=1' si alguna opcion da D ok con umbral 1; 'T>=2' si solo hay umbrales >= 2; 'no' si ninguna."""
    vistos = []
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in sorted((R for R in L if v1 in R and tuple(R) != M), key=len, reverse=True):
            geo = geometria(m, L, v1, v2, L0)
            if cual == 'MA':
                k, r, ag = tablero_MA(geo)
                ok, ch, razon = cadenas(k, r, ag, geo['nu'])
                u = a2_minimo(geo, ch, anchas=True) if ok else None
            else:
                plan = plan_F(geo)
                if plan is None:
                    continue
                ok, ch, razon = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
                u = max(1, umbral_T(ch, plan['k'])) if ok else None
            if ok:
                if u <= 1:
                    return 'T<=1'
                vistos.append(u)
    return 'T>=2' if vistos else 'no'


if __name__ == '__main__':
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    tot = Counter()
    sin = []
    for m in range(4, 11):
        cnt = Counter()
        for ig, big in enumerate(c10[m]):
            L = todas_las_rectas(m, big)
            for p, q in itertools.combinations(range(m), 2):
                k, u0, holes, nu, L0 = tablero_dos(m, L, p, q)
                if k < 1 or len(L0) == m:
                    continue
                mt = corre(k, u0, holes, nu)[0]
                ma = estado(m, L, p, q, 'MA')
                fu = estado(m, L, p, q, 'F') if len(L0) >= 3 else '-'
                clave = ('MT ok' if mt else 'MT falla', 'MA ' + ma, 'F ' + fu)
                cnt[clave] += 1
                tot[clave] += 1
                if ma != 'T<=1':
                    sin.append([m, ig, p, q, len(L0), mt, ma])
        print('m', m, dict(sorted(cnt.items())), flush=True)
    print('TOTAL', dict(sorted(tot.items())))
    print('parejas sin MA con umbral 1:', len(sin), '| de ellas con MT falla:', sum(1 for s in sin if not s[5]))
    print('parejas sin MT, sin MA y sin F con umbral 1:', sum(c for k, c in tot.items() if k[0] == 'MT falla' and k[1] != 'MA T<=1' and k[2] != 'F T<=1'))
    json.dump(sin, open(os.path.join(AQUI, 'sin_ma.json'), 'w'))
