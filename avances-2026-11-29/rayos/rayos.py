"""Tablero de rayos: nucleo comun.

Marco. N simple de rango 3. El punto p tiene peso a. La recta final L pasa por p.
Los pisos tienen espesor 1. El piso s tiene masa W + a - s, con W = |N| - 1.
Cada piso es (pared, torre). La torre mide a + j_s. La pared mide H_s = W - s - j_s.

Este archivo no importa codigo de otras carpetas.
Contiene: geometria, perfiles, algoritmo de cadenas, armado de pisos y verificador.
"""
import itertools
import os
import pickle
from bisect import bisect_left
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))


# ---------------------------------------------------------------- geometria

def rectas_completas(m, big):
    """Agrega las rectas de dos puntos a la lista de rectas largas."""
    cub = set()
    for L in big:
        cub.update(itertools.combinations(sorted(L), 2))
    rs = [tuple(sorted(L)) for L in big]
    rs += [pq for pq in itertools.combinations(range(m), 2) if pq not in cub]
    return rs


def catalogo(m):
    """Espacios simples de rango 3 con m puntos (sin el colineal)."""
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    out = []
    for big in d[m]:
        if any(len(L) == m for L in big):
            continue
        out.append(rectas_completas(m, list(big)))
    return out


def perfil(rectas, p, L):
    """Perfil de (N, p, L). L es una recta por p.

    Devuelve (gL, otros, ext): gL = |L| - 1; otros = tamanos sin p de los otros rayos;
    ext = tamanos de todas las rectas que evitan p (incluye las de dos puntos).
    """
    assert p in L
    gL = len(L) - 1
    otros = sorted((len(R) - 1 for R in rectas if p in R and tuple(R) != tuple(L)), reverse=True)
    ext = sorted((len(R) for R in rectas if p not in R), reverse=True)
    return gL, tuple(otros), tuple(ext)


def perfiles_de(rectas, m):
    """Todos los perfiles (gL, otros, ext) de un espacio, sin repetir."""
    vistos = set()
    for p in range(m):
        rayos = [R for R in rectas if p in R]
        tam = set()
        for L in rayos:
            if len(L) in tam:
                continue
            tam.add(len(L))
            vistos.add(perfil(rectas, p, L))
    return vistos


# ---------------------------------------------------------------- vector h

def hvec(pesos, rectas):
    """Vector h del dual de N ponderada de rango 3. Cuenta generadores por tamano."""
    n = sum(pesos)
    nogen = [0] * (n + 1)
    nogen[0] = 1
    for w in pesos:
        for t in range(1, w + 1):
            nogen[t] += comb(w, t)
    for R in rectas:
        ws = [pesos[x] for x in R]
        tot = sum(ws)
        for t in range(1, tot + 1):
            c = comb(tot, t) - sum(comb(w, t) for w in ws)
            nogen[t] += c
    gen = [comb(n, t) - nogen[t] for t in range(n + 1)]
    H = [0] * (n + 1)
    for t in range(3, n + 1):
        if gen[t]:
            for j in range(t - 2):
                H[n - t + j] += gen[t] * comb(t - 3, j) * (-1) ** j
    while H and H[-1] == 0:
        H.pop()
    return H


# ---------------------------------------------------------------- tablero

def torre_decreciente(otros):
    """Sucesion j_s no creciente. Multiconjunto: union de {0..g-1} por cada rayo g."""
    js = []
    for g in otros:
        js.extend(range(g))
    js.sort(reverse=True)
    return js


def torre_por_rayos(otros, orden=None):
    """Sucesion j_s rayo por rayo: g-1, ..., 0 para cada rayo, en el orden dado."""
    js = []
    for g in (orden if orden is not None else otros):
        js.extend(range(g - 1, -1, -1))
    return js


def capacidades(gL, js):
    """H_s = W - s - j_s para s = 1..k."""
    k = len(js)
    W = gL + k
    return [W - s - js[s - 1] for s in range(1, k + 1)]


def filas_de(H):
    """Longitudes de las filas del tablero con columnas H_1 >= H_2 >= ... (orden decreciente)."""
    k = len(H)
    filas = []
    for alt in range(1, H[0] + 1):
        largo = sum(1 for x in H if x >= alt)
        filas.append(largo)
    filas.sort(reverse=True)
    return filas


def demandas(ext):
    """E_i = sum (l - 1 - i)^+ para i = 1..J, con J = max(ext) - 2."""
    if not ext or max(ext) < 3:
        return []
    J = max(ext) - 2
    return [sum(max(0, l - 1 - i) for l in ext) for i in range(1, J + 1)]


