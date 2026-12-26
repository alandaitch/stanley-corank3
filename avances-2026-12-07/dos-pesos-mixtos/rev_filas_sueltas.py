#!/usr/bin/env python3
"""Revisión independiente de FILAS_SUELTAS.md.

19 de diciembre de 2026. Claude (Anthropic), IA. Ningún humano revisó este texto.

El programa sale de los enunciados y de las pruebas de la nota. No usa ni lee el
programa de control de los autores. Usa solo la biblioteca estándar y un proceso.

Convenciones.
- Una geometría es una lista de pesos y una lista de rectas de tres o más puntos.
- Una fila es (centro, bloques). Un bloque es una tupla de puntos.
- Una pila es la lista de filas en el orden de inserción.

La cuenta por grados del ideal sale de sus cajas. El vector h sale de su
definición: se cuentan los conjuntos generadores de la expansión por tamaño.
Ninguna de las dos cuentas usa las fórmulas U y kappa de la nota.
"""
import random
import sys
import time
from bisect import bisect_left
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

INICIO = time.time()
TOTAL = Counter()
MAYOR_COLGANTES = []


class Falla(Exception):
    pass


def exigir(cond, texto):
    if not cond:
        raise Falla(texto)


def decir(texto=""):
    print(texto, flush=True)


# ---------------------------------------------------------------------------
# 1. Geometrías y vector h por definición
# ---------------------------------------------------------------------------

class Geo:
    def __init__(self, pesos, rectas):
        self.w = list(pesos)
        self.n = len(self.w)
        self.rectas = [frozenset(L) for L in rectas]
        self.por = [[] for _ in range(self.n)]
        self.par = {}
        for i, L in enumerate(self.rectas):
            exigir(3 <= len(L) < self.n, "recta de tamaño inválido")
            for p in L:
                self.por[p].append(L)
            for q in combinations(sorted(L), 2):
                exigir(q not in self.par, "dos rectas comparten dos puntos")
                self.par[q] = i
        exigir(self.n >= 3 and min(self.w) >= 1, "geometría inválida")

    def rectas_de_dos(self):
        return [q for q in combinations(range(self.n), 2) if q not in self.par]


def h_desde_generadores(gen, n):
    """gen[k] = cantidad de conjuntos generadores de tamaño k en la expansión.

    Un conjunto es independiente en el dual si su complemento genera. Así
    f_i = gen[n-i]. El vector h cumple sum h_i t^i = sum f_i t^i (1-t)^(r-i).
    """
    h = [gen[n]]
    for i in range(1, n - 2):
        sig = h + [0]
        for j, v in enumerate(h):
            sig[j + 1] -= v
        sig[i] += gen[n - i]
        h = sig
    return h


def h_matroide(geo):
    w, n = geo.w, sum(geo.w)
    gen = [comb(n, k) for k in range(n + 1)]
    gen[0] -= 1                                           # rango cero
    tipos = Counter((p,) for p in w)                      # rango uno
    tipos.update(tuple(sorted(w[p] for p in L)) for L in geo.rectas)
    tipos.update(tuple(sorted((w[x], w[y]))) for x, y in geo.rectas_de_dos())
    for t, q in tipos.items():
        s = sum(t)
        for k in range(1, s + 1):
            resta = comb(s, k)
            if len(t) > 1:                                # rango dos
                resta -= sum(comb(v, k) for v in t)
            gen[k] -= q * resta
    return h_desde_generadores(gen, n)


def rango(puntos, geo):
    p = sorted(set(puntos))
    if len(p) <= 2:
        return len(p)
    i = geo.par.get((p[0], p[1]))
    return 2 if i is not None and all(x in geo.rectas[i] for x in p) else 3


def h_fuerza(geo):
    """Recorre todos los subconjuntos de la expansión."""
    elem = [p for p in range(geo.n) for _ in range(geo.w[p])]
    n = len(elem)
    gen = [0] * (n + 1)
    memo = {}
    for m in range(1 << n):
        pts = frozenset(elem[i] for i in range(n) if m >> i & 1)
        if pts not in memo:
            memo[pts] = rango(pts, geo)
        if memo[pts] == 3:
            gen[bin(m).count("1")] += 1
    return h_desde_generadores(gen, n)


def h_actividad(geo):
    """T(1,y) como suma de y^(actividad externa) sobre las bases."""
    elem = [p for p in range(geo.n) for _ in range(geo.w[p])]
    n = len(elem)
    h = [0] * (n - 2)
    for B in combinations(range(n), 3):
        if rango([elem[i] for i in B], geo) < 3:
            continue
        act = 0
        for e in range(n):
            if e in B:
                continue
            circ = None
            for k in (1, 2, 3):
                for C in combinations(B, k):
                    pts = [elem[i] for i in C]
                    if rango(pts + [elem[e]], geo) == rango(pts, geo):
                        circ = C
                        break
                if circ:
                    break
            act += e < min(circ)
        h[n - 3 - act] += 1                               # y^(r-i) aporta a h_i
    return h


# ---------------------------------------------------------------------------
# 2. Pilas: ventanas, cuenta por grados, ideal completo
# ---------------------------------------------------------------------------

def sueltas(letras):
    return [(x,) for x in letras]


def aplanar(bloques):
    return [x for B in bloques for x in B]


def cortes(w, bloques):
    c = [0]
    for B in bloques:
        c.append(c[-1] + sum(w[x] for x in B))
    return c


def licito(cp, cv, g):
    """Cada corte c de P tiene un corte de V en [c, c+g]."""
    for c in cp:
        i = bisect_left(cv, c)
        if i == len(cv) or cv[i] > c + g:
            return False
    return True


def h_de_filas(w, filas):
    """Cuenta por grados los puntos de las cajas. Cada bloque da una caja.

    La caja es [X, X+peso) x [s, s+c) x [0, D-s-c). Las cajas son disjuntas.
    """
    n = sum(w)
    num = [0] * (n + 1)
    X, D = n, 0
    for p, bloques in filas:
        X -= w[p]
        s = 0
        for B in bloques:
            c = sum(w[q] for q in B)
            alto = D - s - c
            if alto > 0:
                for e1, g1 in ((0, 1), (w[p], -1)):
                    for e2, g2 in ((0, 1), (c, -1)):
                        for e3, g3 in ((0, 1), (alto, -1)):
                            num[X + s + e1 + e2 + e3] += g1 * g2 * g3
            s += c
        D += w[p]
    for _ in range(3):
        ac = 0
        for i in range(n + 1):
            ac += num[i]
            num[i] = ac
    exigir(not any(num[n - 2:]), "hay monomios de grado mayor que n-3")
    return num[:n - 2]


def ideal_completo(w, filas):
    """Arma el conjunto de monomios. Revisa cierre, pureza y grados."""
    n = sum(w)
    X, D = n, 0
    M = set()
    for p, bloques in filas:
        X -= w[p]
        s = 0
        for B in bloques:
            c = sum(w[q] for q in B)
            for z in range(s, s + c):
                for y in range(D - s - c):
                    for x in range(X, X + w[p]):
                        M.add((x, y, z))
            s += c
        D += w[p]
    h = [0] * (n - 2)
    for x, y, z in M:
        exigir((x == 0 or (x - 1, y, z) in M) and (y == 0 or (x, y - 1, z) in M)
               and (z == 0 or (x, y, z - 1) in M), "el conjunto no es cerrado")
        if not ((x + 1, y, z) in M or (x, y + 1, z) in M or (x, y, z + 1) in M):
            exigir(x + y + z == n - 3, "hay un maximal de otro grado")
        h[x + y + z] += 1
    TOTAL["monomios en ideales completos"] += len(M)
    return h


def trazas(geo, orden):
    """Bloques de dos o más letras de las filas reales."""
    pos = {p: i for i, p in enumerate(orden)}
    res = []
    for k, p in enumerate(orden):
        fila = []
        for L in geo.por[p]:
            B = tuple(sorted((q for q in L if pos[q] < k), key=pos.get))
            if len(B) >= 2:
                fila.append(B)
        res.append(fila)
    return res


def revisar(geo, filas, real=False, completo=None):
    """Comprueba una pila entera. No confía en nada del constructor."""
    w = geo.w
    centros = [p for p, _ in filas]
    exigir(sorted(centros) == list(range(geo.n)), "los centros no son los puntos")
    previa, vistos = None, set()
    for k, (p, bloques) in enumerate(filas):
        letras = aplanar(bloques)
        exigir(len(letras) == k and set(letras) == vistos, "letras incorrectas")
        exigir(all(bloques), "bloque vacío")
        c = cortes(w, bloques)
        if previa is not None:
            g = w[centros[k - 1]]
            exigir(c[-1] == previa[-1] + g, "masa incorrecta")
            exigir(licito(previa, c, g), "paso ilícito hacia la fila %d" % (k + 1))
            TOTAL["pasos comprobados"] += 1
            TOTAL["cortes comprobados"] += len(previa)
        previa = c
        vistos.add(p)
    h = h_matroide(geo)
    exigir(h_de_filas(w, filas) == h, "la cuenta por grados no es h")
    TOTAL["series comparadas"] += 1
    if real:
        for (p, bloques), esperado in zip(filas, trazas(geo, centros)):
            exigir({frozenset(B) for B in bloques if len(B) > 1}
                   == {frozenset(B) for B in esperado}, "la fila no es real")
        TOTAL["pilas reales comprobadas"] += 1
    if completo or (completo is None and sum(w) <= 34):
        exigir(ideal_completo(w, filas) == h, "el ideal completo no da h")
        TOTAL["ideales completos"] += 1
    TOTAL["pilas comprobadas"] += 1


# ---------------------------------------------------------------------------
# 3. Construcciones de la nota
# ---------------------------------------------------------------------------

