# Barrido propio de los lemas locales del Teorema P+ en una caja finita.
# Uso: python3 tablas.py MT MF MG MDX
#   MT : m máximo para el Lema T, el Lema O local y M1
#   MF : m máximo para el Lema F
#   MG : m máximo para el Lema G
#   MDX: m máximo para los Lemas D y X
import json
import os
import sys
import time
from collections import Counter
from itertools import product

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from lib_pmas import (Falla, exige, tipo, nombre, equis, columnas_estado, columnas_par, acceso,  # noqa
                      salida, filas_2a, enfrenta, clase_columnas, acepta, CLASE_TABLA, INF, KAPPA_G,
                      kappa, delta_q, es_flexible)


def estados(m):
    for s in range(m // 2 + 1):
        for h in range(m - 2 * s + 1):
            for nu in range(m - 2 * s - h + 1):
                yield (s, h, nu)


def disposiciones(m, s, h, nu):
    """Toda disposición del par: t, g y contenidos que llenan las zonas."""
    E = m - 2 * s - h
    for t in (0, 1):
        if t > h:
            continue
        for g in (0, 1):
            if g and (t or s < 1):
                continue
            ER = E + t + 2 * g
            for cL in range(E // 3 + 1):
                for vL in range((E - 3 * cL) // 2 + 1):
                    zL = E - 3 * cL - 2 * vL
                    vR = nu + g - vL
                    if vR < 0:
                        continue
                    for cR in range(ER // 3 + 1):
                        zR = ER - 3 * g - 3 * cR - 2 * vR
                        if zR < 0:
                            continue
                        yield t, g, (cL, vL, zL), (cR, vR, zR)


def acceso_formula(c, v, z):
    if v == 0 and z >= 1:
        return c
    if v >= 2 or (v == 1 and z >= 2):
        return c + 1
    return INF


def tabla_acceso_nota(nm, x, nu):
    """Segunda tabla de la prueba del Lema T: conjunto de accesos posibles y salida."""
    if nm in ('Z',):
        return {INF, x // 3 + 1}, x // 3
    if nm == 'Q':
        return {x // 3, x // 3 + 1, INF}, x // 3
    if nm in ('S', 'P'):
        return {x // 3}, x // 3 + 1
    if nm == 'W':
        return {x // 3}, x // 3
    a, b = (x - 1) // 3, (x - 2) // 3
    if nm == 'U-':
        if nu % 2 == 1:
            return {INF, a + 1}, a + 1
        return {INF, a + 2}, a
    if nm == 'U':
        return {a, a + 1, INF}, a
    if nm == 'U1':
        return {INF, a + 1}, a
    if nm == 'Y':
        return {b + 1}, b + 1
    if nm == 'Y1':
        return {INF, b + 1}, b + 1
    if nm == 'T':
        return {b}, b + 1
    if nm == 'F':
        return {b}, b
    if nm == 'G':
        return {INF}, None
    raise Falla('tipo', nm)


def lema_T(MT, out):
    cnt = Counter()
    for m in range(0, MT + 1):
        for st in estados(m):
            s, h, nu = st
            x = equis(m, st)
            ty = tipo(m, *st)
            prohibido = (x == 0 and nu % 2 == 1 and h == 0)
            exige((ty is None) == prohibido, 'Lema T: prohibido', m, st)
            if prohibido:
                # no hay ninguna disposición
                exige(not any(True for _ in disposiciones(m, s, h, nu)), 'prohibido con disposición', m, st)
                cnt['prohibidos'] += 1
                continue
            cnt['estados'] += 1
            if m >= 3:
                cnt['estados_m3'] += 1
            nm, t, g, Lc, Rc, kap = ty
            exige(min(Lc) >= 0 and min(Rc) >= 0, 'contenido', m, st)
            exige(Lc[1] + Rc[1] == nu + g, 'verticales', m, st)
            exige(3 * Lc[0] + 2 * Lc[1] + Lc[2] == m - 2 * s - h, 'altura L', m, st)
            exige(3 * Rc[0] + 2 * Rc[1] + Rc[2] + 3 * g == m - 2 * s - h + t + 2 * g, 'altura R', m, st)
            if t:
                exige(h >= 1 and nm in ('Q', 'U-', 'T'), 't = 1', m, st)
            if g:
                exige(t == 0 and s >= 1 and nm in ('P', 'G'), 'g = 1', m, st)
            colL, colR = columnas_estado(m, st)
            exige(enfrenta(colL, colR), 'Lema T(2): L no enfrenta a R', m, st)
            exige(kap == Lc[2] + Rc[2] - t, 'kappa', m, st)
            exige(3 * (Lc[0] + Rc[0] + g) == 2 * x - kap, 'identidad', m, st)
            if nm not in ('U-', 'W', 'F'):
                exige(kap == (2 * x) % 3, 'Lema T(3): kappa mínimo', m, st)
            exige(kap % 3 == (2 * x) % 3, 'kappa mod 3', m, st)
            # minimalidad: ninguna disposición con L frente a R tiene kappa menor
            kmin = None
            for t2, g2, L2, R2 in disposiciones(m, s, h, nu):
                cl2, cr2 = columnas_par(m, s, h, t2, g2, L2, R2)
                if enfrenta(cl2, cr2):
                    k2 = L2[2] + R2[2] - t2
                    kmin = k2 if kmin is None else min(kmin, k2)
            exige(kmin == kap, 'kappa no mínimo entre disposiciones', m, st, kmin, kap)
            cl, acc, sal = clase_columnas(m, st)
            exige(cl == CLASE_TABLA[nm], 'Lema T(4): clase', m, st, cl, nm)
            exige(acc == acceso_formula(*Lc), 'fórmula de acceso', m, st)
            accs, sal_n = tabla_acceso_nota(nm, x, nu)
            exige(acc in accs, 'tabla de acceso', m, st, nm, acc, accs)
            exige(sal == sal_n, 'tabla de salida', m, st, nm, sal, sal_n)
            if nm == 'P':
                exige(Rc[1] == 0 and Rc[2] == 0, 'P con v_R = z_R = 0')
            if nm == 'G':
                E = m - 2 * s - h
                exige(filas_2a(colR) == [3 * b for b in range(Rc[0])] + [E - 1], 'filas de R_G')
            cnt['tipo_' + nm] += 1
    out['lema_T'] = dict(cnt)
    return cnt


def lema_O_local(MO, out):
    """R_i enfrenta a L_j si y solo si sal(R_i) <= acc(L_j); la clave ordena bien;
    toda R enfrenta a L_G; R_G enfrenta a L_j si y solo si j acepta."""
    cnt = Counter()
    for m in range(0, MO + 1):
        sts = [st for st in estados(m) if tipo(m, *st) is not None]
        info = {}
        for st in sts:
            cl, acc, sal = clase_columnas(m, st)
            info[st] = (cl, acc, sal)
        for si in sts:
            cli, acci, sali = info[si]
            colRi = columnas_estado(m, si)[1]
            for sj in sts:
                clj, accj, salj = info[sj]
                colLj = columnas_estado(m, sj)[0]
                f = enfrenta(colRi, colLj)
                cnt['pares'] += 1
                if clj == 'G' and cli != 'G':
                    exige(f, 'R no enfrenta a L_G', m, si, sj)
                    cnt['R_frente_a_LG'] += 1
                if clj == 'G' and cli == 'G' and si == sj:
                    exige(not f, 'G se acepta a sí mismo', m, si)
                    cnt['G_no_se_acepta'] += 1
                if cli != 'G':
                    exige(f == (sali <= accj), 'sal/acc', m, si, sj)
                    if clj != 'G' and not (cli == 'D' and clj == 'D'):
                        ki = sali if cli == 'A' else acci + 0.5
                        kj = salj if clj == 'A' else accj + 0.5
                        if ki <= kj:
                            exige(f, 'Lema O local', m, si, sj)
                            cnt['orden_ok'] += 1
                else:
                    exige(f == acepta(m, si, sj), 'acepta')
    out['lema_O'] = dict(cnt)
    return cnt


def lema_F(MF, out):
    cnt = Counter()
    for m in range(0, MF + 1):
        ds = [st for st in estados(m) if nombre(m, st) in ('S', 'P', 'T')]
        for i1, e1 in enumerate(ds):
            for i2, e2 in enumerate(ds):
                if i2 < i1:
                    continue
                t1, t2 = nombre(m, e1), nombre(m, e2)
                for orden in ((e1, e2), (e2, e1)) if i1 != i2 else ((e1, e2),):
                    a, b = list(orden[0]), list(orden[1])
                    ta, tb = nombre(m, a), nombre(m, b)
                    k0 = kappa(m, a) + kappa(m, b)
                    par = (ta, tb)
                    if par == ('T', 'T'):
                        a[1] -= 1; b[1] += 1; esp = ('Z', 'U'); dk = (2, 2)
                    elif par in (('T', 'S'), ('T', 'P')):
                        b[2] -= 1; a[2] += 1; esp = ('U-', 'U'); dk = (1, 1)
                    elif par in (('S', 'T'), ('P', 'T')):
                        continue
                    elif par == ('S', 'S'):
                        a[2] -= 3; b[2] += 3; esp = ('Z', 'Z'); dk = (0, 0)
                    elif par == ('S', 'P'):
                        a[2] -= 3; b[2] += 3; esp = ('Z', 'Z'); dk = (0, 0)
                    elif par == ('P', 'S'):
                        continue
                    elif par == ('P', 'P'):
                        a[2] -= 1; a[0] -= 1; b[2] += 1; b[0] += 1; esp = ('Z', 'Z'); dk = (0, 0)
                    else:
                        raise Falla('par', par)
                    exige(min(a) >= 0 and min(b) >= 0 and equis(m, a) >= 0 and equis(m, b) >= 0,
                          'Lema F: x < 0', m, orden)
                    na, nb = nombre(m, a), nombre(m, b)
                    exige((na, nb) == esp, 'Lema F: tipos', m, orden, na, nb)
                    exige(k0 == dk[0] and kappa(m, a) + kappa(m, b) == dk[1], 'Lema F: kappa', m, orden)
                    cnt['F_' + ''.join(par)] += 1
                    cnt['movidas'] += 1
                cnt['pares'] += 1
    out['lema_F'] = dict(cnt)
    return cnt


def fila_G(m, ej):
    sj, hj, nj = ej
    xj = equis(m, ej)
    if sj >= 1:
        return 'T4'
    if nj >= 2 and not (hj == 0 and nj == 2 and xj % 3 == 0):
        return 'T1'
    if hj == 0 and nj == 2 and xj % 3 == 0:
        return 'acepta'
    if nj == 1 and xj % 3 == 2:
        return 'T2'
    if nj == 0 and xj % 3 == 2:
        return 'T3'
    if nj == 0 and xj % 3 == 1:
        return 'T3' if hj >= 2 else 'T5'
    if nj == 1 and xj % 3 == 1:
        return 'TC' if hj >= 1 else 'T5'
    if nj == 1 and xj % 3 == 0:
        return 'T3' if hj >= 2 else ('T5' if hj == 1 else 'T2')
    if nj == 0 and xj % 3 == 0:
        return 'acepta'
    return None


def aplica_G(mov, eG, ej):
    eG, ej = list(eG), list(ej)
    if mov == 'T4':
        ej[0] -= 1; eG[0] += 1
    elif mov == 'T1':
        ej[2] -= 2; eG[2] += 2
    elif mov == 'T2':
        ej[2] -= 1; eG[2] += 1
    elif mov == 'T3':
        ej[1] -= 1; eG[1] += 1
    elif mov == 'T5':
        eG[0] -= 1; ej[0] += 1
    elif mov == 'TC':
        ej[1] -= 1; eG[1] += 1; eG[0] -= 1; ej[0] += 1
    return eG, ej


ESP_G = {('T2', 'Y1'): ('U1', 'Z'), ('T3', 'T'): ('U', 'Z'), ('T3', 'U'): ('U', 'T'),
         ('T5', 'U'): ('U', 'T'), ('T5', 'U1'): ('U', 'Y1'), ('T3', 'Q'): ('U', 'U-'),
         ('T5', 'Q'): ('U', 'U-'), ('T2', 'W'): ('U1', 'U')}


def lema_G(MG, out):
    cnt = Counter()
    for m in range(0, MG + 1):
        sts = [st for st in estados(m) if tipo(m, *st) is not None]
        gs = [st for st in sts if nombre(m, st) == 'G']
        fl = [st for st in sts if es_flexible(st)]
        for eG in gs:
            for ej in fl:
                cnt['casos'] += 1
                ac = acepta(m, eG, ej)
                if ac:
                    cnt['j_acepta'] += 1
                mov = fila_G(m, ej)
                exige(mov is not None, 'Lema G: sin fila', m, ej)
                cnt['fila_' + mov] += 1
                if mov == 'acepta':
                    exige(ac, 'Lema G: la fila dice acepta y no acepta', m, eG, ej)
                    continue
                tj = nombre(m, ej)
                if not ac:
                    cnt['no_acepta_' + mov] += 1
                    cnt['no_acepta_%s_%s' % (mov, tj)] += 1
                k0 = kappa(m, eG) + kappa(m, ej)
                nG, nj = aplica_G(mov, eG, ej)
                exige(min(nG) >= 0 and min(nj) >= 0 and equis(m, nG) >= 0 and equis(m, nj) >= 0,
                      'Lema G: x < 0', m, eG, ej, mov)
                exige(tipo(m, *nG) is not None and tipo(m, *nj) is not None, 'Lema G: prohibido', m, eG, ej)
                tG2, tj2 = nombre(m, nG), nombre(m, nj)
                k1 = kappa(m, nG) + kappa(m, nj)
                exige(k1 <= k0, 'Lema G: kappa sube', m, eG, ej, mov, tj, tj2)
                exige(tj2 != 'G', 'Lema G: j queda G', m, eG, ej, mov)
                exige(CLASE_TABLA[tG2] == 'A', 'Lema G: G queda D o G', m, eG, ej, mov, tG2)
                if mov in ('T4', 'T1'):
                    exige(tG2 == 'Z', 'Lema G: G queda Z', m, eG, ej, mov)
                    exige(kappa(m, nj) - kappa(m, ej) in (1, -2), 'Lema G: salto de kappa_j', m, ej, mov)
                    exige(k1 - k0 in (0, -3), 'Lema G: suma', m, ej, mov)
                elif mov == 'TC':
                    exige(tj == 'U-' and tG2 == 'Z' and tj2 == ('Q' if ej[1] >= 2 else 'P'), 'TC', m, ej, tj2)
                    exige(k0 == 0 and k1 == 0, 'TC kappa')
                else:
                    exige(ESP_G[(mov, tj)] == (tG2, tj2), 'Lema G: tipos', m, eG, ej, mov, tj, tG2, tj2)
                    exige(k0 == KAPPA_G[(mov, tj)] and k1 == k0, 'Lema G: kappa', m, eG, ej, mov)
                cnt['mov_' + mov] += 1
                cnt['mov_%s_%s' % (mov, tj)] += 1
                if ac:
                    cnt['movida_con_aceptante_' + mov] += 1
    out['lema_G'] = dict(cnt)
    return cnt


def M1(MT, out):
    cnt = Counter()
    for m in range(0, MT + 1):
        gs = [st for st in estados(m) if nombre(m, st) == 'G']
        for e1 in gs:
            for e2 in gs:
                a = [e1[0] - 1, e1[1], e1[2]]
                b = [e2[0] + 1, e2[1], e2[2]]
                exige(equis(m, b) >= 0, 'M1 x', m, e1, e2)
                exige(nombre(m, a) == 'U' and nombre(m, b) == 'Z', 'M1 tipos', m, e1, e2)
                exige(kappa(m, a) + kappa(m, b) == 2, 'M1 kappa')
                cnt['pares_ordenados'] += 1
                if e1 <= e2:
                    cnt['pares_no_ordenados'] += 1
    out['M1'] = dict(cnt)
    return cnt


def puntos(m, xmax):
    out = []
    for k in range(m // 2 + 1):
        for h in range(m + 1):
            for v in range(m // 2 + 1):
                r = m - h - 2 * k - 2 * v
                if r < 0:
                    continue
                for x in ([r // 3] if xmax else range(r // 3 + 1)):
                    out.append((k, h, v, x))
    return out


def lemas_DX(MDX, out, xmax):
    cnt = Counter()
    tag = 'xmax' if xmax else 'todo_x'
    for m in range(0, MDX + 1):
        P = puntos(m, xmax)
        cl = {}
        for q in P:
            cl.setdefault((q[0] % 2, q[1] % 2), []).append(q)
        # Lema D: parejas regulares
        for c, lst in cl.items():
            for i1 in range(len(lst)):
                for i2 in range(i1, len(lst)):
                    q1, q2 = lst[i1], lst[i2]
                    st = ((q1[0] + q2[0]) // 2, (q1[1] + q2[1]) // 2, q1[2] + q2[2])
                    D = delta_q(m, q1) + delta_q(m, q2)
                    x = equis(m, st)
                    exige(2 * x - 3 * (q1[3] + q2[3]) == D, 'Dtilde regular')
                    ty = tipo(m, *st)
                    exige(ty is not None, 'Lema D: prohibido', m, q1, q2)
                    exige(ty[5] <= D, 'Lema D: kappa > D', m, q1, q2, ty[0])
                    cnt['regulares'] += 1
        # Lema X (1) y (2): cada pareja cruzada con cada rol
        cruz = []
        for ca, cb in (((1, 1), (1, 0)), ((0, 1), (0, 0))):
            for q1 in cl.get(ca, []):
                for q2 in cl.get(cb, []):
                    s = (q1[0] + q2[0]) // 2
                    Hs = q1[1] + q2[1]
                    nu = q1[2] + q2[2]
                    D = delta_q(m, q1) + delta_q(m, q2)
                    X = q1[3] + q2[3]
                    res = {}
                    for rol, hh, corr in (('piso', (Hs - 1) // 2, 1), ('techo', (Hs + 1) // 2, -1)):
                        st = (s, hh, nu)
                        x = equis(m, st)
                        exige(x >= 0, 'x cruzado', m, q1, q2, rol)
                        Dt = 2 * x - 3 * X
                        exige(Dt == D + corr, 'Dtilde cruzado', m, q1, q2, rol)
                        ty = tipo(m, *st)
                        exige(ty is not None, 'Lema X: prohibido', m, q1, q2, rol)
                        if rol == 'piso':
                            exige(ty[5] <= Dt, 'Lema X(1)', m, q1, q2)
                        elif ty[5] > Dt:
                            exige(D == 0 and nu == 0, 'Lema X(2)', m, q1, q2)
                            cnt['techo_excede'] += 1
                        res[rol] = (st, ty[5], Dt)
                        cnt['cruzado_rol'] += 1
                    cruz.append((ca == (1, 1), q1, q2, res))
        # Lema X (3): toda combinación de una pareja A y una pareja B con doble falla
        As = [c for c in cruz if c[0]]
        Bs = [c for c in cruz if not c[0]]
        # solo importan las que pueden fallar como techo
        Af = [c for c in As if c[3]['techo'][1] > c[3]['techo'][2]]
        Bf = [c for c in Bs if c[3]['techo'][1] > c[3]['techo'][2]]
        for ca_ in Af:
            for cb_ in Bf:
                rA, rB = ca_[3], cb_[3]
                f0 = rA['techo'][1] + rB['piso'][1] > rA['techo'][2] + rB['piso'][2]
                f1 = rA['piso'][1] + rB['techo'][1] > rA['piso'][2] + rB['techo'][2]
                if f0 and f1:
                    stA = (rA['techo'][0][0] - 1, rA['techo'][0][1], rA['techo'][0][2])
                    stB = (rB['piso'][0][0] + 1, rB['piso'][0][1], rB['piso'][0][2])
                    exige(min(stA) >= 0 and equis(m, stB) >= 0, 'Lema X(3): x', m)
                    exige(nombre(m, stA) == 'Z' and nombre(m, stB) == 'Z', 'Lema X(3): tipos', m,
                          ca_[1:3], cb_[1:3])
                    exige(rA['techo'][2] + rB['piso'][2] >= 0, 'Lema X(3): holgura')
                    cnt['doble_falla'] += 1
        # combinaciones totales de parejas A y B (sin construir la lista completa)
        cnt['combinaciones_AB'] += len(As) * len(Bs)
    out['lemas_DX_' + tag] = dict(cnt)
    return cnt


def main():
    MT, MF, MG, MDX = map(int, sys.argv[1:5])
    out = {}
    t0 = time.time()
    for nom, f, M in (('Lema T', lema_T, MT), ('M1', M1, MT), ('Lema F', lema_F, MF),
                      ('Lema G', lema_G, MG), ('Lema O local', lema_O_local, min(MT, 24))):
        c = f(M, out)
        print('%s (m <= %d): %s  [%.0f s]' % (nom, M, json.dumps(dict(sorted(c.items()))), time.time() - t0),
              flush=True)
    for xmax in (True, False):
        c = lemas_DX(MDX, out, xmax)
        print('Lemas D y X (m <= %d, %s): %s  [%.0f s]' % (MDX, 'x máximo' if xmax else 'todo x',
                                                        json.dumps(dict(sorted(c.items()))), time.time() - t0),
              flush=True)
    print('SIN FALLAS')


if __name__ == '__main__':
    main()