def cadenas(filas, k, dem, modo="comprimido", estad=None):
    """Algoritmo de cadenas sobre un tablero de filas. Devuelve la lista de cadenas o None.

    modo "comprimido": ofertas u_i = min(k, f_p + p - i) (D').
    modo "original": ofertas u_i = f_i (D).
    estad: diccionario opcional. Recibe el motivo de la falla y el desperdicio.
    """
    libres = sorted(filas)                      # orden ascendente
    J = len(dem)
    nu = [0] + list(dem)
    out = []
    p = J
    desp_reg = desp_sal = desp_u0 = 0
    rondas = 0
    while p >= 1:
        while p >= 1 and nu[p] == 0 and all(nu[i] == 0 for i in range(1, p + 1)):
            p = 0
        if p == 0:
            break
        if len(libres) < p + 1:
            if estad is not None:
                estad["falla"] = "faltan filas"
                estad["p"] = p
                estad["libres"] = list(libres)
                estad["nu"] = nu[1:p + 1]
            return None
        f = [libres[-1 - i] for i in range(p + 1)]
        if modo == "comprimido":
            u = [min(k, f[p] + p - i) for i in range(p + 1)]
        else:
            u = list(f)
        if any(u[i] > f[i] for i in range(p + 1)):
            if estad is not None:
                estad["falla"] = "oferta mayor que fila"
            return None
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            rondas += 1
            for i in range(1, q + 1):
                cad.append(u[i])
                nu[i] -= u[i]
            desp_u0 += f[0] - u[1] - (f[0] - u[0])
            desp_reg += sum(f[i] - u[i] for i in range(q + 1))
            del libres[len(libres) - (q + 1):]
        ult = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if ult is not None and not (rho < ult or rho == ult == 0):
                if estad is not None:
                    estad["falla"] = "restos no decrecen"
                return None
            ult = rho
            if rho == 0:
                continue
            if cad and not (cad[-1] > rho):
                if estad is not None:
                    estad["falla"] = "resto no baja de la oferta"
                return None
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(libres, rho)
                if pos == len(libres):
                    if estad is not None:
                        estad["falla"] = "sin fila para la salida"
                    return None
                desp_sal += libres[pos] - rho
                del libres[pos]
            desp_sal -= 0
            cad.append(rho)
            nu[i] = 0
        if cad:
            out.append(cad)
        if estad is not None and "q1" not in estad:
            # datos de la primera ronda: prefijo y desperdicio (sin el termino u_0 - u_1)
            estad["q1"] = q
            estad["desp_ronda1"] = desp_reg + desp_sal
        p = q
    if any(nu[1:]):
        if estad is not None:
            estad["falla"] = "demanda sin pagar"
        return None
    if estad is not None:
        estad["rondas"] = rondas
        estad["desp_u0"] = desp_u0
        estad["desp_reg"] = desp_reg
        estad["desp_sal"] = desp_sal
        estad["libre_final"] = sum(libres)
    return out


def control_cadenas(chs, H, dem):
    """Controla las condiciones de las cadenas contra las capacidades H_s.

    (C0) etiquetas en [1, k], decrecientes estrictas salvo empates en k.
    (C1) las etiquetas del nivel i suman E_i.
    (C2) para cada piso s, la masa de ladrillos T(s) no supera H_s.
    T(s) cuenta cada etiqueta >= s una vez y la primera de cada cadena dos veces.
    """
    k = len(H)
    J = len(dem)
    sumas = [0] * (J + 1)
    hist = [0] * (k + 2)
    for ch in chs:
        assert 1 <= len(ch) <= J
        for i, lab in enumerate(ch, 1):
            assert 1 <= lab <= k
            sumas[i] += lab
            hist[lab] += 2 if i == 1 else 1
        for x, y in zip(ch, ch[1:]):
            assert x > y or x == y == k, ch
    assert sumas[1:] == list(dem), (sumas, dem)
    T = 0
    for s in range(k, 0, -1):
        T += hist[s]
        assert T <= H[s - 1], (s, T, H[s - 1])
    return True


# ---------------------------------------------------------------- pisos

def pisos_de_cadenas(chs, js, gL, a):
    """Arma las composiciones (pared, torre) de cada piso. La torre va al final.

    Regla. De s a s+1 cada ladrillo afectado w pasa a (w-1, 1).
    Si la pared pierde una unidad, el ultimo afectado pasa a w-1.
    Si la pared pierde una unidad y nadie esta afectado, se quita una unidad suelta.
    """
    k = len(js)
    W = gL + k
    H = [W - s - js[s - 1] for s in range(1, k + 1)]
    # pared inicial: ladrillos y unidades
    pared = []
    for c, ch in enumerate(chs):
        pared.append([1 + len(ch), c])
    usados = sum(x[0] for x in pared)
    assert usados <= H[0], "sin capacidad en el piso 1"
    pared.extend([[1, None] for _ in range(H[0] - usados)])
    pisos = []
    for s in range(1, k + 1):
        assert sum(x[0] for x in pared) == H[s - 1], (s, pared, H[s - 1])
        comp = [x[0] for x in pared] + [a + js[s - 1]]
        pisos.append(comp)
        if s == k:
            break
        delta = H[s - 1] - H[s]
        assert delta >= 0
        afect = [idx for idx, x in enumerate(pared)
                 if x[1] is not None and x[0] >= 2 and sum(1 for lab in chs[x[1]] if lab == s) > 0]
        nueva = []
        resta = delta                      # unidades que la pared debe perder
        assert resta in (0, 1), "este armado supone torre no creciente"
        for idx, x in enumerate(pared):
            if idx in afect:
                veces = sum(1 for lab in chs[x[1]] if lab == s)
                assert veces == 1
                ultimo = (idx == afect[-1])
                if x[0] - 1 >= 2:
                    nueva.append([x[0] - 1, x[1]])
                else:
                    nueva.append([1, None])
                if not (ultimo and resta == 1):
                    nueva.append([1, None])
            else:
                nueva.append(x)
        if resta == 1 and not afect:
            for idx in range(len(nueva) - 1, -1, -1):
                if nueva[idx][0] == 1 and nueva[idx][1] is None:
                    del nueva[idx]
                    break
            else:
                raise AssertionError("no hay unidad suelta en el piso %d" % s)
        pared = nueva
    return pisos


