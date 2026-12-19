# Controles negativos: rompen una regla de la construcción y juzgan la
# cuadrícula solo con las reglas locales para todo w >= a.
# Uso: python3 controles.py N:MMAX [N:MMAX ...]   (perfiles con x máximo, m de 1 a MMAX)
import json
import os
import sys
import time
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from lib_pmas import (tipo, nombre, equis, kappa, columnas_par, columnas_estado, clase_columnas,  # noqa
                      acepta, enfrenta, verifica, parejas_por_clase, delta_q, es_flexible, CLASE_TABLA,
                      A2, Z, Falla)
from recorrido import perfiles  # noqa: E402


class NoSigue(Exception):
    pass


def libre(n, m, pts, rota):
    """La construcción sin aserciones, con una regla rota. Devuelve la cuadrícula
    o lanza NoSigue si la construcción no puede seguir (estado prohibido, x < 0
    o menos ternas que V3)."""
    p = n // 2
    C = sum(q[0] for q in pts) // 2
    H = sum(q[1] for q in pts) // 2
    V = sum(q[2] for q in pts)
    V3 = sum(q[3] for q in pts)
    regulares, cruz = parejas_por_clase(pts, 'orden', None)
    est = []
    for i1, i2 in regulares:
        q1, q2 = pts[i1], pts[i2]
        est.append([(q1[0] + q2[0]) // 2, (q1[1] + q2[1]) // 2, q1[2] + q2[2]])
    if cruz:
        (a1, a2), (b1, b2) = cruz
        qa1, qa2, qb1, qb2 = pts[a1], pts[a2], pts[b1], pts[b2]
        sA, HA, nA = (qa1[0] + qa2[0]) // 2, qa1[1] + qa2[1], qa1[2] + qa2[2]
        sB, HB, nB = (qb1[0] + qb2[0]) // 2, qb1[1] + qb2[1], qb1[2] + qb2[2]
        XA = qa1[3] + qa2[3]
        XB = qb1[3] + qb2[3]
        ops = []
        for op in (0, 1):
            hA = (HA + 1) // 2 if op == 0 else (HA - 1) // 2
            hB = (HB - 1) // 2 if op == 0 else (HB + 1) // 2
            stA, stB = [sA, hA, nA], [sB, hB, nB]
            DtA = 2 * equis(m, stA) - 3 * XA
            DtB = 2 * equis(m, stB) - 3 * XB
            falla = kappa(m, stA) + kappa(m, stB) > DtA + DtB
            ops.append((stA, stB, falla))
        if not ops[0][2]:
            stA, stB = ops[0][0], ops[0][1]
        elif not ops[1][2]:
            stA, stB = ops[1][0], ops[1][1]
        else:
            stA, stB = ops[0][0], ops[0][1]
            if rota != 'sin_X3':
                stA = [stA[0] - 1, stA[1], stA[2]]
                stB = [stB[0] + 1, stB[1], stB[2]]
            else:
                rota_usada.add(rota)
        est += [stA, stB]

    def nm(st):
        return nombre(m, st)

    def de(cl):
        return [i for i, st in enumerate(est) if CLASE_TABLA[nm(st)] == cl]

    if rota != 'sin_M1':
        while len(de('G')) >= 2:
            i1, i2 = de('G')[:2]
            est[i1][0] -= 1; est[i2][0] += 1
    elif len(de('G')) >= 2:
        rota_usada.add(rota)

    def fusiones():
        while len(de('D')) >= 2:
            i1, i2 = de('D')[:2]
            e1, e2 = est[i1], est[i2]
            t1, t2 = nm(e1), nm(e2)
            if (t1, t2) == ('T', 'T'):
                e1[1] -= 1; e2[1] += 1
            elif 'T' in (t1, t2) and t1 != t2:
                eT, eO = (e1, e2) if t1 == 'T' else (e2, e1)
                eO[2] -= 1; eT[2] += 1
            elif (t1, t2) == ('S', 'S'):
                e1[2] -= 3; e2[2] += 3
            elif set((t1, t2)) == {'S', 'P'}:
                eS, eP = (e1, e2) if t1 == 'S' else (e2, e1)
                eS[2] -= 3; eP[2] += 3
            else:
                e1[2] -= 1; e1[0] -= 1; e2[2] += 1; e2[0] += 1

    if rota != 'sin_F':
        fusiones()
    elif len(de('D')) >= 2:
        rota_usada.add(rota)
    gs = de('G')
    if gs and rota != 'sin_G':
        iG = gs[0]
        if not any(acepta(m, est[iG], est[i]) for i in range(p) if i != iG):
            j = [i for i in range(p) if es_flexible(est[i])][0]
            eG, ej = est[iG], est[j]
            sj, hj, nj = ej
            xj = equis(m, ej)
            if sj >= 1:
                ej[0] -= 1; eG[0] += 1
            elif nj >= 2:
                ej[2] -= 2; eG[2] += 2
            elif nj == 1 and xj % 3 == 2:
                ej[2] -= 1; eG[2] += 1
            elif nj == 0 and (xj % 3 == 2 or hj >= 2):
                ej[1] -= 1; eG[1] += 1
            elif nj == 0:
                eG[0] -= 1; ej[0] += 1
            elif xj % 3 == 1 and hj >= 1:
                ej[1] -= 1; eG[1] += 1; eG[0] -= 1; ej[0] += 1
            elif xj % 3 == 1 or hj == 1:
                eG[0] -= 1; ej[0] += 1
            elif hj >= 2:
                ej[1] -= 1; eG[1] += 1
            else:
                ej[2] -= 1; eG[2] += 1
            if rota != 'sin_F':
                fusiones()
    elif gs:
        if not any(acepta(m, est[gs[0]], est[i]) for i in range(p) if i != gs[0]):
            rota_usada.add(rota)
    for st in est:
        if min(st) < 0 or equis(m, st) < 0 or tipo(m, *st) is None:
            raise NoSigue('estado')
    gs = de('G')

    def clave(i):
        cl, acc, sal = clase_columnas(m, est[i])
        if rota == 'orden_salida':
            return sal if sal is not None else acc
        if cl == 'D':
            return acc + 0.5
        return sal if sal is not None else acc

    sinG = [i for i in range(p) if not gs or i != gs[0]]
    sinG.sort(key=clave)
    orden = list(sinG)
    if rota == 'orden_salida' and any(CLASE_TABLA[nm(est[i])] == 'D' for i in sinG):
        orden_ok = sorted(sinG, key=lambda i: (clase_columnas(m, est[i])[2] if CLASE_TABLA[nm(est[i])] == 'A'
                                               else clase_columnas(m, est[i])[1] + 0.5))
        if orden_ok != orden:
            rota_usada.add(rota)
    if gs:
        iG = gs[0]
        if rota == 'G_al_final':
            orden.append(iG)
            rota_usada.add(rota)
        else:
            pos = [r for r, i in enumerate(orden) if acepta(m, est[iG], est[i])]
            if not pos:
                orden.append(iG)   # sin aceptante: va al final
            else:
                orden.insert(pos[0], iG)
    # disposición
    s_, h_, t_, g_, c_, v_, z_, gam = [], [], [], [], [], [], [], []
    for i in orden:
        ty = tipo(m, *est[i])
        s_.append(est[i][0]); h_.append(est[i][1]); t_.append(ty[1]); g_.append(ty[2])
        c_ += [ty[3][0], ty[4][0]]; v_ += [ty[3][1], ty[4][1]]; z_ += [ty[3][2], ty[4][2]]
        gam += [0, ty[2]]
    Tmax = sum(c_) + sum(gam)
    falta = Tmax - V3
    if falta < 0:
        raise NoSigue('cuenta')
    cols = list(range(n))
    if rota == 'quita_derecha':
        cols.reverse()
        if falta > 0:
            rota_usada.add(rota)
    for j in cols:
        if falta == 0:
            break
        if j == n - 1 and gam[j] and rota != 'ultima_ternas_primero':
            gam[j] = 0; g_[j // 2] = 0; z_[j] += 1; v_[j - 1] -= 1; z_[j - 1] += 2; falta -= 1
        elif j == n - 1 and gam[j] and rota == 'ultima_ternas_primero' and c_[j] > 0:
            rota_usada.add(rota)
        while falta > 0 and c_[j] > 0:
            c_[j] -= 1; z_[j] += 3; falta -= 1
        if falta > 0 and gam[j]:
            if v_[j - 1] < 1:
                raise NoSigue('vertical')
            gam[j] = 0; g_[j // 2] = 0; z_[j] += 1; v_[j - 1] -= 1; z_[j - 1] += 2; falta -= 1
    d = []
    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        colL, colR = columnas_par(m, s_[k], h_[k], t_[k], g_[k], (c_[L], v_[L], z_[L]), (c_[R], v_[R], z_[R]))
        d += [colL, colR]
    return d


rota_usada = set()


def main():
    rangos = [tuple(map(int, a.split(':'))) for a in sys.argv[1:]]
    controles = ['ninguno', 'sin_X3', 'sin_M1', 'sin_F', 'sin_G', 'G_al_final', 'orden_salida',
                 'quita_derecha', 'ultima_ternas_primero']
    res = {c: Counter() for c in controles}
    ejemplos = {}
    t0 = time.time()
    for n, mmax in rangos:
        for m in range(1, mmax + 1):
            for pts in perfiles(n, m, cota=True, xmax=True):
                for c in controles:
                    rota_usada.clear()
                    try:
                        d = libre(n, m, pts, c)
                        mal = bool(verifica(d)) or any(d[j][i] == A2 and d[j + 1][i] == Z
                                                       for j in range(n - 1) for i in range(m))
                        motivo = 'reglas' if mal else None
                    except NoSigue as e:
                        mal, motivo = True, str(e)
                    except Falla as e:
                        mal, motivo = True, 'estructura'
                    afect = (c == 'ninguno') or (c in rota_usada)
                    if afect:
                        res[c]['afectados'] += 1
                        if mal:
                            res[c]['fallan'] += 1
                            res[c]['motivo_' + motivo] += 1
                            if c not in ejemplos:
                                ejemplos[c] = (n, m, pts)
        print('n %d listo [%.0f s]' % (n, time.time() - t0), flush=True)
    for c in controles:
        print('%-22s %s' % (c, json.dumps(dict(res[c]))))
    print('EJEMPLOS', json.dumps(ejemplos))


if __name__ == '__main__':
    main()
