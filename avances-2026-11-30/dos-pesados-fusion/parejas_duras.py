"""Parejas duras en restricciones de PG(2,5) (mismas semillas que corre_pg.sh: 5012 y 5018).
Para cada pareja donde D falla en MT y en toda opcion de MA:
  - MT: busqueda exacta con el perfil exacto H_s (Teorema MT, (M2)).
  - MA: busqueda exacta con el perfil exacto H^MA, en TODA recta L_0 y ambas orientaciones, con y sin empates.
  - F : D en el tablero B_F; si falla, busqueda exacta en B_F. Verificador completo con cuatro pares de pesos.
Tambien: holguras de B_MA y B_F en el plano completo PG(2,q), q = 3, 5, 7, 11, 13."""
import os, sys, random, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'dos-pesados')))
from construccion import geometria, tablero_MA, cadenas, recta_por, perfil_H_MA, datos_MT
from construccion_f import plan_F, prueba_F
from cadenas_ple import cadenas_exactas, verifica_M1_M2
from control_teorema_od import verify_chains_C1_C2
from dos_pesados import tablero_dos, corre
from caza_pg import pg_puntos, rectas_de

PESOS = [(1, 1), (2, 3), (5, 2), (7, 7)]


def area(k, r, ag):
    s = set(ag)
    return r * k + sum(l for l in range(1, k) if l not in s)


def demanda(nu):
    return (2 * nu[1] + sum(nu[2:])) if len(nu) > 1 else 0


def ma_con_D(m, L, p, q):
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in L:
            if v1 in L0 and tuple(L0) != M:
                geo = geometria(m, L, v1, v2, L0)
                k, r, ag = tablero_MA(geo)
                if cadenas(k, r, ag, geo['nu'])[0]:
                    return True
    return False


if __name__ == '__main__':
    total = 0
    for q, M, NT in ((5, 12, 15), (5, 18, 15)):
        rng = random.Random(1000 * q + M)
        P = pg_puntos(q)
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
                if k < 1 or corre(k, u0, holes, nu)[0] or ma_con_D(m, L, p, qq):
                    continue
                total += 1
                kt, Ht, nut = datos_MT(m, L, p, qq)
                ch = cadenas_exactas(kt, 0, [], nut, H=Ht)
                mt = ch is not None and verifica_M1_M2(kt, Ht, nut, ch)
                ma, f = False, []
                for v1, v2 in ((p, qq), (qq, p)):
                    MM = recta_por(L, v1, v2)
                    for L0b in L:
                        if v1 not in L0b or tuple(L0b) == MM:
                            continue
                        geo = geometria(m, L, v1, v2, L0b)
                        if geo['kA'] >= 1:
                            H = perfil_H_MA(geo)
                            for se in (True, False):
                                c2 = cadenas_exactas(geo['kA'], 0, [], geo['nu'], sin_empates=se, H=H)
                                ma |= c2 is not None and verifica_M1_M2(geo['kA'], H, geo['nu'], c2)
                        plan = plan_F(geo)
                        if plan is None:
                            continue
                        est, T = prueba_F(m, L, v1, v2, L0b, PESOS)
                        if est == 'ok':
                            f.append(('D', T))
                            continue
                        c3 = cadenas_exactas(plan['k'], plan['r'], plan['agujeros'], geo['nu'], sin_empates=True)
                        if c3 is not None and verify_chains_C1_C2(plan['k'], plan['r'], plan['agujeros'], geo['nu'], c3):
                            est, T = prueba_F(m, L, v1, v2, L0b, PESOS, ch=c3)
                            if est == 'ok':
                                f.append(('PLE', T))
                print(f'q={q} M={M} t={t} pareja={(p, qq)} |M|={len(L0)} rectas={sorted((len(R) for R in L if len(R) >= 3), reverse=True)}')
                print(f'    MT exacto: {mt} | MA exacto (toda L_0, con y sin empates): {ma} | '
                      f'F verificado (metodo, T): {sorted(set(f))}', flush=True)
    print('parejas duras:', total)

    print('\nHolguras en el plano completo PG(2,q) (v1 = 0, v2 = 1, primera L_0):')
    for q in (3, 5, 7, 11, 13):
        P = pg_puntos(q)
        L = rectas_de(P, q)
        m = len(P)
        M = recta_por(L, 0, 1)
        L0 = [R for R in L if 0 in R and tuple(R) != M][0]
        geo = geometria(m, L, 0, 1, L0)
        k, r, ag = tablero_MA(geo)
        plan = plan_F(geo)
        d = demanda(geo['nu'])
        print(f'  q={q}: e_rem={geo["e_rem"]} (K-1)g_M={(geo["K"] - 1) * geo["gM"]} holgura B_MA={area(k, r, ag) - d} '
              f'| rho={plan["rho"]} holgura B_F={area(plan["k"], plan["r"], plan["agujeros"]) - d}', flush=True)