def lema3(w, letras, M, N, nueva=None, rng=random, minimo=True):
    """Filas P (parejas M) y V (parejas N) del Lema 3. La nueva va al final."""
    sm, sn = {}, {}
    for x, y in M:
        sm[x], sm[y] = y, x
    for x, y in N:
        sn[x], sn[y] = y, x

    def seguir(z, turno):
        sec = [z]
        while True:
            sig = (sm, sn)[turno].get(sec[-1])
            if sig is None or sig == z:
                return sec
            sec.append(sig)
            turno = 1 - turno

    def fundir(sec, socio):
        res, i = [], 0
        while i < len(sec):
            if i + 1 < len(sec) and socio.get(sec[i]) == sec[i + 1]:
                res.append((sec[i], sec[i + 1]))
                i += 2
            else:
                res.append((sec[i],))
                i += 1
        return res

    visto, comps, ultima = set(), [], None
    if nueva is not None:
        exigir(nueva not in sm, "la letra nueva está en M")
        sec = seguir(nueva, 1)[::-1]
        visto.update(sec)
        ultima = (fundir(sec[:-1], sm), fundir(sec, sn))
    orden = list(letras)
    rng.shuffle(orden)
    for z in orden:                                       # caminos y puntos
        if z not in visto and not (z in sm and z in sn):
            sec = seguir(z, 0 if z in sm else 1)
            visto.update(sec)
            comps.append((fundir(sec, sm), fundir(sec, sn)))
    for z in orden:                                       # ciclos
        if z not in visto:
            sec = seguir(z, 0)
            visto.update(sec)
            z1 = min(sec, key=lambda x: w[x]) if minimo else max(sec, key=lambda x: w[x])
            sec = seguir(z1, 0)
            comps.append((fundir(sec, sm), fundir(sec[1:] + sec[:1], sn)))
    rng.shuffle(comps)
    if ultima:
        comps.append(ultima)
    return [B for c in comps for B in c[0]], [B for c in comps for B in c[1]]


def cola_con_parejas(letras, q, rng):
    """Funde q parejas contiguas y disjuntas al azar. Conserva el orden."""
    forma = [2] * q + [1] * (len(letras) - 2 * q)
    rng.shuffle(forma)
    res, i = [], 0
    for k in forma:
        res.append(tuple(letras[i:i + k]))
        i += k
    return res


def repartir(total, topes, rng):
    """Reparte parejas entre filas con topes, con un patrón al azar."""
    exigir(sum(topes) >= total, "no caben las parejas pedidas")
    orden = list(range(len(topes)))
    modo = rng.randrange(3)
    if modo == 1:
        orden.reverse()
    if modo == 2:
        rng.shuffle(orden)
    res = [0] * len(topes)
    for i in orden:
        res[i] = min(topes[i], total)
        total -= res[i]
    return res


def cierra_pesada(geo, H):
    """Para cada h_j dice si es último punto de una terna contenida en H."""
    pos = {h: i for i, h in enumerate(H)}
    return [any(all(q in pos and pos[q] <= pos[h] for q in L) for L in geo.por[h])
            for h in H]


