"""Construcciones MA y F sobre las 661 parejas donde falla MT (L_0 = v1 v2) y sobre una muestra de 2000 parejas buenas.
Para cada pareja {p, q}: prueba las dos orientaciones y toda recta L_0 por v1 distinta de M.
  MA: certifica todo peso si a2_min = 1 (a2_min <= T; orden con cadenas anchas a la derecha).
  F : certifica todo peso si T <= 1 (solo |M| >= 3).
Para la mejor opcion de cada construccion corre el verificador completo con seis pares de pesos (a_p, a_q).
Uso: python3 cubre_catalogo.py [fallas|muestra]"""
import os, sys, json, pickle
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construccion import geometria, tablero_MA, cadenas, umbral_T, a2_minimo, prueba_MA, recta_por
from construccion_f import plan_F, prueba_F
from tablero_arriba import todas_las_rectas

BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
PESOS = [(1, 1), (2, 3), (3, 2), (5, 2), (2, 5), (7, 7)]   # pesos (a_p, a_q) de la pareja


def opciones(m, L, p, q):
    """Lista de opciones (construccion, v1, v2, L0, umbral de a2)."""
    out = []
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in L:
            if v1 not in L0 or tuple(L0) == M:
                continue
            geo = geometria(m, L, v1, v2, L0)
            k, r, ag = tablero_MA(geo)
            ok, ch, razon = cadenas(k, r, ag, geo['nu'])
            if ok:
                out.append(('MA', v1, v2, tuple(L0), a2_minimo(geo, ch, anchas=True)))
            plan = plan_F(geo)
            if plan is not None:
                ok, ch, razon = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
                if ok:
                    out.append(('F', v1, v2, tuple(L0), max(1, umbral_T(ch, plan['k']))))
    return out


def verifica_opcion(m, L, o, p, ap, aq):
    cons, v1, v2, L0, umbral = o
    a1, a2 = (ap, aq) if v1 == p else (aq, ap)
    if cons == 'MA':
        return prueba_MA(m, L, v1, v2, L0, [(a1, a2)], completo=True, anchas=True)[0]
    return prueba_F(m, L, v1, v2, L0, [(a1, a2)], completo=True)[0]


if __name__ == '__main__':
    cual = sys.argv[1] if len(sys.argv) > 1 else 'fallas'
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    dat = json.load(open(os.path.join(AQUI, 'fallas_mt.json')))
    parejas = dat['fallas'] if cual == 'fallas' else dat['muestra_buenas']
    tot = Counter()
    sin = []
    for (m, ig, p, q, lm) in parejas:
        L = todas_las_rectas(m, c10[m][ig])
        clase = '|M|=2' if lm == 2 else '|M|>=3'
        ops = opciones(m, L, p, q)
        tot[(clase, 'parejas')] += 1
        for cons in ('MA', 'F'):
            mias = [o for o in ops if o[0] == cons]
            if not mias:
                tot[(clase, cons, 'sin opcion')] += 1
                continue
            umin = min(o[4] for o in mias)
            tot[(clase, cons, 'umbral de a2 = %d' % umin)] += 1
            todos = True
            for ap, aq in PESOS:
                cand = [o for o in mias if o[4] <= (aq if o[1] == p else ap)]
                if not cand:
                    tot[(clase, cons, 'pesos sin opcion')] += 1
                    todos = False
                    continue
                o = min(cand, key=lambda o: (o[4], -len(o[3])))
                est = verifica_opcion(m, L, o, p, ap, aq)
                tot[(clase, cons, 'verificador: ' + est)] += 1
                if est != 'ok':
                    todos = False
                    print('FALLA VERIFICADOR', cons, m, ig, p, q, o, (ap, aq), est, flush=True)
            if todos:
                tot[(clase, cons, 'pareja verificada en los 6 pesos')] += 1
        if not any(o[4] <= 1 for o in ops):
            sin.append((m, ig, p, q, lm))
    for k in sorted(tot, key=str):
        print(k, tot[k])
    print('parejas sin MA ni F con umbral 1:', len(sin), sin[:20])
