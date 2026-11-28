#!/usr/bin/env python3
"""Motor propio del algoritmo D' (informe.md, seccion 2).

Revisor adversario del Teorema A. Codigo independiente de controles/.
Cada chequeo cita la afirmacion del informe que controla.

Datos: K, k y la lista `big` de valores m_L >= 2 (rectas secundarias de 3 puntos o mas).
La cantidad de rectas con m_L = 1 sale de la identidad de area del Lema 1.
"""
from math import comb


class Violacion(Exception):
    """Falla una afirmacion mecanica de la prueba. Es un hallazgo real."""


# ---------------------------------------------------------------- perfil

def perfil(K, k, big):
    """Calcula A, J, R_i, beta_i y b. Usa la identidad de area para b."""
    A = K * k + comb(k, 2)
    J = max(big) - 1
    R = [0] * (J + 2)
    beta = [0] * (J + 2)
    for i in range(1, J + 1):
        R[i] = sum(m - i for m in big if m > i)
        beta[i] = sum(1 for m in big if m > i)
    unos = A - sum(comb(m + 1, 2) for m in big)
    b = len(big) + unos
    assert b == A - (2 * R[1] + sum(R[2:J + 1]))
    beta[0] = b
    return dict(A=A, J=J, R=R, beta=beta, b=b, unos=unos)


def chat(k, Ri, i):
    """Mayor c >= 0 con c = 0 o k + c + (i+1) C(c,2) <= R_i. Cota de vida del Lema 3."""
    c = 0
    while k + (c + 1) + (i + 1) * comb(c + 1, 2) <= Ri:
        c += 1
    return c


def hipotesis(K, k, big, d=None):
    """Evalua las conclusiones del Lema 1 sobre datos numericos."""
    if d is None:
        d = perfil(K, k, big)
    J, R, beta, b = d['J'], d['R'], d['beta'], d['b']
    h = {}
    h['F3'] = J <= min(K - 2, k - 1)
    h['F1'] = d['unos'] >= 0
    # (1) para todo i entre 1 y J
    h['c1'] = all(R[i] - k <= comb(beta[i], 2) - i * beta[i] for i in range(1, J + 1))
    # (2)
    h['c2'] = b >= k // 2 + comb(J, 2) + J
    # forma minima que usa el Lema 3: la cota de vida queda debajo de beta_(i-1)
    h['min3'] = all(chat(k, R[i], i) < beta[i - 1] for i in range(2, J + 1))
    return h


# ---------------------------------------------------------------- listas decrecientes

def cuantas_mayores(libres, x):
    """Cantidad de filas libres con largo > x. La lista es decreciente."""
    lo, hi = 0, len(libres)
    while lo < hi:
        mid = (lo + hi) // 2
        if libres[mid] > x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ---------------------------------------------------------------- D' sin instrumentos

def dprima_simple(K, k, big):
    """D' tal como lo define la seccion 2. Sin chequeos.

    Devuelve (estado, cadenas). Cada cadena es una lista de (nivel, etiqueta, filas).
    estado: 'ok', 'sin_fp' (falta f_p) o 'sin_fila' (una salida no encuentra fila).
    """
    J = max(big) - 1
    nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
    libres = [k] * K + list(range(k - 1, 0, -1))
    p = J
    cadenas = []
    while any(nu):                                   # paso 1
        if len(libres) <= p:
            return 'sin_fp', cadenas
        fp = libres[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]   # paso 2
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:                                    # paso 3
            cad.append((1, u[1], (libres[0], libres[1])))
            for i in range(2, q + 1):
                cad.append((i, u[i], (libres[i],)))
            for i in range(1, q + 1):
                nu[i] -= u[i]
            del libres[:q + 1]
        for i in range(q + 1, p + 1):                # paso 4
            v = nu[i]
            if v == 0:
                continue
            filas = []
            for _ in range(2 if i == 1 else 1):
                j = cuantas_mayores(libres, v - 1) - 1
                if j < 0:
                    cadenas.append(cad)
                    return 'sin_fila', cadenas
                filas.append(libres[j])
                del libres[j]
            cad.append((i, v, tuple(filas)))
            nu[i] = 0
        cadenas.append(cad)                          # paso 5
        p = q
    return 'ok', cadenas


