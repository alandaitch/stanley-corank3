#!/usr/bin/env python3
"""Núcleo propio de la revisión de UNIDADES.md.

Escrito desde los textos: UNIDADES.md, BANDAS.md §1 y el informe de D′ (§1 a §4).
No usa segmentos/unidades.py.

Contiene:
- espacios lineales: validación, λ₂, perfil de D′, Q − e;
- D′ con registro de rondas, reservas y cargos (informe, §2 y Lema 2);
- pisos con un orden elegible (informe, §4) y el ideal Γ;
- la pieza A y el ideal del Lema F₄;
- controles de ideal: orden, pureza y serie;
- la serie de BANDAS, §1, y un cálculo directo del vector h del dual.
"""
from math import comb
import random


class Falla(Exception):
    """Una afirmación controlada no vale. Es un hallazgo."""


def b2(x):
    return x * (x - 1) // 2 if x >= 2 else 0


# ----------------------------------------------------------------------------
# Espacios lineales
# ----------------------------------------------------------------------------

class Espacio:
    """Espacio lineal simple sobre los puntos 0..n-1.

    `grandes` son las rectas de tres puntos o más. Las rectas de dos puntos
    son los pares que ninguna recta grande cubre.
    """

    def __init__(self, n, grandes, nombre=""):
        self.n = n
        self.grandes = [frozenset(L) for L in grandes if len(L) >= 3]
        self.nombre = nombre
        self._valida()
        self._datos()

    def _valida(self):
        n = self.n
        if n < 3:
            raise ValueError("n < 3")
        cub = set()
        for L in self.grandes:
            if any(x < 0 or x >= n for x in L):
                raise ValueError("punto fuera de rango")
            if len(L) >= n:
                raise ValueError("rango menor que tres")
            pts = sorted(L)
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    par = (pts[i], pts[j])
                    if par in cub:
                        raise ValueError("par cubierto dos veces")
                    cub.add(par)
        self._cubiertos = cub

    def _datos(self):
        n = self.n
        grado = [0] * n
        for L in self.grandes:
            for x in L:
                grado[x] += len(L) - 1
        self.lam2 = [(n - 1) - grado[x] for x in range(n)]
        if any(v < 0 for v in self.lam2):
            raise ValueError("λ₂ negativo")
        s2 = sum(self.lam2)
        if s2 % 2:
            raise ValueError("Σλ₂ impar")
        self.rectas2 = s2 // 2
        self.nrectas = self.rectas2 + len(self.grandes)
        self.b = self.nrectas - 1
        tams = sorted((len(L) for L in self.grandes), reverse=True)
        self.tamanos = tams
        if tams:
            self.K = tams[0]
            self.ms = [t - 1 for t in tams[1:]]        # m_L de las secundarias grandes
            self.L0 = max(self.grandes, key=len)
        else:
            self.K = 2
            self.ms = []
            self.L0 = None
        self.kappa = n - self.K
        self.J = (max(self.ms) - 1) if self.ms else 0

    def lineas_por(self, e):
        return [L for L in self.grandes if e in L]

    def B(self, e):
        return sum(len(L) - 1 for L in self.grandes if e in L and len(L) >= 4)

    def t3(self, e):
        return sum(1 for L in self.grandes if e in L and len(L) == 3)

    def menos(self, e):
        """Q − e con los puntos renumerados."""
        mapa = {}
        for x in range(self.n):
            if x != e:
                mapa[x] = len(mapa)
        nuevas = []
        for L in self.grandes:
            M = [mapa[x] for x in L if x != e]
            if len(M) >= 3:
                nuevas.append(M)
        return Espacio(self.n - 1, nuevas, self.nombre + "-e")

    def colineal_sin(self, e):
        """¿Q − e es colineal?"""
        return any(len(L) == self.n - 1 and e not in L for L in self.grandes)

    def Kprima(self, e):
        tam = 2
        for L in self.grandes:
            t = len(L) - (1 if e in L else 0)
            if t > tam:
                tam = t
        return tam

    def recta_de_par(self):
        """Diccionario par -> máscara de bits de su recta (incluye rectas de dos puntos)."""
        d = {}
        for L in self.grandes:
            m = 0
            for x in L:
                m |= 1 << x
            pts = sorted(L)
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    d[(pts[i], pts[j])] = m
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if (i, j) not in d:
                    d[(i, j)] = (1 << i) | (1 << j)
        return d


# ----------------------------------------------------------------------------
# Serie de Q
# ----------------------------------------------------------------------------

