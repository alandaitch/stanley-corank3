#!/usr/bin/env python3
"""Algoritmo D original con los chequeos del Lema 2 del informe. Codigo propio del revisor.

El Lema 2 afirma lo mismo para D y para D'. Este motor controla la parte de D.
No controla el orden de los restos de D: eso es el Teorema B.
"""
from math import comb

from dprima import Violacion, perfil, cuantas_mayores


def corre_D(K, k, big, estrategia=0, rng=None, cuenta=None, perfil_dado=None):
    """Corre D original. Chequea (3), (4), los cargos y la cota por reserva en cada ronda."""
    d = perfil_dado if perfil_dado is not None else perfil(K, k, big)
    A, J, R, b = d['A'], d['J'], d['R'], d['b']
    assert 1 <= J <= min(K - 2, k - 1)
    nu = R[:J + 1]
    libres = [k] * K + list(range(k - 1, 0, -1))
    p = J
    W = 0            # desperdicio real
    Tw = 0
    res = []         # [largo, cargos, ronda elegida, cargos antes, tope]
    por_largo = {}
    ronda = 0
    orden_roto = False

    def V(cond, msg):
        if not cond:
            raise Violacion("D original: %s | K=%d k=%d big=%s ronda=%d p=%d nu=%s libres=%s"
                            % (msg, K, k, big, ronda, p, nu[1:], libres))

    def C(nombre):
        if cuenta is not None:
            cuenta[nombre] = cuenta.get(nombre, 0) + 1

    while any(nu):
        ronda += 1
        m = len(libres)
        z = len(res)
        dem = 2 * nu[1] + sum(nu[2:])
        area = sum(libres)
        V(dem + b == area + W, "(3)")
        V(z <= J - p, "z <= J - p")
        V(Tw <= k // 2, "suma de u0-u1 <= piso(k/2)")
        X = Xp = carg = 0
        for l, r in enumerate(res, 1):
            g = cuantas_mayores(libres, r[0])
            X += g
            Xp += min(g, p)
            carg += r[1]
            V(r[1] + min(g, p) <= J - l, "cota por reserva")
            if r[2] is None:
                if g <= p:
                    r[2], r[3], r[4] = ronda, r[1], g
                    V(r[1] <= z - l, "cargos antes de la ronda elegida")
            else:
                V((r[1] - r[3]) + g <= r[4], "cargos posteriores + pares <= p'")
        V(W <= Tw + carg, "W <= Tw + cargos")
        V(W + Xp <= k // 2 + comb(J, 2) - comb(p, 2), "W + X'")
        C('D: cota de desperdicio')
        if m and libres[0] < k:
            V(area == comb(m + 1, 2) + X, "(4)")
        if m <= p:
            V(not (m and libres[0] == k), "ronda fallida con fila de largo k")
            V(W + X <= k // 2 + comb(J, 2) - comb(p, 2), "W + X en ronda fallida")
            V(dem <= p + k // 2 + comb(J, 2) - b, "demanda en ronda fallida")
            C('D: ronda fallida')
            return dict(estado='sin_fp', rondas=ronda, orden_roto=orden_roto)
        fp = libres[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= libres[q + 1]:
            q += 1
        if q > 0:
            V(libres[0] - libres[1] <= (u[0] - u[1]) + (libres[0] - u[0]), "f0 - f1 <= (u0-u1) + (f0-u0)")
            Tw += u[0] - u[1]
            W += libres[0] - libres[1]
            falta = libres[0] - u[0]
            if falta > 0:
                cand = [r for r in res if fp < r[0] < libres[0]]
                V(len(cand) >= falta, "existen f_0 - u_0 reservas intermedias")
                V(all(r[2] is not None for r in cand), "reserva sobre f_p sin ronda elegida")
                C('D: reservas intermedias')
                if estrategia == 1:
                    cand = cand[::-1]
                elif estrategia == 2:
                    rng.shuffle(cand)
                for r in cand[:falta]:
                    r[1] += 1
            for i in range(1, q + 1):
                nu[i] -= libres[i]
            del libres[:q + 1]
        if not all(nu[j - 1] > nu[j] for j in range(q + 2, p + 1) if nu[j] > 0):
            orden_roto = True
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v == 0:
                continue
            for _ in range(2 if i == 1 else 1):
                j = cuantas_mayores(libres, v - 1) - 1
                if j < 0:
                    return dict(estado='sin_fila', rondas=ronda, orden_roto=orden_roto)
                w = libres[j]
                for t in range(v, w):
                    V(t in por_largo, "cada largo de [v,w) es una reserva anterior")
                    if i >= 2:
                        res[por_largo[t]][1] += 1
                W += w - v
                del libres[j]
                res.append([w, 0, None, 0, 0])
                if w < k:
                    por_largo[w] = len(res) - 1
            nu[i] = 0
        p = q
    return dict(estado='ok', rondas=ronda, orden_roto=orden_roto)


def d_simple(K, k, big):
    """D original sin chequeos. Devuelve (estado, cadenas) con el formato de dprima_simple."""
    J = max(big) - 1
    nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
    libres = [k] * K + list(range(k - 1, 0, -1))
    p = J
    cadenas = []
    while any(nu):
        q = 0
        while q < p and q + 1 < len(libres) and nu[q + 1] >= libres[q + 1]:
            q += 1
        cad = []
        if q > 0:
            cad.append((1, libres[1], (libres[0], libres[1])))
            for i in range(2, q + 1):
                cad.append((i, libres[i], (libres[i],)))
            for i in range(1, q + 1):
                nu[i] -= libres[i]
            del libres[:q + 1]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v == 0:
                continue
            filas = []
            for _ in range(2 if i == 1 else 1):
                j = cuantas_mayores(libres, v - 1) - 1
                if j < 0:
                    return 'sin_fila', cadenas
                filas.append(libres[j])
                del libres[j]
            cad.append((i, v, tuple(filas)))
            nu[i] = 0
        cadenas.append(cad)
        p = q
    return 'ok', cadenas