# ---------------------------------------------------------------- D' con instrumentos

def perfil_libre(K, k, R):
    """Perfil con necesidades arbitrarias R_1..R_J. No vienen de rectas. b sale del area."""
    A = K * k + comb(k, 2)
    J = len(R)
    RR = [0] + list(R) + [0]
    beta = [0] * (J + 2)
    for i in range(1, J + 1):
        beta[i] = RR[i] - RR[i + 1]
    b = A - (2 * RR[1] + sum(RR[2:J + 1]))
    beta[0] = b
    return dict(A=A, J=J, R=RR, beta=beta, b=b, unos=None)


def corre(K, k, big, estrategia=0, rng=None, cuenta=None, perfil_dado=None):
    """Corre D' y chequea en cada ronda las afirmaciones de los Lemas 2 y 3 y de la Proposicion 4.

    estrategia: como elegir las reservas que reciben cargos regulares.
      0 = menor numero, 1 = mayor numero, 2 = al azar (pide rng).
    cuenta: dict opcional. Suma cuantas veces se evaluo cada chequeo con contenido.
    Lanza Violacion si falla una afirmacion mecanica de la prueba.
    """
    d = perfil_dado if perfil_dado is not None else perfil(K, k, big)
    A, J, R, beta, b = d['A'], d['J'], d['R'], d['beta'], d['b']
    assert 1 <= J <= min(K - 2, k - 1), "el motor pide (F3)"
    nu = R[:J + 1]
    libres = [k] * K + list(range(k - 1, 0, -1))
    p = J
    W = 0
    Tw = 0
    # reserva: [largo, cargos, ronda elegida, cargos antes, tope de filas mayores]
    res = []
    por_largo = {}
    cc = [0] * (J + 2)
    contadas = [[] for _ in range(J + 2)]      # ofertas u_i de las rondas contadas del nivel i
    chats = [0, 0] + [chat(k, R[i], i) for i in range(2, J + 1)]
    cadenas = []
    notas = []
    ronda = 0

    def V(cond, msg):
        if not cond:
            raise Violacion("%s | K=%d k=%d big=%s ronda=%d p=%d nu=%s libres=%s reservas=%s"
                            % (msg, K, k, big, ronda, p, nu[1:], libres, [r[:2] for r in res]))

    def C(nombre, veces=1):
        if cuenta is not None:
            cuenta[nombre] = cuenta.get(nombre, 0) + veces

    def H(nombre, holgura):
        # guarda la holgura minima vista en una cota
        if cuenta is not None:
            nombre = 'min ' + nombre
            if holgura < cuenta.get(nombre, 10 ** 9):
                cuenta[nombre] = holgura

    while any(nu):
        ronda += 1
        m = len(libres)
        z = len(res)
        dem = 2 * nu[1] + sum(nu[2:])
        area = sum(libres)
        # (3) identidad de area con el desperdicio de la formula
        V(dem + b == area + W, "(3)")
        C('(3)')
        V(z <= J - p, "z <= J - p")
        V(Tw <= k // 2, "suma de u0-u1 <= piso(k/2)")
        # cota por reserva
        X = Xp = carg = 0
        for l, r in enumerate(res, 1):
            g = cuantas_mayores(libres, r[0])
            X += g
            Xp += min(g, p)
            carg += r[1]
            V(r[1] + min(g, p) <= J - l, "cota por reserva: cargos + min(g,p) <= J - l")
            C('cota por reserva')
            H('holgura cota por reserva', J - l - r[1] - min(g, p))
            if r[2] is None:
                if g <= p:
                    r[2], r[3], r[4] = ronda, r[1], g
                    V(r[1] <= z - l, "cargos antes de la ronda elegida <= z' - l")
                    C('ronda elegida')
            else:
                V((r[1] - r[3]) + g <= r[4], "cargos posteriores + pares <= p'")
                C('cargos posteriores')
        V(W == Tw + carg, "W = Tw + cargos")
        cota = sum(J - l for l in range(1, z + 1))
        V(cota <= comb(J, 2) - comb(p, 2), "suma de J-l <= C(J,2)-C(p,2)")
        V(W + Xp <= Tw + cota, "W + X' <= Tw + suma de J-l")
        V(W + Xp <= k // 2 + comb(J, 2) - comb(p, 2), "W + X' <= piso(k/2)+C(J,2)-C(p,2)")
        if z:
            C('cota de desperdicio con reservas')
            H('holgura W + X\'', k // 2 + comb(J, 2) - comb(p, 2) - W - Xp)
        # (4)
        if m and libres[0] < k:
            V(area == comb(m + 1, 2) + X, "(4)")
            C('(4)')
        # Lema 3: diferencia exacta y cota de vida
        for i in range(2, p + 1):
            V(nu[i - 1] - nu[i] == beta[i - 1] - cc[i], "diferencia exacta beta_(i-1) - c")
            V(cc[i] <= chats[i], "c <= cota de vida")
            if cc[i] >= 1:
                V(R[i] - nu[i] >= k + cc[i] + (i + 1) * comb(cc[i], 2), "suma de etiquetas contadas")
                # cota de vida por etiqueta: faltan d rondas contadas, con esa incluida
                c = cc[i]
                V(all(contadas[i][a] >= 1 + (i + 1) * (c - 1 - a) for a in range(c)),
                  "u_i >= 1 + (i+1)(d-1)")
                C('lema 3 con c>=1')
                H('holgura c < beta_(i-1) con c>=1', beta[i - 1] - cc[i] - 1)
            H('holgura c < beta_(i-1)', beta[i - 1] - cc[i] - 1)
        lema3 = all(nu[i - 1] > nu[i] for i in range(2, p + 1) if nu[i] > 0)
        C('lema 3', sum(1 for i in range(2, p + 1) if nu[i] > 0))
        if not lema3:
            notas.append('lema3')
        # Lema 2: existencia de f_p
        if m <= p:
            V(not (m and libres[0] == k), "ronda fallida con fila libre de largo k")
            V(all(r[2] is not None for r in res), "ronda fallida: existe la ronda elegida")
            V(area == comb(m + 1, 2) + X, "(4) en ronda fallida")
            V(W + X <= k // 2 + comb(J, 2) - comb(p, 2), "W + X en ronda fallida")
            V(dem <= p + k // 2 + comb(J, 2) - b, "demanda en ronda fallida")
            C('ronda fallida')
            H('holgura demanda en ronda fallida', p + k // 2 + comb(J, 2) - b - dem)
            return dict(estado='sin_fp', cadenas=cadenas, notas=notas, rondas=ronda, W=W, Tw=Tw, d=d)
        fp = libres[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        for i in range(p + 1):
            V(u[i] <= libres[i], "u_i <= f_i")
        for i in range(p):
            dif = u[i] - u[i + 1]
            V(dif in (0, 1), "u_i - u_(i+1) en {0,1}")
            V((dif == 0) == (u[i] == k and u[i + 1] == k), "empate solo en k")
        if ronda == 1:
            V(all(x == k for x in u), "ronda 1: ofertas iguales a k")
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        for i in range(2, q + 1):
            if u[i] < k:
                V(m <= i + u[i], "ronda contada: a lo sumo i + u_i filas")
                cc[i] += 1
                contadas[i].append(u[i])
        cad = []
        if q > 0:
            if u[0] - u[1] == 1:
                V(u[1] < k and fp < k and m <= p + fp and p + fp == u[1] + 1 and u[1] + 1 <= k,
                  "incremento de u0-u1: a lo sumo k filas libres")
                Tw += 1
                C('incremento u0-u1')
            W += (u[0] - u[1]) + sum(libres[i] - u[i] for i in range(q + 1))
            for i in range(q + 1):
                falta = libres[i] - u[i]
                if falta > 0:
                    V(u[i] == fp + p - i, "f_i > u_i implica u_i = f_p + p - i")
                    cand = [r for r in res if fp < r[0] < libres[i]]
                    V(len(cand) >= falta, "existen f_i - u_i reservas intermedias")
                    V(all(r[2] is not None for r in cand), "reserva sobre f_p sin ronda elegida")
                    C('reservas intermedias')
                    if estrategia == 1:
                        cand = cand[::-1]
                    elif estrategia == 2:
                        rng.shuffle(cand)
                    for r in cand[:falta]:
                        V(r[2] is not None, "cargo regular antes de la ronda elegida")
                        r[1] += 1
            cad.append((1, u[1], (libres[0], libres[1])))
            for i in range(2, q + 1):
                cad.append((i, u[i], (libres[i],)))
            for i in range(1, q + 1):
                nu[i] -= u[i]
            del libres[:q + 1]
        # salidas
        orden_ok = all(nu[j - 1] > nu[j] for j in range(q + 2, p + 1) if nu[j] > 0)
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v == 0:
                continue
            if orden_ok:
                V(v < u[i], "resto positivo debajo de su oferta")
                C('resto debajo de oferta')
            filas = []
            for _ in range(2 if i == 1 else 1):
                j = cuantas_mayores(libres, v - 1) - 1
                if j < 0:
                    V(not orden_ok, "salida sin fila con restos ordenados (Proposicion 4)")
                    cadenas.append(cad)
                    return dict(estado='sin_fila', cadenas=cadenas, notas=notas, rondas=ronda, W=W, Tw=Tw, d=d)
                w = libres[j]
                for t in range(v, w):
                    V(t in por_largo, "cada largo de [v,w) es una reserva anterior")
                    if i >= 2:
                        res[por_largo[t]][1] += 1
                if w > v:
                    C('salida con desperdicio')
                W += w - v
                del libres[j]
                res.append([w, 0, None, 0, 0])
                if w < k:
                    por_largo[w] = len(res) - 1
                filas.append(w)
            cad.append((i, v, tuple(filas)))
            nu[i] = 0
        cadenas.append(cad)
        p = q
    return dict(estado='ok', cadenas=cadenas, notas=notas, rondas=ronda, W=W, Tw=Tw, d=d)


# ---------------------------------------------------------------- verificacion de cadenas

def verifica_cadenas(K, k, big, cadenas):
    """Chequea estructura, (E1), (E2) y (E3) del Corolario 9. Codigo propio.

    Devuelve la lista de fallas. Vacia si todo vale.
    """
    n = K + k
    J = max(big) - 1
    R = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
    fallas = []
    sumas = [0] * (J + 1)
    tablero = {}
    for L in [k] * K + list(range(1, k)):
        tablero[L] = tablero.get(L, 0) + 1
    usadas = {}
    for cad in cadenas:
        if not cad:
            fallas.append('cadena vacia')
            continue
        if [x[0] for x in cad] != list(range(1, len(cad) + 1)):
            fallas.append('niveles con saltos')
        if len(cad) > J:
            fallas.append('cadena larga')
        for a in range(len(cad)):
            niv, et, filas = cad[a]
            if not 1 <= et <= k:
                fallas.append('etiqueta fuera de rango')
            if 1 <= niv <= J:
                sumas[niv] += et
            if a + 1 < len(cad):
                sig = cad[a + 1][1]
                if not (et > sig or (et == k and sig == k)):
                    fallas.append('(E1)')
            if len(filas) != (2 if niv == 1 else 1):
                fallas.append('cantidad de filas')
            for f in filas:
                if f < et:
                    fallas.append('fila insuficiente')
                usadas[f] = usadas.get(f, 0) + 1
    if sumas[1:] != R[1:]:
        fallas.append('(E2)')
    for f, c in usadas.items():
        if c > tablero.get(f, 0):
            fallas.append('fila repetida')
    # (E3) por conteo
    cnt = [0] * (k + 2)
    for cad in cadenas:
        for niv, et, filas in cad:
            if 1 <= et <= k:
                cnt[et] += 2 if niv == 1 else 1
    acc = 0
    for s in range(k, 0, -1):
        acc += cnt[s]
        if acc > n - s:
            fallas.append('(E3)')
            break
    return fallas


def etiquetas(cadenas):
    """Devuelve las cadenas como listas de etiquetas."""
    return [[x[1] for x in cad] for cad in cadenas]