def cortes(comp):
    return list(itertools.accumulate(comp))[:-1]


def ventanas_ok(pisos):
    """Ventana de espesor 1: cada corte nuevo l' tiene un corte anterior l con l' <= l <= l'+1."""
    prev = None
    for comp in pisos:
        if len(comp) < 2:
            return False
        cs = set(cortes(comp))
        if prev is not None:
            for l2 in cs:
                if l2 not in prev and l2 + 1 not in prev:
                    return False
        prev = cs
    return True


def ideal_de_pisos(pisos):
    """Union de E(pi_s) x {s-1}."""
    pts = set()
    for z, comp in enumerate(pisos):
        M = sum(comp)
        acc = 0
        for w in comp[:-1]:
            acc += w
            for u in range(M - acc):
                for v in range(acc):
                    pts.add((u, v, z))
    return pts


def verificar_ideal(I, h):
    """Cierre, pureza y conteo por grado contra h. Devuelve (bien, motivo)."""
    for v in I:
        for t in range(3):
            if v[t] > 0:
                w = list(v)
                w[t] -= 1
                if tuple(w) not in I:
                    return False, "no cerrado"
    grados = set()
    for v in I:
        if all(tuple(v[s] + (s == t) for s in range(3)) not in I for t in range(3)):
            grados.add(sum(v))
    if len(grados) != 1:
        return False, "no puro %s" % sorted(grados)
    d = max(sum(v) for v in I)
    cuenta = [0] * (d + 1)
    for v in I:
        cuenta[sum(v)] += 1
    if cuenta != list(h):
        return False, "conteo distinto de h"
    return True, "ok"


def conteo_partes(pisos):
    """Cantidad total de partes de cada tamano."""
    c = {}
    for comp in pisos:
        for w in comp:
            c[w] = c.get(w, 0) + 1
    return c


# ---------------------------------------------------------------- todo junto

def tablero_rayos(gL, otros, ext, modo="comprimido", estad=None):
    """Tablero de rayos con torre no creciente. Devuelve (cadenas, js, H) o None."""
    js = torre_decreciente(otros)
    k = len(js)
    if k == 0:
        return None
    H = capacidades(gL, js)
    dem = demandas(ext)
    filas = filas_de(H)
    assert sum(filas) == sum(comb(l, 2) for l in ext), "area distinta de los pares"
    chs = cadenas(filas, k, dem, modo, estad)
    if chs is None:
        return None
    control_cadenas(chs, H, dem)
    return chs, js, H


def pesos_y_h(rectas, m, p, a):
    pesos = [1] * m
    pesos[p] = a
    return hvec(pesos, rectas)


def primera_ronda(gL, otros, ext):
    """Prefijo q1 y desperdicio W1 de la primera ronda del algoritmo T (torre no creciente).

    W1 suma f_i - u_i de las filas regulares y w - resto de las salidas. No incluye u_0 - u_1.
    Devuelve (q1, W1, termina).
    """
    js = torre_decreciente(otros)
    H = capacidades(gL, js)
    dem = demandas(ext)
    if not dem:
        return 0, 0, True
    est = {}
    res = cadenas(filas_de(H), len(js), dem, "comprimido", est)
    return est.get("q1", 0), est.get("desp_ronda1", 0), res is not None


def presupuesto_ronda1(gL, otros, ext):
    """Criterio (B') del Teorema 26: q1 = 0, o e >= floor(k/2) + C(q1,2) + q1 (g2 + J - q1) + W1."""
    if max(ext) < 3:
        return True
    k = sum(otros)
    J = max(ext) - 2
    g2 = max(otros)
    q1, W1, _ = primera_ronda(gL, otros, ext)
    if q1 == 0:
        return True
    return len(ext) >= k // 2 + comb(q1, 2) + q1 * (g2 + J - q1) + W1