def serie_formula(n, tamanos):
    """BANDAS, §1: h_i = C(i+2,2) - Σ C(i+s-n+2, 2), 0 <= i <= n-3."""
    return [comb(i + 2, 2) - sum(b2(i + s - n + 2) for s in tamanos if s >= 3)
            for i in range(n - 2)]


def serie_directa(esp):
    """Vector h del dual por conteo directo de generadores de Q.

    Rango de un conjunto: 0, 1, 2 si cabe en una recta, 3 si no.
    Vector f del dual: f_i = #{generadores de Q de tamaño n - i}.
    Paso de f a h con d = n - 3.
    """
    n = esp.n
    rp = esp.recta_de_par()
    cnt = [0] * (n + 1)          # cnt[t] = generadores de tamaño t
    for mask in range(1 << n):
        t = bin(mask).count("1")
        if t < 3:
            continue
        low = mask & -mask
        a = low.bit_length() - 1
        rest = mask ^ low
        low2 = rest & -rest
        b = low2.bit_length() - 1
        L = rp[(a, b)]
        if mask & ~L:
            cnt[t] += 1
    d = n - 3
    f = [cnt[n - i] for i in range(d + 1)]
    h = []
    for k in range(d + 1):
        h.append(sum((-1) ** (k - i) * comb(d - i, k - i) * f[i] for i in range(k + 1)))
    return h


# ----------------------------------------------------------------------------
# D′ (informe, §2), con registro para el Lema 2 y el Lema 4
# ----------------------------------------------------------------------------

class Corrida:
    pass


