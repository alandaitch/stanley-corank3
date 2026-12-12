"""Controles de las identidades de RESULTADO.md sobre el catalogo m <= 10 y ejemplos chicos.
1. Area exacta: suma de H^MA = demanda + e_rem - (K-1) g_M; suma de H^F = demanda + e_rem (toda pareja, toda L_0).
2. e_rem >= (K-1) g_M.
3. Holgura de los tableros: MA = e_rem - (K-1) g_M - sum(phi(z) - z); F = e_rem - sum_guardados(k_A - z) - sum(phi(z) - z).
4. Fusion literal (sin unidades guardadas) en las 298 parejas con |M| >= 3: cuantas cumplen g_M <= e_A(k_A) + 2.
5. Un ejemplo chico de cada construccion, con pesos (2, 3)."""
import os, sys, json, pickle, itertools
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from construccion import (geometria, tablero_MA, cadenas, recta_por, perfil_H_MA, perfil_H_F, capas_MA, a2_minimo,
                          multicomplejo_rapido, verifica, hvec, control_capas)
from construccion_f import plan_F, capas_F
from tablero_arriba import todas_las_rectas

BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))


def demanda(nu):
    return (2 * nu[1] + sum(nu[2:])) if len(nu) > 1 else 0


def area(k, r, ag):
    s = set(ag)
    return r * k + sum(l for l in range(1, k) if l not in s)


if __name__ == '__main__':
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    cnt = Counter()
    for m in range(4, 11):
        for ig, big in enumerate(c10[m]):
            L = todas_las_rectas(m, big)
            for p, q in itertools.combinations(range(m), 2):
                M = recta_por(L, p, q)
                if len(M) == m:
                    continue
                for v1, v2 in ((p, q), (q, p)):
                    for L0 in L:
                        if v1 not in L0 or tuple(L0) == M:
                            continue
                        geo = geometria(m, L, v1, v2, L0)
                        K, gM, e = geo['K'], geo['gM'], geo['e_rem']
                        dem = demanda(geo['nu'])
                        HA = perfil_H_MA(geo)
                        cnt['1 area MA exacta'] += (sum(HA[1:]) == dem + e - (K - 1) * gM)
                        cnt['1 area F exacta'] += (sum(perfil_H_F(geo)[1:]) == dem + e)
                        cnt['2 e_rem >= (K-1) g_M'] += (e >= (K - 1) * gM)
                        cnt['casos'] += 1
                        k, r, ag = tablero_MA(geo)
                        if r >= 0 and geo['kA'] >= 1:
                            usados, costo = set(), 0
                            for z in sorted(geo['Z1'] + geo['Z2']):
                                y = z
                                while y in usados:
                                    y += 1
                                y = min(y, geo['kA'])
                                if y < geo['kA']:
                                    usados.add(y)
                                costo += y - z
                            cnt['3 tableros MA'] += 1
                            cnt['3 holgura MA = e_rem - (K-1) g_M - sum(phi - z)'] += (
                                area(k, r, ag) - dem == e - (K - 1) * gM - costo)
                        plan = plan_F(geo)
                        if plan is not None and geo['kA'] >= 1:
                            costo = sum((geo['kA'] - z) if plan['destino'][i] == 'guardado' else (plan['destino'][i] - z)
                                        for i, (z, t) in enumerate(plan['bajos']))
                            cnt['3 tableros F con plan'] += 1
                            cnt['3 holgura F = e_rem - sum(guardados) - sum(phi - z)'] += (
                                area(plan['k'], plan['r'], plan['agujeros']) - dem == e - costo)
    for k in sorted(cnt):
        print(k, cnt[k])

    # 4. fusion literal en las 298 parejas con |M| >= 3
    dat = json.load(open(os.path.join(AQUI, 'fallas_mt.json')))
    lit = Counter()
    for (m, ig, p, q, lm) in dat['fallas']:
        if lm < 3:
            continue
        L = todas_las_rectas(m, c10[m][ig])
        alguna = False
        for v1, v2 in ((p, q), (q, p)):
            M = recta_por(L, v1, v2)
            for L0 in L:
                if v1 in L0 and tuple(L0) != M:
                    geo = geometria(m, L, v1, v2, L0)
                    eA = geo['x2'][-1] if geo['kA'] else 0
                    alguna |= geo['gM'] <= eA + 2
        lit['parejas con alguna opcion de ancho compatible (g_M <= e_A + 2)' if alguna else 'parejas sin ninguna opcion compatible'] += 1
    print('4 fusion literal, 298 parejas con |M| >= 3:', dict(lit))

    # 5. ejemplos chicos
    for (m, ig, p, q, lm) in dat['fallas']:
        if lm >= 3:
            break
    L = todas_las_rectas(m, c10[m][ig])
    print('\n5. Ejemplo: m =', m, 'rectas largas', [R for R in L if len(R) >= 3], 'pareja', (p, q), '|M| =', lm)
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in sorted((R for R in L if v1 in R and tuple(R) != M), key=len, reverse=True):
            geo = geometria(m, L, v1, v2, L0)
            k, r, ag = tablero_MA(geo)
            ok, ch, _ = cadenas(k, r, ag, geo['nu'])
            if ok and a2_minimo(geo, ch, True) == 1:
                capas, n = capas_MA(geo, ch, 2, 3, anchas=True)
                a = [1] * m
                a[v1], a[v2] = 2, 3
                print('  MA: v1 =', v1, 'v2 =', v2, 'L_0 =', L0, 'M =', M, 'k_A =', geo['kA'], 'g_M =', geo['gM'])
                print('      saltos v1', geo['Z1'], 'saltos v2', geo['Z2'], 'tablero (k, r, agujeros)', (k, r, ag), 'nu', geo['nu'], 'cadenas', ch)
                print('      capas (composicion, grosor):', capas)
                print('      verificador:', verifica(multicomplejo_rapido(capas), hvec(m, L, a), n), '| anidamiento:', control_capas(capas))
                break
        else:
            continue
        break
    for v1, v2 in ((p, q), (q, p)):
        M = recta_por(L, v1, v2)
        for L0 in sorted((R for R in L if v1 in R and tuple(R) != M), key=len, reverse=True):
            geo = geometria(m, L, v1, v2, L0)
            plan = plan_F(geo)
            if plan is None:
                continue
            ok, ch, _ = cadenas(plan['k'], plan['r'], plan['agujeros'], geo['nu'])
            if ok:
                capas, n = capas_F(geo, plan, ch, 2, 3)
                a = [1] * m
                a[v1], a[v2] = 2, 3
                print('  F : v1 =', v1, 'v2 =', v2, 'L_0 =', L0, 'M =', M, 'k_A =', geo['kA'], 'g_M =', geo['gM'], 'rho =', plan['rho'])
                print('      saltos v1', geo['Z1'], 'saltos v2', geo['Z2'], 'tablero (k, r, agujeros)', (plan['k'], plan['r'], plan['agujeros']), 'nu', geo['nu'], 'cadenas', ch)
                print('      capas (composicion, grosor):', capas)
                print('      verificador:', verifica(multicomplejo_rapido(capas), hvec(m, L, a), n), '| anidamiento:', control_capas(capas))
                break
        else:
            continue
        break