def construir_t1(geo, A, H=None, rng=random, adenda=False, mutar=None, ahorro=False):
    """Teorema 1 y adenda. H es el orden de las excepciones de peso mayor que b."""
    w, enA, a = geo.w, set(A), len(A)
    b = w[A[0]]
    exc = [p for p in range(geo.n) if p not in enA]
    E = sorted((p for p in exc if w[p] <= b), key=lambda p: (w[p], rng.random()))
    if H is None:
        H = sorted((p for p in exc if w[p] > b), key=lambda p: (w[p], rng.random()))
    s, u = len(E), len(H)
    S = s + u
    lugar = {x: i for i, x in enumerate(E + H)}
    faltan = list(A)
    rng.shuffle(faltan)
    filas = []

    def orden_previo():
        return aplanar(filas[-1][1]) + [filas[-1][0]] if filas else []

    def bloques_de(x, letrasA):
        """Excepciones anteriores de cada recta por x, con una letra de A."""
        disp = list(letrasA)
        rng.shuffle(disp)
        res = []
        for L in geo.por[x]:
            deA = [p for p in L if p in enA]
            if len(deA) > 1:
                continue
            B = [p for p in L if p in lugar and lugar[p] < lugar[x]]
            if deA and B:
                exigir(disp, "faltan letras de A")
                B.append(disp.pop())
            if len(B) >= 2:
                res.append(B)
        exigir(len(res) <= lugar[x], "más de i-1 bloques")
        return res

    def apertura():
        filas.append((faltan.pop(), sueltas(orden_previo())))

    def preparada_y_excepcion(x):
        c = faltan.pop()
        letras = [p for p, _ in filas]
        bl = bloques_de(x, [p for p in letras if p in enA])
        usadas = {p for B in bl for p in B}
        piezas = []
        for B in bl:
            rng.shuffle(B)
            mayor = max(B, key=lambda p: w[p])
            resto = [p for p in B if p != mayor]
            exigir(sum(w[p] for p in resto) <= b, "bloque sin la mayor supera b")
            piezas.append(tuple([mayor] + resto) if mutar != "mayor al final"
                          else tuple(resto + [mayor]))
        piezas += sueltas(p for p in letras if p not in usadas)
        rng.shuffle(piezas)
        orden = aplanar(piezas)
        if mutar == "sin preparar":
            bl_orden = orden_previo()
            filas.append((c, sueltas(bl_orden)))
        else:
            filas.append((c, sueltas(orden)))
        cuantasA = sum(p in enA for p in letras) + 1
        exigir(cuantasA >= lugar[x] + 1, "menos de i letras de A en la fila")
        filas.append((x, piezas + [(c,)]))

    for x in E:
        apertura()
        preparada_y_excepcion(x)
    apertura()
    cierra = cierra_pesada(geo, H)
    j = 0
    while j < u:
        if adenda and j + 1 < u and cierra[j + 1]:
            exigir(j >= 1 and not cierra[j], "dos seguidas cierran")
            h, k = H[j], H[j + 1]
            letras = [p for p, _ in filas]
            c1, c2 = faltan.pop(), faltan.pop()
            letras += [c1, c2]
            deA = [p for p in letras if p in enA]
            P, V = lema3(w, letras, bloques_de(h, deA), bloques_de(k, deA), h, rng)
            i2 = next(i for i, B in enumerate(P) if c2 in B)
            for i, B in enumerate(P):
                if len(B) == 2 and i != i2:
                    chica = min(B, key=lambda p: w[p])
                    otra = B[0] if B[1] == chica else B[1]
                    exigir(w[chica] <= b, "pareja sin letra de peso hasta b")
                    P[i] = (otra, chica) if i < i2 else (chica, otra)
            orden = aplanar(P)
            filas.append((c1, sueltas(p for p in orden if p not in (c1, c2))))
            filas.append((c2, sueltas(p for p in orden if p != c2)))
            filas.append((h, P))
            filas.append((k, V))
            TOTAL["dúos de la adenda"] += 1
            j += 2
        else:
            preparada_y_excepcion(H[j])
            j += 1
    F = sum(1 for L in geo.rectas if len(L & enA) == 3)
    Px = Counter()
    for L in geo.rectas:
        if len(L & enA) == 2:
            Px[next(iter(L - enA))] += 1
    # Orden maestro. Con ahorro, las excepciones con P_x = 0 van sin letra de A.
    xs, As = E + H, [p for p, _ in filas if p in enA]
    rng.shuffle(xs)
    solas = [x for x in xs if ahorro and not Px[x]]
    xs = [x for x in xs if x not in solas]
    maestro = list(solas)
    for x in xs:
        maestro += [x, As.pop()]
    maestro += As
    filas.append((faltan.pop(), sueltas(maestro)))
    exigir(a - len(faltan) == 2 * s + u + 2, "otra cantidad de centros de A")
    # Segunda fase.
    R, ini = len(faltan), len(solas)
    exigir(all(v <= a // 2 for v in Px.values()) and 2 * R >= a, "filas insuficientes")
    activas = {x: set(rng.sample(range(R), Px[x])) for x in xs}
    q = repartir(F, [(t - len(xs)) // 2 for t in range(2 * s + u + 2, a)], rng)
    for r in range(R):
        orden = orden_previo()
        bl = sueltas(orden[:ini])
        for i, x in enumerate(xs):
            par = (orden[ini + 2 * i], orden[ini + 2 * i + 1])
            exigir(par[0] == x and par[1] in enA, "orden maestro roto")
            bl += [par] if r in activas[x] else sueltas(par)
        filas.append((faltan.pop(), bl + cola_con_parejas(orden[ini + 2 * len(xs):], q[r], rng)))
    return filas


def tipos_t4(w, orden, par):
    """Tipo de cada fila: l (liviana), s (simple) o p (pesada)."""
    t = []
    for k in range(len(orden)):
        g = w[orden[k - 1]] if k else 0
        pes = [q for q in par[k] if w[q[0]] + w[q[1]] > g + 1]
        t.append("l" if not pes else
                 "s" if len(pes) == 1 and orden[k - 1] in pes[0] else "p")
    return t


def hipotesis_t4(t, par):
    return all(t[k - 1] == "l" or not par[k - 2]
               for k in range(len(t)) if t[k] == "p")


def construir_t4(geo, orden, rng=random, par=None, t=None):
    w, m = geo.w, len(orden)
    if par is None:
        par = trazas(geo, orden)
        t = tipos_t4(w, orden, par)
    filas = [None] * m
    for k in range(m):
        if t[k] == "p" and (k + 1 == m or t[k + 1] != "p"):
            P, V = lema3(w, orden[:k - 1], par[k - 1], par[k], orden[k - 1], rng)
            exigir(filas[k - 1] is None and filas[k] is None, "dos asignaciones")
            filas[k - 1], filas[k] = P, V
            if t[k - 1] != "l":
                exigir(not par[k - 2] and filas[k - 2] is None, "dos asignaciones")
                filas[k - 2] = sueltas(x for x in aplanar(P) if x != orden[k - 2])
    for k in range(m):
        if filas[k] is None:
            exigir(t[k] != "p", "fila pesada sin asignar")
            usadas = {x for q in par[k] for x in q}
            bl = list(par[k]) + sueltas(x for x in orden[:k] if x not in usadas)
            rng.shuffle(bl)
            if k:
                i = next(i for i, B in enumerate(bl) if orden[k - 1] in B)
                bl.append(bl.pop(i))
            filas[k] = bl
    return list(zip(orden, filas))


def construir_t21(geo0, rng=random):
    """Teorema 2, parte 1. Devuelve la geometría ampliada y el orden."""
    S = geo0.n
    base = sorted(range(S), key=lambda p: (geo0.w[p], rng.random()))
    w, orden = list(geo0.w), []
    for i, p in enumerate(base, 1):
        if i >= 5 and i % 2 == 1:
            lo, hi = w[base[i - 2]], w[p]
            orden.append(len(w))
            w.append(rng.choice((lo, hi, rng.randint(lo, hi))))
        orden.append(p)
    exigir(len(w) - S == (S - 3) // 2, "otra cantidad de puntos libres")
    return Geo(w, geo0.rectas), orden


def construir_t22(geo0, c, rng=random):
    """Teorema 2, parte 2."""
    S = geo0.n
    base = sorted(range(S), key=lambda p: (geo0.w[p], rng.random()))
    tz = trazas(geo0, base)
    w = geo0.w + [c] * (2 * sum(1 for f in tz if f))
    exigir(len(w) - S <= 2 * (S - 2), "más de 2(S-2) puntos libres")
    libre, filas = S, []

    def previo():
        return aplanar(filas[-1][1]) + [filas[-1][0]] if filas else []

    for k, x in enumerate(base):
        if tz[k]:
            filas.append((libre, sueltas(previo())))
            letras = [p for p, _ in filas]
            usadas = {p for B in tz[k] for p in B}
            piezas = [tuple(sorted(B, key=lambda p: -w[p])) for B in tz[k]]
            piezas += sueltas(p for p in letras if p not in usadas)
            rng.shuffle(piezas)
            filas.append((libre + 1, sueltas(aplanar(piezas))))
            filas.append((x, piezas + [(libre + 1,)]))
            libre += 2
        else:
            filas.append((x, sueltas(previo())))
    return Geo(w, geo0.rectas), filas


def vizing(aristas, K):
    """Coloreo propio con K colores, K > grado máximo (abanicos de Misra y Gries)."""
    usa = {}
    for e in aristas:
        for v in e:
            usa.setdefault(v, {})

    def libre(v):
        return next(c for c in range(K) if c not in usa[v])

    def poner(x, y, c):
        usa[x][c], usa[y][c] = y, x

    def color(x, y):
        return next((c for c, z in usa[x].items() if z == y), None)

    for u, v in aristas:
        fan = [v]
        while True:
            sig = next((x for c, x in usa[u].items()
                        if x not in fan and c not in usa[fan[-1]]), None)
            if sig is None:
                break
            fan.append(sig)
        c, d = libre(u), libre(fan[-1])
        if d in usa[u]:                                   # camino d, c, d, ...
            camino, x, turno = [u], u, d
            while turno in usa[x]:
                x = usa[x][turno]
                camino.append(x)
                turno = c if turno == d else d
            tramos = [(camino[i], camino[i + 1], d if i % 2 == 0 else c)
                      for i in range(len(camino) - 1)]
            for x, y, z in tramos:
                del usa[x][z], usa[y][z]
            for x, y, z in tramos:
                poner(x, y, c if z == d else d)
        fin = None
        for i, x in enumerate(fan):
            if i and color(u, x) in usa[fan[i - 1]]:
                break
            if d not in usa[x]:
                fin = i
                break
        exigir(fin is not None and d not in usa[u], "falla del abanico")
        cols = [color(u, fan[i]) for i in range(1, fin + 1)]
        for i in range(1, fin + 1):
            del usa[u][cols[i - 1]], usa[fan[i]][cols[i - 1]]
        for i in range(fin):
            poner(u, fan[i], cols[i])
        poner(u, fan[fin], d)
    return usa


def equilibrar(usa, K, colgantes):
    """Intercambia componentes de dos colores hasta que las cuentas difieran en 2."""
    while True:
        n = [0] * K
        for v in colgantes:
            n[next(iter(usa[v]))] += 1
        c = max(range(K), key=lambda i: n[i])
        d = min(range(K), key=lambda i: n[i])
        if n[c] <= n[d] + 2:
            return n
        visto, hecho = set(), False
        for z in list(usa):
            if z in visto or not (c in usa[z] or d in usa[z]):
                continue
            comp, pila = {z}, [z]
            while pila:
                x = pila.pop()
                for e in (c, d):
                    y = usa[x].get(e)
                    if y is not None and y not in comp:
                        comp.add(y)
                        pila.append(y)
            visto |= comp
            col = [v for v in comp if v in colgantes]
            exigir(len(col) <= 2, "componente con más de dos colgantes")
            exceso = sum(1 if c in usa[v] else -1 for v in col)
            if exceso > 0:
                for x in comp:
                    ec, ed = usa[x].pop(c, None), usa[x].pop(d, None)
                    if ec is not None:
                        usa[x][d] = ec
                    if ed is not None:
                        usa[x][c] = ed
                hecho = True
                TOTAL["intercambios de colgantes"] += 1
                break
        exigir(hecho, "no hay componente para intercambiar")


def grados_t3(geo, clases):
    """d_i(x) según el enunciado: puntos de Q_i que comparten con x una terna de T_i."""
    res, T = [], set()
    for Q in clases:
        T = T | set(Q)
        dentro = [L for L in geo.rectas if L <= T]
        res.append({x: len({q for L in dentro if x in L for q in L
                            if q in set(Q) and q != x}) for x in T})
    return res


def hipotesis_t3(geo, clases):
    return all(v == 0 or 3 * v <= len(Q) - 7
               for Q, d in zip(clases, grados_t3(geo, clases)) for v in d.values())


def construir_t3(geo, clases, rng=random, mutar=None):
    w, filas, T = geo.w, [], []
    for Q in clases:
        Q = list(Q)
        rng.shuffle(Q)
        enQ, enT, m = set(Q), set(T), len(Q)
        ternas = [L for L in geo.rectas if L & enQ and L <= enT | enQ]
        if not ternas:
            for c in Q:
                letras = [p for p, _ in filas]
                rng.shuffle(letras)
                filas.append((c, sueltas(letras)))
            T += Q
            continue
        F, Px, G = 0, Counter(), []
        for L in ternas:
            fuera = sorted(L - enQ)
            if not fuera:
                F += 1
            elif len(fuera) == 1:
                Px[fuera[0]] += 1
            else:
                G.append(tuple(fuera))
        exigir(len(set(G)) == len(G), "G no es simple")
        grado = Counter(x for e in G for x in e)
        d = max(grados_t3(geo, [T, Q])[1].values() if T else
                grados_t3(geo, [Q])[0].values())
        exigir(1 <= d and 3 * d <= m - 7, "no vale el margen")
        di = grados_t3(geo, [T, Q])[1] if T else grados_t3(geo, [Q])[0]
        exigir(all(di[x] == grado[x] + 2 * Px[x] for x in T), "fórmula de d_i en T")
        exigir(sum(di[x] for x in Q) == 6 * F + 2 * sum(Px.values()), "suma de d_i en Q_i")
        exigir(6 * F + 2 * sum(Px.values()) <= m * d, "cuenta 6F+2P")
        # Primera mitad.
        mitad = (m + 1) // 2
        base = list(T)
        rng.shuffle(base)
        q = repartir(F, [j // 2 for j in range(mitad)], rng)
        for j in range(mitad):
            filas.append((Q[j], sueltas(base) + cola_con_parejas(Q[:j], q[j], rng)))
        reservadas = Q[:mitad]
        # Coloreo con K colores.
        f = m // 2
        K = 2 * f // 3
        colg = [(x, ("c", x, i)) for x in Px for i in range(Px[x])]
        exigir(all(grado[x] + Px[x] <= d for x in T) and K >= d + 1, "grado o K")
        aristas = G + colg
        rng.shuffle(aristas)
        usa = vizing(aristas, K)
        cuentas = equilibrar(usa, K, {v for _, v in colg})
        exigir(max(cuentas) - min(cuentas) <= 2, "colgantes sin equilibrar")
        exigir(2 * max(cuentas) < m, "colgantes de un color >= m/2")
        MAYOR_COLGANTES.append((2 * max(cuentas) / m, max(cuentas), m))
        colores = [[] for _ in range(K)]
        vistas = 0
        for c in range(K):
            res = list(reservadas)
            rng.shuffle(res)
            for x in T:
                y = usa.get(x, {}).get(c)
                if y is None:
                    continue
                if isinstance(y, tuple):
                    colores[c].append((x, res.pop()))
                    vistas += 1
                elif x < y:
                    colores[c].append((x, y))
                    vistas += 1
        exigir(vistas == len(aristas), "aristas sin color")
        rng.shuffle(colores)
        # Segunda mitad.
        tramo = list(T) + reservadas
        cual = 0
        for ini in range(0, f, 3):
            grupo = [r for r in (ini + 1, ini + 2) if r < f]
            parejas = [colores[cual + i] for i in range(len(grupo))] + [[], []]
            cual += len(grupo)
            P, V = lema3(w, tramo, parejas[0], parejas[1], None, rng)
            if mutar == "sin Lema 3":
                P, V = (lema3(w, tramo, x, [], None, rng)[0] for x in parejas[:2])
            filas.append((Q[mitad + ini], sueltas(aplanar(P))
                          + sueltas(Q[mitad:mitad + ini])))
            for r, tr in zip(grupo, (P, V)):
                filas.append((Q[mitad + r], tr + sueltas(Q[mitad:mitad + r])))
        exigir(cual == K, "otra cantidad de filas ocupadas")
        T += Q
    return filas


# ---------------------------------------------------------------------------
# 4. Geometrías de prueba
# ---------------------------------------------------------------------------

DIFERENCIAS = {7: (0, 1, 3), 13: (0, 1, 3, 9), 21: (0, 1, 4, 14, 16),
               31: (0, 1, 3, 8, 12, 18)}


def plano(v):
    return [[(d + i) % v for d in DIFERENCIAS[v]] for i in range(v)]


def par(x, y):
    return (x, y) if x < y else (y, x)


def escalar(puntos, vedados, rng, vueltas):
    """Paquete grande de ternas por escalada. No usa pares vedados."""
    puntos = list(puntos)
    libres = {x: {y for y in puntos if y != x and par(x, y) not in vedados}
              for x in puntos}
    terna = {}
    for _ in range(vueltas):
        x = rng.choice(puntos)
        if len(libres[x]) < 2:
            continue
        y, z = rng.sample(sorted(libres[x]), 2)
        yz = par(y, z)
        if yz in vedados:
            continue
        if yz in terna:
            for p, q in combinations(sorted(terna[yz]), 2):
                del terna[p, q]
                libres[p].add(q)
                libres[q].add(p)
        for p, q in ((x, y), (x, z), (y, z)):
            terna[par(p, q)] = (x, y, z)
            libres[p].discard(q)
            libres[q].discard(p)
    return [list(L) for L in set(terna.values())]


def steiner(v, rng):
    while True:
        T = escalar(range(v), set(), rng, 60 * v * v)
        if len(T) == v * (v - 1) // 6:
            return T


def pares_de(rectas):
    return {q for L in rectas for q in combinations(sorted(L), 2)}


def suma_sin_dos(w, L):
    return sum(sorted(w[p] for p in L)[:-2])


def rectas_t1(w, exc, A, rng, intentos, tope):
    """Rectas al azar con a lo sumo un punto de A. Cumplen la condición 2."""
    b, cub, res = w[A[0]], set(), []
    if len(exc) < 2:
        return res
    for _ in range(intentos):
        k = rng.randint(2, min(len(exc), tope))
        L = rng.sample(exc, k)
        if k == 2 or (k < tope and rng.random() < .5):
            L.append(rng.choice(A))
        pares = {par(x, y) for x, y in combinations(L, 2)}
        if pares & cub or suma_sin_dos(w, L) > b:
            continue
        cub |= pares
        res.append(L)
    return res


def cruzar(exc, A, cub, rng):
    """Pone cada par libre de excepciones en una terna con un punto de A."""
    rectas, cub = [], set(cub)
    for x, y in combinations(exc, 2):
        if par(x, y) in cub:
            continue
        z = next(z for z in rng.sample(list(A), len(A))
                 if par(x, z) not in cub and par(y, z) not in cub)
        rectas.append((x, y, z))
        cub |= pares_de([(x, y, z)])
    return rectas, cub


def emparejar_al_azar(puntos, cub, rng, prob):
    puntos = list(puntos)
    rng.shuffle(puntos)
    res = []
    while puntos:
        x = puntos.pop()
        if rng.random() > prob:
            continue
        for i, y in enumerate(puntos):
            if par(x, y) not in cub:
                res.append((x, y))
                puntos.pop(i)
                break
    return res


# ---------------------------------------------------------------------------
# 5. Pruebas
# ---------------------------------------------------------------------------

def titulo(texto):
    decir()
    decir("== %s  [%.1f s]" % (texto, time.time() - INICIO))


def probar_cuentas():
    titulo("Vector h: tres maneras de contar, y filas reales en cualquier orden")
    rng = random.Random(101)
    n1 = n2 = 0
    for _ in range(60):
        v = rng.randint(4, 7)
        w = [rng.randint(1, 3) for _ in range(v)]
        if sum(w) > 12:
            continue
        rectas, cub = [], set()
        for _ in range(12):
            L = rng.sample(range(v), rng.randint(3, v - 1))
            if not pares_de([L]) & cub:
                cub |= pares_de([L])
                rectas.append(L)
        geo = Geo(w, rectas)
        h = h_matroide(geo)
        exigir(h == h_fuerza(geo) == h_actividad(geo), "las tres cuentas de h difieren")
        n1 += 1
    decir("  h por generadores = por todos los subconjuntos = por actividad externa: %d casos" % n1)
    for v in (7, 13, 21, 31):
        for _ in range(6):
            w = [rng.randint(1, 6) for _ in range(v)]
            geo = Geo(w, [L for L in plano(v) if rng.random() < .8])
            orden = list(range(v))
            rng.shuffle(orden)
            filas = []
            for k, (p, tz) in enumerate(zip(orden, trazas(geo, orden))):
                us = {x for B in tz for x in B}
                filas.append((p, tz + sueltas(x for x in orden[:k] if x not in us)))
            exigir(h_de_filas(w, filas) == h_matroide(geo), "filas reales y h difieren")
            n2 += 1
    decir("  filas reales en orden al azar, rectas de hasta 6 puntos: %d casos" % n2)


def corchete(s):
    return [1] * s


def por_poli(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def U_nota(bs):
    """Fórmula U de la nota: (y^b - sum y^bi + j - 1)/(y-1)^2, división exacta."""
    tot = sum(bs)
    num = [0] * (tot + 1)
    num[tot] += 1
    for x in bs:
        num[x] -= 1
    num[0] += len(bs) - 1
    for _ in range(2):                                    # división por (y-1)
        coc, ac = [0] * len(num), 0
        for i in range(len(num) - 1, 0, -1):
            ac += num[i]
            coc[i - 1] = ac
        exigir(ac + num[0] == 0, "U no es un polinomio")
        num = coc[:-1] if len(coc) > 1 else coc
    return num


def probar_kappa():
    titulo("Regla de pago: kappa(L) no depende del orden")
    casos = 0
    for j in (3, 4, 5):
        for bs in product(range(1, 4 if j < 5 else 3), repeat=j):
            n = sum(bs)
            suma = [0] * (n - 2)
            for i in range(2, j):
                for e, v in enumerate(por_poli(corchete(bs[i]), U_nota(bs[:i]))):
                    if v:
                        suma[e] += v
            # T(1,y) del uniforme de rango tres, por conjuntos generadores.
            esperado = h_matroide(Geo(list(bs), []))[::-1]
            exigir(suma == esperado, "kappa difiere de T(1,y) del uniforme")
            casos += 1
    decir("  kappa = T(1,y) del uniforme en todo orden, rectas de 3 a 5 puntos: %d casos" % casos)
    rng = random.Random(151)
    for _ in range(100):                                  # todas las filas sueltas
        v = rng.randint(3, 15)
        w = [rng.randint(1, 6) for _ in range(v)]
        orden = rng.sample(range(v), v)
        filas = [(p, sueltas(rng.sample(orden[:k], k))) for k, p in enumerate(orden)]
        exigir(h_de_filas(w, filas) == h_matroide(Geo(w, [])), "filas sueltas y uniforme")
    decir("  filas todas sueltas = uniforme ponderado, en orden al azar: 100 casos")


def probar_regla():
    titulo("Regla de pago general y criterio de paso lícito")
    rng = random.Random(202)
    hechos = largas = saltados = 0
    while hechos < 150:
        v = rng.randint(24, 40)
        w = [rng.randint(1, 3) for _ in range(v)]
        rectas, cub = [], set()
        for _ in range(rng.randint(4, 25)):
            L = rng.sample(range(v), rng.randint(3, 6))
            if not pares_de([L]) & cub:
                cub |= pares_de([L])
                rectas.append(L)
        geo, orden = Geo(w, rectas), list(range(v))
        rng.shuffle(orden)
        bloques = [[] for _ in range(v)]
        libres = [set(orden[:k]) for k in range(v)]
        posible = True
        for L in rectas:                                  # un orden propio por recta
            pesos = [w[p] for p in L]
            rng.shuffle(pesos)
            for i in range(2, len(pesos)):
                filas = [k for k in range(v) if w[orden[k]] == pesos[i]]
                rng.shuffle(filas)
                for k in filas:
                    disp, B = sorted(libres[k]), []
                    rng.shuffle(disp)
                    for g in pesos[:i]:
                        x = next((x for x in disp if w[x] == g and x not in B), None)
                        if x is None:
                            break
                        B.append(x)
                    if len(B) == i:
                        libres[k] -= set(B)
                        bloques[k].append(tuple(B))
                        break
                else:
                    posible = False
        if not posible:
            saltados += 1
            continue
        filas = [(p, bloques[k] + sueltas(sorted(libres[k]))) for k, p in enumerate(orden)]
        exigir(h_de_filas(w, filas) == h_matroide(geo), "regla de pago")
        hechos += 1
        largas += sum(1 for L in rectas if len(L) > 3)
    decir("  bloques repartidos según un orden al azar por recta: %d geometrías, %d rectas de 4 a 6 puntos"
          % (hechos, largas))
    # El criterio de ventanas equivale al cierre. La pureza sale sola.
    licitas = ilicitas = 0
    while licitas < 400 or ilicitas < 400:
        v = rng.randint(3, 7)
        w = [rng.randint(1, 3) for _ in range(v)]
        filas, buena = [], True
        for k in range(v):
            for intento in range(rng.choice((1, 40))):
                letras = list(range(k))
                rng.shuffle(letras)
                bl, i = [], 0
                while i < k:
                    z = rng.choice((1, 1, 2, 3, 4))
                    bl.append(tuple(letras[i:i + z]))
                    i += z
                paso = k == 0 or licito(cortes(w, filas[-1][1]), cortes(w, bl), w[k - 1])
                if paso:
                    break
            buena &= paso
            filas.append((k, bl))
        try:
            ideal_completo(w, filas)
            cerrado = True
        except Falla as e:
            exigir("cerrado" in str(e), "ideal cerrado pero no puro")
            cerrado = False
        exigir(cerrado == buena, "la ventana y el cierre no coinciden")
        licitas += buena
        ilicitas += not buena
    decir("  ventana = cierre por divisores, con bloques de hasta 4 letras: %d pilas lícitas (todas puras), %d no lícitas"
          % (licitas, ilicitas))


def composiciones(n, tope):
    if n == 0:
        yield ()
    for x in range(1, min(n, tope) + 1):
        for r in composiciones(n - x, tope):
            yield (x,) + r


def probar_lemas_1_y_2():
    titulo("Lemas 1 y 2: casos chicos completos")
    casos = 0
    for D in range(0, 10):
        for g in range(1, 5):
            for V in composiciones(D + g, g + 1):
                cv = [0]
                for x in V:
                    cv.append(cv[-1] + x)
                # P con todos los cortes es el peor caso.
                exigir(all(any(c <= v <= c + g for v in cv) for c in range(D + 1)), "Lema 1")
                casos += 1
    decir("  Lema 1: %d pares (masa, V), sin fallas" % casos)
    exigir(not all(any(c <= v <= c + 2 for v in (0, 4, 5)) for c in range(4)),
           "un bloque de g+2 debería poder fallar")
    buenos, malos, bordes = 0, Counter(), Counter()
    for k in range(0, 6):
        tope = 4 if k <= 4 else 3
        for ws in product(range(1, tope + 1), repeat=k):
            cp = [0]
            for x in ws:
                cp.append(cp[-1] + x)                     # P suelta: peor caso
            for g in range(1, tope + 1):
                for i in range(k + 1):
                    letras = ws[:i] + (g,) + ws[i:]
                    for marca in range(1 << k):
                        bl, ini = [], 0
                        for j in range(1, k + 2):
                            if j == k + 1 or not marca >> (j - 1) & 1:
                                bl.append((ini, j))
                                ini = j
                        viola = set()
                        cv = [0]
                        for x, y in bl:
                            cv.append(cv[-1] + sum(letras[x:y]))
                            if y <= i:
                                if sum(letras[x + 1:y]) > g:
                                    viola.add("izquierda")
                            elif x > i:
                                if sum(letras[x:y - 1]) > g:
                                    viola.add("derecha")
                            elif y - x > 2:
                                viola.add("bloque de g")
                        if len(viola) > 1:
                            continue
                        ok = all(any(c <= v <= c + g for v in cv) for c in cp)
                        if not viola:
                            exigir(ok, "Lema 2: %s g=%d lugar %d %s" % (ws, g, i, bl))
                            buenos += 1
                            bordes["letra nueva primera en su pareja"] += (i, i + 2) in bl
                            bordes["letra nueva segunda en su pareja"] += (i - 1, i + 1) in bl
                            bordes["bloque fundido a la derecha"] += any(
                                x > i and y - x > 1 for x, y in bl)
                        elif not ok:
                            malos[next(iter(viola))] += 1
    decir("  Lema 2: %d casos que cumplen las tres condiciones, sin fallas" % buenos)
    decir("    " + "; ".join("%s: %d" % x for x in sorted(bordes.items())))
    exigir(len(malos) == 3, "cada condición debería ser necesaria en algún caso")
    decir("  al violar una sola condición aparecen fallas: %s"
          % ", ".join("%s %d" % x for x in sorted(malos.items())))


def emparejamientos(pts):
    if not pts:
        yield ()
        return
    x, resto = pts[0], pts[1:]
    yield from emparejamientos(resto)
    for i, y in enumerate(resto):
        for m in emparejamientos(resto[:i] + resto[i + 1:]):
            yield ((x, y),) + m


def revisar_lema3(w, letras, M, N, nueva, rng, minimo=True):
    g = w[nueva] if nueva is not None else max(w)
    P, V = lema3(w, letras, M, N, nueva, rng, minimo)
    exigir(sorted(aplanar(P)) == sorted(letras), "letras de P")
    exigir(sorted(aplanar(V)) == sorted(list(letras) + ([nueva] if nueva is not None else [])),
           "letras de V")
    exigir({par(*B) for B in P if len(B) == 2} == set(M), "parejas de P")
    exigir({par(*B) for B in V if len(B) == 2} == set(N), "parejas de V")
    if nueva is not None:
        exigir(nueva in V[-1], "el último bloque no contiene a g")
    return licito(cortes(w, P), cortes(w, V), g)


def probar_lema_3():
    titulo("Lema 3: casos chicos completos y ciclos largos")
    rng = random.Random(303)
    casos = nuevos = 0
    for k, tope in ((2, 5), (3, 5), (4, 5), (5, 4), (6, 3)):
        todos = list(emparejamientos(tuple(range(k))))
        for ws in product(range(1, tope + 1), repeat=k):
            if list(ws) != sorted(ws):
                continue
            for M in todos:
                for N in todos:
                    exigir(revisar_lema3(ws, range(k), M, N, None, rng), "Lema 3")
                    casos += 1
    for k, tope in ((1, 5), (2, 5), (3, 5), (4, 4), (5, 4), (6, 2)):
        antes = list(emparejamientos(tuple(range(k))))
        despues = list(emparejamientos(tuple(range(k + 1))))
        for ws in product(range(1, tope + 1), repeat=k):
            if list(ws) != sorted(ws):
                continue
            w = ws + (ws[-1],)                            # g = peso máximo, caso extremo
            for M in antes:
                for N in despues:
                    exigir(revisar_lema3(w, range(k), M, N, k, rng), "Lema 3 con g")
                    nuevos += 1
    decir("  sin letra nueva: %d casos; con letra nueva: %d casos; sin fallas" % (casos, nuevos))
    largos = fallas_sin_minimo = 0
    for _ in range(40000):
        k = rng.randint(6, 14)
        w = [rng.randint(1, 9) for _ in range(k)]
        pts = list(range(k))
        M = tuple(par(*q) for q in emparejar_al_azar(pts, set(), rng, .97))
        con_g = rng.random() < .5
        if con_g:
            w.append(max(w))
            pts.append(k)
        N = tuple(par(*q) for q in emparejar_al_azar(pts, set(), rng, .97))
        nueva = k if con_g else None
        exigir(revisar_lema3(w, range(k), M, N, nueva, rng), "Lema 3 al azar")
        fallas_sin_minimo += not revisar_lema3(w, range(k), M, N, nueva, rng, False)
        largos += 1
    decir("  al azar con 6 a 14 letras: %d casos, sin fallas" % largos)
    exigir(fallas_sin_minimo > 0, "empezar por otra letra debería fallar a veces")
    decir("  si el ciclo no empieza por la letra mínima, fallan %d" % fallas_sin_minimo)


def probar_umbrales():
    titulo("Umbrales de los Teoremas 1 y 3")
    casos, ajuste, menores = 0, Counter(), 0
    for S in range(0, 61):
        for s in range(S + 1):
            u = S - s
            for a in range(6 * S + 4, 6 * S + 4 + 40):
                filas = a - 2 * s - u - 2
                cap = sum((t - S) // 2 for t in range(2 * s + u + 2, a))
                n1, n2 = a - 1 - S, S + 1
                exigir(cap == n1 * n1 // 4 - (s + 1) ** 2 // 4, "suma de partes enteras")
                exigir(cap >= n1 * n1 // 4 - n2 * n2 // 4, "cota de la suma")
                exigir(2 * filas >= a and filas >= a // 2, "filas para P_i")
                exigir(6 * cap >= a * (a - 1), "capacidad para F")
                exigir(a - 2 * s - u - 2 >= 0, "primera fase")
                casos += 1
                if 6 * cap == a * (a - 1):
                    ajuste[a % 2] += 1
            a = 6 * S + 3
            cap = sum((t - S) // 2 for t in range(2 * s + u + 2, a))
            menores += 6 * cap < a * (a - 1)
    decir("  Teorema 1: %d ternas (s,u,a) con S hasta 60; igualdad exacta en %d pares y %d impares"
          % (casos, ajuste[0], ajuste[1]))
    decir("  con a=6S+3 la cota F<=a(a-1)/6 no alcanza en %d de %d pares (s,u)"
          % (menores, 61 * 62 // 2))
    casos = 0
    for m in range(10, 500):
        for d in range(1, (m - 7) // 3 + 1):
            mitad, f = (m + 1) // 2, m // 2
            K = 2 * f // 3
            exigir(K == sum(1 for r in range(f) if r % 3), "cuenta de filas ocupadas")
            exigir(K >= d + 1, "K >= d+1")
            exigir(sum(j // 2 for j in range(mitad)) == (mitad - 1) ** 2 // 4, "suma mitad")
            exigir(16 * ((mitad - 1) ** 2 // 4) >= m * (m - 4), "cota m(m-4)/16")
            exigir((mitad - 1) ** 2 // 4 >= m * d // 6, "F en la primera mitad")
            exigir((m * d // 2) // K + 2 < m / 2 <= mitad, "reservadas")
            casos += 1
    decir("  Teorema 3: %d pares (m,d) con m hasta 499" % casos)


def probar_asignaciones():
    titulo("Teorema 4: asignación de filas, en abstracto")
    # 0 sin parejas, 1 liviana con parejas, 2 simple, 3 pesada.
    casos = 0
    for largo in range(1, 10):
        for cola in product(range(4), repeat=largo):
            t = (0, 0) + cola
            if not all(t[k - 1] < 2 or t[k - 2] == 0 for k in range(2, len(t)) if t[k] == 3):
                continue
            duenio = {}
            for k in range(2, len(t)):
                if t[k] == 3 and (k + 1 == len(t) or t[k + 1] != 3):
                    grupo = [k, k - 1] + ([k - 2] if t[k - 1] >= 2 else [])
                    for r in grupo:
                        exigir(r not in duenio, "dos asignaciones en %s" % (t,))
                        duenio[r] = k
            for k in range(2, len(t)):
                exigir(t[k] != 3 or k in duenio, "pesada sin asignar")
                if t[k] == 2 and k not in duenio and k - 1 in duenio:
                    exigir(duenio[k - 1] == k - 1, "la anterior no es la última")
            casos += 1
    decir("  %d sucesiones de tipos con la hipótesis, hasta 11 filas, sin conflictos" % casos)


def sistemas_parciales(v):
    todas = list(combinations(range(v), 3))

    def rec(i, cub, act):
        if i == len(todas):
            yield list(act)
            return
        yield from rec(i + 1, cub, act)
        pares = set(combinations(todas[i], 2))
        if not pares & cub:
            act.append(todas[i])
            yield from rec(i + 1, cub | pares, act)
            act.pop()
    yield from rec(0, set(), [])


def probar_t4():
    titulo("Teorema 4 y Corolario 2")
    rng = random.Random(404)
    vistos = con_pesada = cor2 = sin_hip = tras = 0
    for v, tope in ((3, 6), (4, 6), (5, 5), (6, 5), (7, 3)):
        pesos = [ws for ws in product(range(1, tope + 1), repeat=v) if list(ws) == sorted(ws)]
        orden = list(range(v))
        for rectas in sistemas_parciales(v):
            if any(len(L) == v for L in rectas):
                continue                                  # no tiene rango tres
            geo = Geo([1] * v, rectas)
            tz = trazas(geo, orden)
            regla = all(not (tz[k - 2] and tz[k - 1] and tz[k]) for k in range(2, v))
            for ws in pesos:
                t = tipos_t4(ws, orden, tz)
                if not hipotesis_t4(t, tz):
                    exigir(not regla, "el Corolario 2 no da la hipótesis")
                    sin_hip += 1
                    continue
                geo.w = list(ws)
                revisar(geo, construir_t4(geo, orden, rng, tz, t), real=True,
                        completo=vistos % 60 == 0)
                vistos += 1
                con_pesada += "p" in t
                tras += any(t[k] == "s" and t[k - 1] == "p" for k in range(1, v))
                cor2 += regla
    decir("  todos los sistemas de ternas de 3 a 7 puntos con pesos chicos: %d casos" % vistos)
    decir("    con filas pesadas: %d; con simple tras pesada: %d; con la hipótesis del Corolario 2: %d"
          % (con_pesada, tras, cor2))
    decir("    sin la hipótesis del teorema, no se construyen: %d" % sin_hip)
    hechos = pesadas = dobles = simples_tras = fuera = 0
    while hechos < 1500:
        v = rng.randint(7, 22)
        modo = rng.randrange(4)
        w = sorted(rng.randint(1, (3, 12, 40, 6)[modo]) for _ in range(v))
        if modo == 3:
            w = sorted([1] * (v // 2) + [rng.randint(5, 9) for _ in range(v - v // 2)])
        cub, rectas, llenas = set(), [], []
        for k in range(v):
            lleno = k >= 2 and not (len(llenas) >= 2 and llenas[-1] and llenas[-2]
                                    and rng.random() < .9) and rng.random() < .85
            pares = emparejar_al_azar(range(k), cub, rng, .95) if lleno else []
            for x, y in pares:
                rectas.append((x, y, k))
                cub |= pares_de([(x, y, k)])
            llenas.append(bool(pares))
        if any(len(L) == v for L in rectas):
            continue
        geo, orden = Geo(w, rectas), list(range(v))
        tz = trazas(geo, orden)
        t = tipos_t4(w, orden, tz)
        if not hipotesis_t4(t, tz):
            fuera += 1
            continue
        revisar(geo, construir_t4(geo, orden, rng), real=True)
        hechos += 1
        pesadas += t.count("p")
        dobles += sum(t[k] == t[k - 1] == "p" for k in range(1, v))
        simples_tras += sum(t[k] == "s" and t[k - 1] == "p" for k in range(1, v))
    decir("  al azar, 7 a 22 puntos: %d pilas reales (descartadas sin hipótesis: %d)" % (hechos, fuera))
    decir("    filas pesadas %d, dos pesadas seguidas %d, simple tras pesada %d"
          % (pesadas, dobles, simples_tras))
    # El orden por peso es necesario en el Corolario 2.
    geo = Geo([5, 5, 1, 1], [(0, 1, 3)])
    ok = False
    for P in permutations([(0,), (1,)]):
        for V in permutations([(0, 1), (2,)]):
            ok |= licito(cortes(geo.w, P), cortes(geo.w, V), 1)
    exigir(not ok, "se esperaba que el orden 5,5,1,1 no tuviera pila")
    decir("  orden que no respeta los pesos (5,5,1,1, terna 1-2-4): no hay pila real; el orden es necesario")


ROTULOS = {"s=0": "s=0, todas las excepciones pesan más que b",
           "u=0": "u=0, ninguna excepción pesa más que b",
           "empates": "excepciones de peso b o b+1",
           "unos": "todos los pesos iguales a 1",
           "distintos": "excepciones de pesos todos distintos",
           "mixto": "pesos al azar",
           "ternas A": "F grande, ternas dentro de A",
           "ternas x": "P_i = piso(a/2) para todo i",
           "ternas mezcla": "ternas de los dos tipos"}


def probar_t1():
    titulo("Teorema 1")
    rng = random.Random(707)
    cuenta = Counter()

    def anotar(geo, A, tanda):
        """Cuenta los casos límite desde la geometría, no desde la tanda."""
        w, enA, a, b = geo.w, set(A), len(A), geo.w[A[0]]
        exc = [p for p in range(geo.n) if p not in enA]
        S, u = len(exc), sum(w[p] > b for p in exc)
        exigir(a >= 6 * S + 4, "hipótesis 3")
        largas = [L for L in geo.rectas if len(L) > 3]
        P = Counter(next(iter(L - enA)) for L in geo.rectas if len(L & enA) == 2)
        steiner_si = not largas and 6 * len(geo.rectas) == geo.n * (geo.n - 1)
        cuenta["tanda: " + tanda] += 1
        for nombre, vale in (
                ("a=6S+4, umbral exacto", a == 6 * S + 4),
                ("S=0", S == 0),
                ("s=0 con S>0", S and u == S),
                ("u=0 con S>0", S and u == 0),
                ("s>0 y u>0", 0 < u < S),
                ("todos los pesos iguales a 1", max(w) == 1),
                ("alguna excepción de peso b", any(w[p] == b for p in exc)),
                ("P_i = piso(a/2) para todo i, S>0", S and all(P[x] == a // 2 for x in exc)),
                ("sistema de Steiner completo", steiner_si),
                ("sistema de Steiner completo en el umbral exacto, S>0",
                 S and steiner_si and a == 6 * S + 4),
                ("cada par de excepciones en una terna con un punto de A, S>1",
                 S > 1 and all(q in geo.par and len(geo.rectas[geo.par[q]] & enA) == 1
                               for q in combinations(exc, 2))),
                ("con rectas de 4 o más puntos", largas)):
            cuenta[nombre] += bool(vale)
        cuenta["rectas de 4 o más puntos, suma exacta b"] += sum(
            suma_sin_dos(w, L) == b for L in largas)
        cuenta["rectas de 4 o más puntos, en total"] += len(largas)
        cuenta["recta mayor"] = max([cuenta["recta mayor"]] + [len(L) for L in geo.rectas])
        cuenta["S mayor"] = max(cuenta["S mayor"], S)

    def caso(S, modo_pesos, modo_ternas, extra, tope, etiqueta, b=None):
        a = 6 * S + 4 + extra
        b = b or rng.randint(1, 6)
        if modo_pesos == "s=0":
            we = [rng.randint(b + 1, b + 9) for _ in range(S)]
        elif modo_pesos == "u=0":
            we = [rng.randint(1, b) for _ in range(S)]
        elif modo_pesos == "empates":
            we = [rng.choice((b, b + 1)) for _ in range(S)]
        elif modo_pesos == "unos":
            b, we = 1, [1] * S
        elif modo_pesos == "distintos":
            we = rng.sample(range(1, b + S + 3), S)
        else:
            we = [rng.randint(1, 2 * b + 2) for _ in range(S)]
        w = we + [b] * a
        exc, A = list(range(S)), list(range(S, S + a))
        rectas = rectas_t1(w, exc, A, rng, 0 if modo_ternas == "x" else 25 * S, tope)
        vedados = pares_de(rectas) | set(combinations(exc, 2))
        if modo_ternas == "A":                            # F máximo
            rectas += escalar(A, vedados, rng, 25 * a * a)
        elif modo_ternas == "mezcla":
            rectas += escalar(exc + A, vedados, rng, 25 * a * a)
        elif modo_ternas == "x":                          # P_i = piso(a/2) para todo i
            N = a if a % 2 == 0 else a + 1
            for x in exc:                                 # 1-factorización circular
                for i in range(1, N // 2):
                    p, q = (x + i) % (N - 1), (x - i) % (N - 1)
                    rectas.append((x, S + p, S + q))
                if N == a:
                    rectas.append((x, S + x, S + N - 1))
            rectas += escalar(A, vedados | pares_de(rectas), rng, 12 * a * a)
        geo = Geo(w, rectas)
        enA = set(A)
        for L in geo.rectas:                              # condiciones del enunciado
            exigir(len(L) <= 3 if len(L & enA) >= 2 else suma_sin_dos(w, L) <= b, "hipótesis")
        revisar(geo, construir_t1(geo, A, rng=rng))
        anotar(geo, A, ROTULOS.get(etiqueta, etiqueta))

    for a in range(4, 24):
        caso(0, "mixto", "A", a - 4, 3, "S=0")
    for S in (1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 4, 4, 5, 6, 7):
        for mp in ("s=0", "u=0", "empates", "unos", "distintos", "mixto"):
            caso(S, mp, rng.choice(("A", "mezcla", "x")), rng.choice((0, 0, 0, 1, 2, 3)), 3, mp)
    for S in (1, 2, 3, 4):
        for mt in ("A", "mezcla", "x"):
            for extra in (0, 1, 3, 5):
                caso(S, "mixto", mt, extra, 3, "ternas " + mt)
    for S in (4, 5, 6, 7, 8):
        for mp in ("u=0", "mixto", "s=0"):
            for tope in (5, 7):
                caso(S, mp, rng.choice(("A", "mezcla")), 0, tope, "rectas largas", b=rng.randint(5, 9))
    # Rectas largas con la suma de la condición 2 igual a b, o cerca.
    for _ in range(60):
        b = rng.randint(4, 12)
        we, rectas = [], []
        for _ in range(rng.randint(1, 2)):
            livianos, suma = [], 0
            while suma < b and len(livianos) < 5:
                x = rng.randint(1, min(b - suma, max(1, b // 2)))
                livianos.append(x)
                suma += x
            ini = len(we)
            cima = max(livianos)
            if rng.random() < .5:                         # dos pesos mayores cualesquiera
                we += livianos + [rng.randint(cima, 2 * b), rng.randint(cima, 2 * b)]
                rectas.append(list(range(ini, len(we))))
            else:                                         # un punto de A en la recta
                we += livianos + [rng.randint(cima, 2 * b)]
                rectas.append(list(range(ini, len(we))) + ["A"])
        S = len(we)
        a = 6 * S + 4
        A = list(range(S, S + a))
        rectas = [[rng.choice(A) if p == "A" else p for p in L] for L in rectas]
        w = we + [b] * a
        cub = pares_de(rectas)
        for x, y in combinations(range(S), 2):            # ternas cruzadas {x, y, A}
            z = rng.choice(A)
            q = pares_de([(x, y, z)])
            if not q & cub and rng.random() < .6:
                cub |= q
                rectas.append([x, y, z])
        rectas += escalar(list(range(S)) + A, cub | set(combinations(range(S), 2)), rng, 4 * a * a)
        geo = Geo(w, rectas)
        enA = set(A)
        especiales = [L for L in geo.rectas if len(L & enA) < 2]
        exigir(all(suma_sin_dos(w, L) <= b for L in especiales), "hipótesis")
        revisar(geo, construir_t1(geo, A, rng=rng))
        anotar(geo, A, "rectas largas ajustadas")
    # Cada par de excepciones en una terna con un punto de A: i-1 bloques en la fila i.
    for S in range(2, 10):
        for modo in ("s=0", "u=0", "mixto"):
            b = rng.randint(1, 5)
            w = [rng.randint(*{"s=0": (b + 1, b + 8), "u=0": (1, b),
                               "mixto": (1, 2 * b + 1)}[modo]) for _ in range(S)]
            A = list(range(S, 7 * S + 4))
            w += [b] * len(A)
            rectas, cub = cruzar(range(S), A, set(), rng)
            rectas += escalar(list(range(S)) + A, cub | set(combinations(range(S), 2)),
                              rng, 4 * len(A) ** 2)
            geo = Geo(w, rectas)
            revisar(geo, construir_t1(geo, A, rng=rng))
            anotar(geo, A, "todas las excepciones cruzadas con A")
    # Una recta con todas las excepciones livianas y un punto de A.
    for S, b in ((5, 6), (7, 10)):
        w = [1] * (S - 2) + [2, b] + [b] * (6 * S + 4)
        A = list(range(S, 7 * S + 4))
        rectas = [list(range(S)) + [S]]
        rectas += escalar(list(range(S)) + A, pares_de(rectas), rng, 10 ** 4)
        geo = Geo(w, rectas)
        revisar(geo, construir_t1(geo, A, rng=rng))
        anotar(geo, A, "recta con todas las excepciones")
    # Sistemas de Steiner completos con excepciones adentro.
    for v, S in ((13, 1), (15, 1), (19, 2), (21, 2), (25, 3), (25, 3), (33, 4), (39, 5),
                 (39, 5), (49, 6), (67, 9), (81, 11)):
        T = steiner(v, rng)
        b = rng.randint(1, 4)
        while True:
            w = [b] * v
            exc = rng.sample(range(v), S)
            for x in exc:
                w[x] = rng.randint(1, 2 * b + 3)
            if all(suma_sin_dos(w, L) <= b for L in T):
                break
        A = [p for p in range(v) if p not in exc]
        geo = Geo(w, T)
        revisar(geo, construir_t1(geo, A, rng=rng))
        anotar(geo, A, "Steiner con excepciones adentro")
    decir("  pilas en total: %d" % sum(v for k, v in cuenta.items() if k.startswith("tanda")))
    for k, v in sorted(cuenta.items()):
        decir("  %s: %d" % (k, v))
    # Debajo del umbral: A es un sistema de Steiner y las excepciones son libres.
    for S, a in ((1, 9), (2, 15), (3, 21)):
        w = [rng.randint(1, 3) for _ in range(S)] + [3] * a
        geo = Geo(w, [[S + p for p in L] for L in steiner(a, rng)])
        A = list(range(S, S + a))
        try:
            construir_t1(geo, A, rng=rng)
            texto = "alcanza"
        except Falla as e:
            texto = str(e)
        revisar(geo, construir_t1(geo, A, rng=rng, ahorro=True))
        decir("  S=%d, a=%d < 6S+4, Steiner en A: con el orden maestro de la nota, %s; sin reservar letras, pila correcta"
              % (S, a, texto))


def probar_adenda():
    titulo("Adenda para ternas y Corolario 1")
    rng = random.Random(808)
    cuenta = Counter()
    for vuelta in range(240):
        u = rng.randint(3, 9) if vuelta % 3 else 4
        s = rng.randint(0, 2)
        S = s + u
        a = 6 * S + 4 + rng.choice((0, 0, 1, 3))
        b = rng.randint(1, 4)
        H = list(range(u))
        pesosH = sorted(rng.randint(b + 1, b + rng.choice((1, 3, 12))) for _ in H)
        w = pesosH + [rng.randint(1, b) for _ in range(s)] + [b] * a
        exc, A = list(range(S)), list(range(S, S + a))
        # h_j cierra solo si h_{j-1} no cierra. En el Corolario 1, u = 4.
        rectas, cub, previo = [], set(), False
        for j in range(2, u):
            quiere = not previo and rng.random() < .85
            pares = emparejar_al_azar(range(j), cub, rng, .95) if quiere else []
            for x, y in pares:
                rectas.append((x, y, j))
                cub |= pares_de([(x, y, j)])
            previo = bool(pares)
        if vuelta % 4 == 1:                               # todos los pares, cruzados con A
            mas, cub = cruzar(exc, A, cub, rng)
            rectas += mas
            cuenta["con todos los pares de excepciones en ternas"] += 1
        for x, y in combinations(exc, 2):                 # ternas no pesadas
            z = rng.choice(exc[u:] + A * 2) if rng.random() < .8 else None
            if z in (None, x, y) or (x < u and y < u and z < u):
                continue
            q = pares_de([(x, y, z)])
            if not q & cub:
                cub |= q
                rectas.append((x, y, z))
        rectas += escalar(exc + A, cub | set(combinations(exc, 2)), rng, 15 * a * a)
        geo = Geo(w, rectas)
        cie = cierra_pesada(geo, H)
        exigir(not any(cie[j] and cie[j + 1] for j in range(u - 1)), "hipótesis de la adenda")
        revisar(geo, construir_t1(geo, A, H, rng, adenda=True))
        cuenta["pilas"] += 1
        cuenta["con ternas pesadas"] += any(cie)
        cuenta["ternas pesadas"] += sum(1 for L in geo.rectas if max(L) < u)
        cuenta["Corolario 1 con u=4 y una terna pesada"] += u == 4 and any(cie)
        cuenta["umbral exacto"] += a == 6 * S + 4
    # Corolario 1: con cuatro pesados nunca cierran dos seguidos.
    n = 0
    for rectas in sistemas_parciales(4):
        cie = cierra_pesada(Geo([1] * 5, rectas), [0, 1, 2, 3])
        exigir(not any(cie[j] and cie[j + 1] for j in range(3)), "Corolario 1")
        n += 1
    for k, v in sorted(cuenta.items()):
        decir("  %s: %d" % (k, v))
    decir("  Corolario 1: %d sistemas de ternas sobre cuatro puntos, nunca cierran dos seguidos" % n)


def probar_t2():
    titulo("Teorema 2")
    rng = random.Random(909)
    c1 = c2 = maximo = 0
    sistemas = [plano(7)] + [steiner(v, rng) for v in (9, 13, 15, 19)]
    c3 = 0
    for vuelta in range(300):
        if vuelta < 100:
            T = sistemas[vuelta % 5]
            S = max(max(L) for L in T) + 1
        else:
            S = rng.randint(3, 16)
            T = escalar(range(S), set(), rng, rng.choice((20, 2000)))
            if S == 3:
                T = []
        modo = vuelta % 3
        w = (rng.sample(range(1, 60), S) if modo == 0 else
             [rng.randint(1, 4) for _ in range(S)] if modo == 1 else
             [rng.choice((1, 1, 7, 9)) for _ in range(S)])
        geo, orden = construir_t21(Geo(w, T), rng)
        tz = trazas(geo, orden)
        exigir(all(not (tz[k] and tz[k - 1] and tz[k - 2]) for k in range(2, geo.n)),
               "hipótesis del Corolario 2")
        exigir(hipotesis_t4(tipos_t4(geo.w, orden, tz), tz), "hipótesis del Teorema 4")
        filas = construir_t4(geo, orden, rng)
        revisar(geo, filas, real=True)
        c1 += 1
        # Puntos libres de cualquier peso al final: fila suelta en el mismo orden.
        w2 = geo.w + [rng.randint(1, 70) for _ in range(3)]
        for p in range(geo.n, geo.n + 3):
            filas.append((p, sueltas(aplanar(filas[-1][1]) + [filas[-1][0]])))
        revisar(Geo(w2, geo.rectas), filas, real=True, completo=False)
        # Ajuste posible: piso((S-4)/2) puntos libres, antes de p_6, p_8, ...
        if S >= 4:
            base = sorted(range(S), key=lambda p: (w[p], rng.random()))
            w3, ord3 = list(w), []
            for i, p in enumerate(base, 1):
                if i >= 6 and i % 2 == 0:
                    ord3.append(len(w3))
                    w3.append(w[p])
                ord3.append(p)
            exigir(len(w3) - S == (S - 4) // 2, "cuenta del ajuste")
            g3 = Geo(w3, T)
            tz3 = trazas(g3, ord3)
            exigir(all(not (tz3[k] and tz3[k - 1] and tz3[k - 2]) for k in range(2, g3.n)),
                   "ajuste de la parte 1")
            revisar(g3, construir_t4(g3, ord3, rng), real=True, completo=False)
            c3 += 1
    decir("  parte 1: %d pilas reales; Fano y Steiner de 9, 13, 15 y 19 puntos incluidos" % c1)
    decir("    con tres puntos libres más al final, de peso cualquiera: %d" % c1)
    decir("    ajuste: piso((S-4)/2) puntos libres también alcanzan: %d casos" % c3)
    for vuelta in range(300):
        if vuelta < 80:
            v = (7, 13, 21, 31)[vuelta % 4]
            S, rectas = v, plano(v)
        elif vuelta < 120:
            S = rng.randint(4, 14)                        # recta de S-1 puntos
            rectas = [list(range(S - 1))]
        else:
            S = rng.randint(4, 14)
            rectas, cub = [], set()
            for _ in range(200):
                L = rng.sample(range(S), rng.randint(3, min(S - 1, 7)))
                if not pares_de([L]) & cub:
                    cub |= pares_de([L])
                    rectas.append(L)
        top = rng.choice((1, 3, 9))
        w = [rng.randint(1, top) for _ in range(S)]
        geo0 = Geo(w, rectas)
        c = max([max(w)] + [suma_sin_dos(w, L) for L in rectas])   # menor c permitido
        geo, filas = construir_t22(geo0, c, rng)
        revisar(geo, filas, real=True)
        c2 += 1
        exigir(geo.n - S <= 2 * (S - 3), "cierran más de S-3 puntos")
        maximo += geo.n - S == 2 * (S - 3)
    decir("  parte 2: %d pilas reales con el menor c permitido; planos de orden 2, 3, 4 y 5" % c2)
    decir("    ninguna usa más de 2(S-3) puntos libres; usan exactamente esa cantidad: %d" % maximo)


def azar_t3(rng, tam, pesos, vueltas, prefer):
    clases, ini = [], 0
    for m in tam:
        clases.append(list(range(ini, ini + m)))
        ini += m
    w = [g for g, m in zip(pesos, tam) for _ in range(m)]
    tope = [max(0, (m - 7) // 3) for m in tam]
    aptas = [i for i, t in enumerate(tope) if t]
    d = [Counter() for _ in tam]
    cub, rectas, tipos = set(), [], Counter()
    for _ in range(vueltas if aptas else 0):
        i = rng.choice(aptas)
        k = rng.choice(prefer)
        antes = clases[i][0]
        if antes < 3 - k:
            continue
        deQ = rng.sample(clases[i], k)
        L = deQ + rng.sample(range(antes), 3 - k)
        q = pares_de([L])
        if q & cub:
            continue
        inc = {x: k - (x in deQ) for x in L}
        if any(d[i][x] + v > tope[i] for x, v in inc.items()):
            continue
        for x, v in inc.items():
            d[i][x] += v
        cub |= q
        rectas.append(L)
        tipos[k] += 1
    lleno = sum(1 for i in aptas for v in d[i].values() if v >= tope[i] - 1)
    return Geo(w, rectas), clases, tipos, lleno


def probar_t3():
    titulo("Teorema 3")
    rng = random.Random(1010)
    cuenta, tipos, clases_max = Counter(), Counter(), 0
    planes = []
    for m in range(10, 26):                               # una sola clase y dos clases
        planes.append(([m], [rng.randint(1, 2)], (3,)))
        planes.append(([rng.randint(1, 12), m], [1, rng.randint(1, 3)], (1, 2, 3)))
        planes.append(([rng.randint(3, 8), m], [1, 1], (2,)))
    for _ in range(240):
        r = rng.randint(3, 8)
        tam = [rng.choice((1, 2, 5, 10, 11, 13, 16, 19)) for _ in range(r)]
        if max(tam) < 10:
            tam[rng.randrange(r)] = 13
        pesos = sorted(rng.randint(1, rng.choice((2, 8))) for _ in range(r))
        planes.append((tam, pesos, rng.choice(((1, 2, 3), (1,), (1, 2), (2,), (1, 1, 1, 2, 3)))))
    for m in range(10, 41, 3):                            # muchos colgantes
        planes.append(([m + 5, m], [1, rng.randint(1, 3)], (2,)))
    for tam, pesos in (([10] * 9, range(1, 10)), ([13, 1, 13, 1, 13, 1, 13], (1, 2, 2, 3, 3, 4, 9)),
                       ([31, 40], (2, 3)), ([12, 46], (1, 4)), ([64], (1,))):
        planes.append((list(tam), list(pesos), (1, 2, 3)))
        planes.append((list(tam), list(pesos), (2, 3) if len(tam) > 1 else (3,)))
    for tam, pesos, prefer in planes:
        if sum(tam) < 4:
            continue
        geo, clases, tp, lleno = azar_t3(rng, tam, pesos, 4000, prefer)
        exigir(hipotesis_t3(geo, clases), "hipótesis del Teorema 3")
        revisar(geo, construir_t3(geo, clases, rng))
        cuenta["pilas"] += 1
        cuenta["con ternas"] += bool(tp)
        cuenta["puntos a una unidad o menos del margen"] += lleno
        tipos.update(tp)
        clases_max = max(clases_max, len(tam))
    for k, v in sorted(cuenta.items()):
        decir("  %s: %d" % (k, v))
    decir("  ternas con 1, 2 y 3 puntos en su clase mayor: %d, %d, %d" % (tipos[1], tipos[2], tipos[3]))
    decir("  cantidad máxima de clases: %d" % clases_max)
    decir("  mayor cantidad de colgantes de un color, en unidades de m/2: %.2f (%d con m=%d)"
          % max(MAYOR_COLGANTES))
    # Coloreo con K = grado máximo + 1, aparte, con grafos densos.
    n = 0
    for _ in range(1500):
        v = rng.randint(4, 16)
        ar = [e for e in combinations(range(v), 2) if rng.random() < rng.choice((.3, .7, 1))]
        ar += [(x, ("c", x, i)) for x in range(v) for i in range(rng.randint(0, 5))]
        if not ar:
            continue
        rng.shuffle(ar)
        gr = Counter(x for e in ar for x in e)
        K = max(gr.values()) + 1
        usa = vizing(ar, K)
        colg = {e[1] for e in ar if isinstance(e[1], tuple)}
        cu = equilibrar(usa, K, colg)
        exigir(max(cu) - min(cu) <= 2 and sum(cu) == len(colg), "equilibrio")
        for x, y in ar:
            exigir(sum(1 for c in usa[x] if usa[x][c] == y and usa[y].get(c) == x) == 1, "coloreo")
        exigir(sum(len(z) for z in usa.values()) == 2 * len(ar), "coloreo completo")
        n += 1
    decir("  coloreo y equilibrio con K = grado máximo + 1: %d grafos" % n)


def probar_mutaciones():
    titulo("Mutaciones: el comprobador detecta construcciones rotas")
    rng = random.Random(1111)

    def detectadas(hacer, veces):
        malas = 0
        for _ in range(veces):
            geo, filas = hacer()
            try:
                revisar(geo, filas, completo=False)
            except Falla:
                malas += 1
        return malas

    def base_t1():
        S, b = 5, 6
        a = 6 * S + 4
        w = [rng.randint(1, 14) for _ in range(S)] + [b] * a
        A = list(range(S, S + a))
        rectas = rectas_t1(w, list(range(S)), A, rng, 200, 4)
        rectas += escalar(list(range(S)) + A, pares_de(rectas)
                          | set(combinations(range(S), 2)), rng, 3000)
        return Geo(w, rectas), A

    def t1(mut):
        geo, A = base_t1()
        return geo, construir_t1(geo, A, rng=rng, mutar=mut)

    def t3(mut):
        geo, clases, _, _ = azar_t3(rng, [12, 22], [1, 5], 4000, (1, 2, 3))
        geo.w = [rng.randint(1, 5) if p < 12 else 5 for p in range(34)]
        geo.w[:12] = sorted(geo.w[:12])
        # Cada letra de T forma su propia clase: los grados de la segunda no cambian.
        geo = Geo(geo.w, [L for L in geo.rectas if max(L) >= 12])
        return geo, construir_t3(geo, [[p] for p in range(12)] + [clases[1]], rng, mut)

    def sin_pareja():
        geo, A = base_t1()
        filas = construir_t1(geo, A, rng=rng)
        i = rng.choice([i for i, (_, bl) in enumerate(filas) if any(len(B) > 1 for B in bl)])
        p, bl = filas[i]
        j = next(j for j, B in enumerate(bl) if len(B) > 1)
        filas[i] = (p, bl[:j] + sueltas(bl[j]) + bl[j + 1:])
        return geo, filas

    for nombre, hacer, espera in (
            ("Teorema 1 sin cambios", lambda: t1(None), 0),
            ("Teorema 1, mayor letra al final del bloque", lambda: t1("mayor al final"), 1),
            ("Teorema 1, sin fila preparada", lambda: t1("sin preparar"), 1),
            ("Teorema 1, una pareja abierta de más", sin_pareja, 1),
            ("Teorema 3 sin cambios", lambda: t3(None), 0),
            ("Teorema 3, grupos sin el Lema 3", lambda: t3("sin Lema 3"), 1)):
        k = detectadas(hacer, 40)
        exigir((k > 0) == bool(espera), "mutación: " + nombre)
        decir("  %s: %d de 40 rechazadas" % (nombre, k))
    # Fano con pesos 2 y dos puntos libres: ideal completo.
    geo, orden = construir_t21(Geo([2] * 7, plano(7)), rng)
    filas = construir_t4(geo, orden, rng)
    exigir(ideal_completo(geo.w, filas) == h_matroide(geo), "ideal de Fano ampliado")


def main():
    pruebas = (probar_cuentas, probar_kappa, probar_regla, probar_lemas_1_y_2, probar_lema_3,
               probar_umbrales, probar_asignaciones, probar_t4, probar_t1,
               probar_adenda, probar_t2, probar_t3, probar_mutaciones)
    decir("Revisión independiente de FILAS_SUELTAS.md")
    for f in pruebas:
        f()
    titulo("Totales")
    for k, v in sorted(TOTAL.items()):
        decir("  %s: %d" % (k, v))
    decir()
    decir("TODO BIEN en %.1f s" % (time.time() - INICIO))


if __name__ == "__main__":
    try:
        main()
    except Falla as e:
        decir("FALLA: %s" % e)
        sys.exit(1)
