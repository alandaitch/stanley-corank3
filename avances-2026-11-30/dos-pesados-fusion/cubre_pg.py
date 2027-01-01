"""Construcciones MT, MA y F en restricciones al azar de PG(2,q) (y en el plano completo si M >= q^2+q+1).
Parejas: tres por cada una de hasta seis rectas de 3 puntos o mas, y seis parejas al azar.
Cadenas: primero D original; si ninguna opcion da umbral 1, busqueda exacta por PLE (cadenas_ple.py).
  MT y MA usan el perfil exacto H_s (Teorema MT, condicion (M2)); F usa su tablero.
Umbral de a2: MA -> a2_min; F -> max(1, T); MT -> 1 (sin condicion).
Verificador completo con cuatro pares de pesos (a_p, a_q) si n <= NMAX; si no, solo anidamiento (Lema 4).
Uso: python3 cubre_pg.py q M NT semilla [NMAX] [sinple]  (sinple: solo D, sin busqueda exacta)"""
import os, sys, random, itertools, time
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'dos-pesados')))
from construccion import (geometria, tablero_MA, cadenas, umbral_T, recta_por, capas_MA, control_capas, a2_minimo,
                          multicomplejo_rapido, verifica, hvec, perfil_H_MA, datos_MT)
from construccion_f import plan_F, capas_F
from cadenas_ple import cadenas_exactas, verifica_M1_M2
from control_teorema_od import verify_chains_C1_C2
from dos_pesados import tablero_dos, corre
from caza_pg import pg_puntos, rectas_de

PESOS = [(1, 1), (2, 3), (5, 2), (7, 7)]


def opciones_L0(L, v1, v2, tope=None):
    M = recta_por(L, v1, v2)
    ops = sorted((R for R in L if v1 in R and tuple(R) != M), key=len, reverse=True)
    return ops if tope is None else ops[:tope]


USAR_PLE = True


def mejor(m, L, p, q, cons):
    """(umbral, metodo, geo, plan, ch) de la mejor opcion de la construccion cons, o None."""
    hallado = None
    for metodo in (('D', 'PLE') if USAR_PLE else ('D',)):
        for v1, v2 in ((p, q), (q, p)):
            for L0 in opciones_L0(L, v1, v2, None if metodo == 'D' else 3):
                geo = geometria(m, L, v1, v2, L0)
                plan = None
                if cons == 'MA':
                    if metodo == 'D':
                        k, r, ag = tablero_MA(geo)
                        ok, ch, _ = cadenas(k, r, ag, geo['nu'])
                    else:
                        if geo['kA'] == 0:
                            continue
                        H = perfil_H_MA(geo)
                        ch = cadenas_exactas(geo['kA'], 0, [], geo['nu'], sin_empates=True, H=H)
                        ok = ch is not None and verifica_M1_M2(geo['kA'], H, geo['nu'], ch)
                    u = a2_minimo(geo, ch, anchas=True) if ok else None
                else:
                    plan = plan_F(geo)
                    if plan is None:
                        continue
                    if metodo == 'D':
                        ok, ch, _ = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
                    else:
                        ch = cadenas_exactas(plan['k'], plan['r'], plan['agujeros'], geo['nu'], sin_empates=True)
                        ok = ch is not None and verify_chains_C1_C2(plan['k'], plan['r'], plan['agujeros'], geo['nu'], ch)
                    u = max(1, umbral_T(ch, plan['k'])) if ok else None
                if ok and (hallado is None or u < hallado[0]):
                    hallado = (u, metodo, geo, plan, ch)
                    if u <= 1:
                        return hallado
    return hallado


def verificar(m, L, cons, hallado, p, ap, aq, NMAX, cnt):
    u, metodo, geo, plan, ch = hallado
    a1, a2 = (ap, aq) if geo['v1'] == p else (aq, ap)
    if a2 < u:
        cnt[(cons, 'pesos con a2 < umbral')] += 1
        return
    if cons == 'MA':
        capas, n = capas_MA(geo, ch, a1, a2, anchas=True)
    else:
        capas, n = capas_F(geo, plan, ch, a1, a2)
    if not control_capas(capas):
        cnt[(cons, 'anidamiento FALLA')] += 1
        print('FALLA anidamiento', cons, p, flush=True)
        return
    if n > NMAX:
        cnt[(cons, 'solo anidamiento (n > NMAX)')] += 1
        return
    a = [1] * m
    a[geo['v1']], a[geo['v2']] = a1, a2
    r = verifica(multicomplejo_rapido(capas), hvec(m, L, a), n)
    cnt[(cons, 'verificador: ' + r)] += 1
    if r != 'ok':
        print('FALLA verificador', cons, (ap, aq), r, flush=True)


if __name__ == '__main__':
    q, M, NT, semilla = (int(x) for x in sys.argv[1:5])
    NMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 110
    if len(sys.argv) > 6 and sys.argv[6] == 'sinple':
        USAR_PLE = False
    rng = random.Random(semilla)
    P = pg_puntos(q)
    cnt = Counter()
    t0 = time.time()
    for t in range(NT):
        sub = P if M >= len(P) else rng.sample(P, M)
        m = len(sub)
        L = rectas_de(sub, q)
        if max(len(R) for R in L) == m:
            continue
        largas = [R for R in L if len(R) >= 3]
        parejas = []
        for R in rng.sample(largas, min(6, len(largas))):
            parejas += list(itertools.combinations(R, 2))[:3]
        parejas += [tuple(rng.sample(range(m), 2)) for _ in range(6)]
        for p, qq in parejas:
            k, u0, holes, nu, L0 = tablero_dos(m, L, p, qq)
            if k < 1:
                continue
            cnt['parejas'] += 1
            # MT: D en el tablero; si falla, PLE con el perfil exacto
            if corre(k, u0, holes, nu)[0]:
                mt = 'D'
            elif not USAR_PLE:
                mt = 'no (solo D)'
            else:
                kt, Ht, nut = datos_MT(m, L, p, qq)
                ch = cadenas_exactas(kt, 0, [], nut, H=Ht)
                mt = 'PLE' if (ch is not None and verifica_M1_M2(kt, Ht, nut, ch)) else 'no'
            res = {}
            for cons in ('MA', 'F'):
                h = mejor(m, L, p, qq, cons)
                res[cons] = 'no' if h is None else ('%s umbral %d' % (h[1], h[0]) if h[0] <= 3 else '%s umbral >3' % h[1])
                if h is not None:
                    for ap, aq in PESOS:
                        verificar(m, L, cons, h, p, ap, aq, NMAX, cnt)
                    if h[0] <= 1:
                        cnt[(cons, 'pareja con umbral 1')] += 1
            cnt[('MT ' + mt, 'MA ' + res['MA'], 'F ' + res['F'])] += 1
            u1 = mt != 'no' or res['MA'].endswith('umbral 1') or res['F'].endswith('umbral 1')
            cnt['pareja certificada para todo peso (MT, MA o F)' if u1 else 'pareja SIN certificado para todo peso'] += 1
            if not u1:
                print('SIN CERTIFICADO', q, M, t, (p, qq), res, flush=True)
    print(f'q={q} M={M} NT={NT}', '' if USAR_PLE else '[solo D]', f'({time.time() - t0:.0f}s)', flush=True)
    for k in sorted(cnt, key=str):
        print('  ', k, cnt[k], flush=True)