def dprima(K, kappa, ms, rng=None, estrategia="chicas"):
    """Corre D′ con datos K, κ y la lista ms de m_L >= 2 de las secundarias grandes.

    Devuelve un objeto con: cadenas (listas de etiquetas por nivel), filas libres
    al final, desperdicio W, reservas, rondas y los cargos del Lema 2.
    estrategia: qué reservas reciben los cargos regulares ("chicas", "grandes", "azar").
    """
    c = Corrida()
    J = (max(ms) - 1) if ms else 0
    c.J, c.K, c.kappa = J, K, kappa
    nu = [0] + [sum(m - i for m in ms if m > i) for i in range(1, J + 1)]
    c.R = list(nu)
    # filas: id -> largo
    largo = {}
    for r in range(K):
        largo[r] = kappa
    for l in range(1, kappa):
        largo[K + l - 1] = l
    c.largo = largo
    libres = sorted(largo, key=lambda r: (-largo[r], r))   # f_0, f_1, ...
    estado = {r: "libre" for r in largo}                   # libre, regular, reserva
    p = J
    c.cadenas = []           # cada cadena: lista de (nivel, etiqueta, filas)
    c.rondas = []
    c.reservas = []          # (fila, largo, ronda, nivel)
    c.W = 0
    c.suma_u0u1 = 0
    c.cargos = []            # (fila que carga, reserva cargada, tipo, ronda)
    c.elegibles = []         # (fila, reserva, tipo, ronda): cargos posibles
    c.fallas = []
    ronda = 0
    while any(nu[1:]):
        if len(libres) <= p:
            raise Falla("falta f_p")
        fp = largo[libres[p]]
        u = [min(kappa, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        reg = {"p": p, "q": q, "fp": fp, "u": u,
               "libres_inicio": [largo[r] for r in libres],
               "ids_inicio": list(libres)}
        cad = []
        if q > 0:
            filas = libres[:q + 1]
            f = [largo[r] for r in filas]
            for i in range(q + 1):
                if u[i] > f[i]:
                    raise Falla("u_i > f_i")
            cad.append((1, u[1], (filas[0], filas[1])))
            for i in range(2, q + 1):
                cad.append((i, u[i], (filas[i],)))
            for i in range(1, q + 1):
                nu[i] -= u[i]
            desp = sum(f) - 2 * u[1] - sum(u[2:q + 1])
            u0u1 = u[0] - u[1]
            if desp != u0u1 + sum(f[i] - u[i] for i in range(q + 1)):
                raise Falla("fórmula del desperdicio regular")
            c.W += desp
            c.suma_u0u1 += u0u1
            # cargos regulares: reservas existentes de largo estrictamente entre f_p y f_i
            for i in range(q + 1):
                if f[i] > u[i]:
                    cand = [rv for rv in c.reservas if fp < rv[1] < f[i]]
                    if len(cand) < f[i] - u[i]:
                        raise Falla("faltan reservas intermedias")
                    for rv in cand:
                        c.elegibles.append((filas[i], rv[0], "regular", ronda))
                    if estrategia == "chicas":
                        cand.sort(key=lambda rv: rv[1])
                    elif estrategia == "grandes":
                        cand.sort(key=lambda rv: -rv[1])
                    else:
                        (rng or random).shuffle(cand)
                    for rv in cand[:f[i] - u[i]]:
                        c.cargos.append((filas[i], rv[0], "regular", ronda))
            for r in filas:
                estado[r] = "regular"
            del libres[:q + 1]
        salidas = []
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v == 0:
                continue
            filas_i = []
            for _ in range(2 if i == 1 else 1):
                suf = [r for r in libres if largo[r] >= v]
                if not suf:
                    raise Falla("una salida no halla fila")
                w = min(largo[r] for r in suf)
                r = [r for r in suf if largo[r] == w][-1]
                # cargos de salida: cada largo de [v, w) es una reserva anterior
                for x in range(v, w):
                    hall = [rv for rv in c.reservas if rv[1] == x]
                    if len(hall) != 1:
                        raise Falla("largo de [v, w) sin reserva")
                    c.cargos.append((r, hall[0][0], "salida", ronda))
                    c.elegibles.append((r, hall[0][0], "salida", ronda))
                c.W += w - v
                libres.remove(r)
                estado[r] = "reserva"
                c.reservas.append((r, w, ronda, i))
                filas_i.append(r)
            cad.append((i, v, tuple(filas_i)))
            salidas.append((i, v, tuple(filas_i)))
            nu[i] = 0
        reg["salidas"] = salidas
        c.rondas.append(reg)
        c.cadenas.append(cad)
        p = q
        ronda += 1
    c.libres_final = [largo[r] for r in libres]
    c.estado = estado
    c.p_final = p
    return c


def etiquetas(c):
    """Etiquetas de cada cadena, en orden de nivel."""
    return [[t for (_, t, _) in cad] for cad in c.cadenas]


def controla_cadenas(c):
    """Proposición 4: etiquetas decrecientes (empates solo en κ), sumas R_i, filas suficientes."""
    suma = [0] * (c.J + 1)
    usadas = set()
    for cad in c.cadenas:
        niveles = [lv for (lv, _, _) in cad]
        if niveles != sorted(niveles) or not niveles or niveles[0] != 1:
            raise Falla("cadena sin nivel 1 o desordenada")
        for a, b in zip(cad, cad[1:]):
            if not (a[1] > b[1] or (a[1] == b[1] == c.kappa)):
                raise Falla("etiquetas no decrecen")
        for (lv, t, filas) in cad:
            suma[lv] += t
            if len(filas) != (2 if lv == 1 else 1):
                raise Falla("cantidad de filas")
            for r in filas:
                if r in usadas or c.largo[r] < t:
                    raise Falla("fila repetida o corta")
                usadas.add(r)
    if suma[1:] != c.R[1:]:
        raise Falla("sumas por nivel")


# ----------------------------------------------------------------------------
# Lema 4 (b): el reparto de cargos al final de la corrida
# ----------------------------------------------------------------------------

def controla_reparto(c):
    """Controla los pasos de la prueba de (b). Devuelve un diccionario de márgenes."""
    J, kappa = c.J, c.kappa
    z = len(c.reservas)
    out = {"z": z}
    if z > J + 1:
        raise Falla("z > J + 1")
    if c.suma_u0u1 > kappa // 2:
        raise Falla("Σ(u0 - u1) > ⌊κ/2⌋")
    if c.W != c.suma_u0u1 + len(c.cargos):
        raise Falla("W no es la suma de los términos y los cargos")
    ronda_de = {rv[0]: rv[2] for rv in c.reservas}
    largo_de = {rv[0]: rv[1] for rv in c.reservas}
    margen_min = None
    margen_caso1 = None
    for l, rv in enumerate(c.reservas, start=1):
        r = rv[0]
        L = largo_de[r]
        X = ronda_de[r]
        filas_cargo = {f for (f, rr, _, _) in c.cargos if rr == r}
        filas_eleg = {f for (f, rr, _, _) in c.elegibles if rr == r}
        for (f, rr, _, _) in c.cargos:
            if rr == r and c.largo[f] <= L:
                raise Falla("un cargo viene de una fila no más larga")
        # cada fila carga a lo sumo una vez a cada reserva
        n_cargos = sum(1 for (f, rr, _, _) in c.cargos if rr == r)
        if n_cargos != len(filas_cargo):
            raise Falla("una fila carga dos veces la misma reserva")
        # R: primera ronda posterior con a lo sumo p' filas libres más largas que r
        R = None
        for Y in range(X + 1, len(c.rondas)):
            reg = c.rondas[Y]
            mayores = sum(1 for x in reg["libres_inicio"] if x > L)
            if mayores <= reg["p"]:
                R = Y
                break
        cota = J + 1 - l
        if R is not None:
            regR = c.rondas[R]
            ids_R = set(regR["ids_inicio"])
            zp = sum(1 for rv2 in c.reservas if rv2[2] < R)
            antes = {f for (f, rr, _, Y) in c.elegibles if rr == r and Y < R}
            desde = {f for (f, rr, _, Y) in c.elegibles if rr == r and Y >= R}
            if any(t == "regular" and rr == r and Y < R for (_, rr, t, Y) in c.elegibles):
                raise Falla("cargo regular antes de R")
            if len(antes) > zp - l:
                raise Falla("más de z' - ℓ cargos antes de R")
            if len(desde) > regR["p"]:
                raise Falla("más de p' cargos desde R")
            if not desde <= ids_R:
                raise Falla("un cargo desde R usa una fila no libre al empezar R")
            if zp > J - regR["p"]:
                raise Falla("z' > J - p'")
            cota = J - l
            m1 = (J - l) - len(filas_eleg)
            margen_caso1 = m1 if margen_caso1 is None else min(margen_caso1, m1)
        else:
            if any(t == "regular" and rr == r for (_, rr, t, _) in c.elegibles):
                raise Falla("cargo regular sin ronda R")
        if len(filas_eleg) > cota:
            raise Falla("una reserva recibe más cargos que su cota")
        m = (J + 1 - l) - len(filas_eleg)
        margen_min = m if margen_min is None else min(margen_min, m)
    out["margen_reserva"] = margen_min
    out["margen_caso1"] = margen_caso1
    return out


# ----------------------------------------------------------------------------
# Pisos y Γ (informe, §4)
# ----------------------------------------------------------------------------

def ladrillos(labs, s):
    """Ladrillos del piso s: cadena -> 1 + #{etiquetas >= s}, si su primera etiqueta es >= s."""
    d = {}
    for ci, lab in enumerate(labs):
        if lab and lab[0] >= s:
            d[ci] = 1 + sum(1 for t in lab if t >= s)
    return d


def pisos(n, kappa, labs, orden="unidad_primero", rng=None):
    """Construye las composiciones de los pisos 1..κ.

    Una parte es ("B", cadena, tamaño) o ("U",).
    orden = "unidad_primero": una unidad suelta primero y el resto al azar;
            al quitar, se quita la última unidad suelta (UNIDADES, §1).
    orden = "azar": orden inicial al azar y se quita una unidad suelta al azar.
    orden = "ladrillos_primero": ladrillos primero y se quita la primera unidad.
    """
    rng = rng or random
    res = []
    lad = ladrillos(labs, 1)
    ell = (n - 1) - sum(lad.values())
    if ell < 0:
        raise Falla("ℓ_1 < 0")
    partes = [("B", ci, t) for ci, t in lad.items()] + [("U",)] * ell
    if orden == "unidad_primero" and ell >= 1:
        resto = [("B", ci, t) for ci, t in lad.items()] + [("U",)] * (ell - 1)
        rng.shuffle(resto)
        partes = [("U",)] + resto
    elif orden == "ladrillos_primero":
        partes = [("B", ci, t) for ci, t in sorted(lad.items())] + [("U",)] * ell
    else:
        rng.shuffle(partes)
    res.append(partes)
    for s in range(1, kappa):
        pierden = {ci for ci, lab in enumerate(labs)
                   if lab and lab[0] >= s and s in lab}
        nuevo = []
        if pierden:
            pos = [i for i, x in enumerate(partes) if x[0] == "B" and x[1] in pierden]
            ultimo = pos[-1]
            for i, x in enumerate(partes):
                if x[0] == "B" and x[1] in pierden:
                    t = x[2] - 1
                    pieza = ("U",) if t == 1 else ("B", x[1], t)
                    nuevo.append(pieza)
                    if i != ultimo:
                        nuevo.append(("U",))
                else:
                    nuevo.append(x)
        else:
            us = [i for i, x in enumerate(partes) if x[0] == "U"]
            if not us:
                raise Falla("no hay unidad suelta que quitar")
            if orden == "unidad_primero":
                quita = us[-1]
            elif orden == "ladrillos_primero":
                quita = us[0]
            else:
                quita = rng.choice(us)
            nuevo = partes[:quita] + partes[quita + 1:]
        partes = nuevo
        res.append(partes)
    # control: tamaños y totales
    for s, partes in enumerate(res, start=1):
        if sum(1 if x[0] == "U" else x[2] for x in partes) != n - s:
            raise Falla("el piso no suma n - s")
        lad = ladrillos(labs, s)
        got = {x[1]: x[2] for x in partes if x[0] == "B"}
        if got != lad:
            raise Falla("ladrillos mal")
        if len(partes) < 2:
            raise Falla("piso con una sola parte")
    return res


def tamanos_partes(partes):
    return [1 if x[0] == "U" else x[2] for x in partes]


def cortes(comp):
    out = []
    acc = 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


def escalera(comp):
    """E = ∪_l [0, W - l) × [0, l)."""
    W = sum(comp)
    E = set()
    for l in cortes(comp):
        for x in range(W - l):
            for y in range(l):
                E.add((x, y))
    return E


def gamma(composiciones):
    G = set()
    for s, comp in enumerate(composiciones, start=1):
        for (x, y) in escalera(comp):
            G.add((x, y, s - 1))
    return G


def intercambia_yz(G):
    return {(x, z, y) for (x, y, z) in G}


# ----------------------------------------------------------------------------
# Controles de ideales
# ----------------------------------------------------------------------------

def es_ideal(G):
    for (x, y, z) in G:
        if x and (x - 1, y, z) not in G:
            return False
        if y and (x, y - 1, z) not in G:
            return False
        if z and (x, y, z - 1) not in G:
            return False
    return True


def grados_maximales(G):
    gs = set()
    for (x, y, z) in G:
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            gs.add(x + y + z)
    return gs


def conteo(G, n):
    h = [0] * (n - 2)
    for (x, y, z) in G:
        d = x + y + z
        if d > n - 3:
            return None
        h[d] += 1
    return h


def controla_ideal(G, n, serie):
    """Ideal de orden, puro de grado n - 3, con la serie dada."""
    if not es_ideal(G):
        raise Falla("no es ideal de orden")
    gm = grados_maximales(G)
    if gm != {n - 3}:
        raise Falla("no es puro de grado n - 3: %s" % sorted(gm))
    if conteo(G, n) != serie:
        raise Falla("serie distinta")


def unidades_hasta(G, n, u):
    """¿Contiene (n - 3 - i, i, 0) para 0 <= i < u?"""
    return all((n - 3 - i, i, 0) in G for i in range(u))


# ----------------------------------------------------------------------------
# Lema F₄
# ----------------------------------------------------------------------------

def composicion_A(esp, e, rng=None):
    """λ₂(e) unos, un dos por recta de tres puntos por e, al final los tamaños >= 3."""
    largos = [len(L) - 1 for L in esp.grandes if e in L and len(L) >= 4]
    if rng is not None:
        rng.shuffle(largos)
    return [1] * esp.lam2[e] + [2] * esp.t3(e) + largos


def ideal_D(esp, orden="azar", rng=None):
    """Ideal Γ de D′ para esp. Devuelve (Γ, corrida, composiciones)."""
    c = dprima(esp.K, esp.kappa, esp.ms, rng=rng)
    labs = etiquetas(c)
    comps = pisos(esp.n, esp.kappa, labs, orden=orden, rng=rng)
    G = gamma([tamanos_partes(p) for p in comps])
    return G, c, comps


def ideal_F4(esp, e, rng=None, controla=True):
    """G = A ∪ (G' + e_z) del Lema 2. Controla los pasos de la prueba."""
    n = esp.n
    comp = composicion_A(esp, e, rng=rng)
    if sum(comp) != n - 1:
        raise Falla("la composición de A no suma n - 1")
    E = escalera(comp)
    A = {(x, y, 0) for (x, y) in E}
    Be = esp.B(e)
    if controla:
        for x in range(n - 3):
            for y in range(n - 3 - x):
                if x + y <= n - 4 and y <= n - 2 - Be and (x, y, 0) not in A:
                    raise Falla("A no contiene la región del Lema 2")
    Qe = esp.menos(e)
    Gq, _, _ = ideal_D(Qe, orden="azar", rng=rng)
    Gp = intercambia_yz(Gq)
    Kp = esp.Kprima(e)
    if Kp != Qe.K:
        raise Falla("K'(e) mal calculado")
    if controla and any(y > n - 2 - Kp for (_, y, _) in Gp):
        raise Falla("G' sale de y <= n - 2 - K'(e)")
    G = set(A) | {(x, y, z + 1) for (x, y, z) in Gp}
    return G, comp
