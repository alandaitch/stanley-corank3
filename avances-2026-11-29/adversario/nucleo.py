"""Nucleo del adversario: geometrias, pesos y holgura de A_L y de A.

Holgura L: cantidad de rectas L de N con pila real anidada de resto final L.
Holgura A: cantidad de primeros centros con pila real anidada (resto colineal).
Cada busqueda es completa salvo que agote su plazo. Un plazo agotado se cuenta aparte.
Usa el buscador de casi-iguales (orden de borrado libre, ordenes de bloques libres).
"""
import itertools
import os
import pickle
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "casi-iguales"))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "estrategia"))
from buscador import Busca, verificar_pila  # noqa: E402
from geom import Geo, pg_puntos, rectas_de_puntos  # noqa: E402
import geometrias as GM  # noqa: E402


# ------------------------------------------------------------ geometrias

def cat(m):
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    return [(m, [tuple(L) for L in R]) for R in d[m]]


def espacio_azar(m, rng, tams=(3, 3, 4, 4, 5), intentos=400):
    """Espacio lineal parcial al azar: rectas de 3 a 5 puntos, dos rectas se cortan en un punto como maximo."""
    usados = set()
    R = []
    for _ in range(intentos):
        k = rng.choice(tams)
        if k > m - 1:
            continue
        L = tuple(sorted(rng.sample(range(m), k)))
        pares = set(itertools.combinations(L, 2))
        if pares & usados:
            continue
        usados |= pares
        R.append(L)
    return m, R


def pg_q(q):
    """PG(2,q) para q primo o q=4."""
    if q == 4:
        return GM.pg24()
    pts = pg_puntos(q)
    return len(pts), rectas_de_puntos(pts, q)


def restringir(m0, R0, S):
    """Restriccion de la geometria (m0, R0) al conjunto S de puntos."""
    idx = {p: i for i, p in enumerate(sorted(S))}
    R = []
    for L in R0:
        L2 = tuple(sorted(idx[x] for x in L if x in idx))
        if len(L2) >= 3:
            R.append(L2)
    return len(S), R


def restriccion_azar(m0, R0, m, rng):
    while True:
        S = rng.sample(range(m0), m)
        g = restringir(m0, R0, S)
        if not any(len(L) == m for L in g[1]):
            return g


# ------------------------------------------------------------ pesos

def pesos_tres_escalas(m, rng, gran=(30, 200), med=(6, 12), n_gran=None, n_med=None):
    """Pocos puntos enormes, varios medianos casi iguales y el resto unitarios."""
    n_gran = n_gran if n_gran is not None else rng.randint(1, 3)
    n_med = n_med if n_med is not None else rng.randint(2, max(2, m // 2))
    idx = list(range(m))
    rng.shuffle(idx)
    a = [1] * m
    base = rng.randint(*med)
    for i in idx[:n_gran]:
        a[i] = rng.randint(*gran)
    for i in idx[n_gran:n_gran + n_med]:
        a[i] = base + rng.randint(0, 2)
    return a


def pesos_pesados_casi(m, rng, n_pes=None):
    """Algunos puntos muy pesados y el resto casi iguales."""
    n_pes = n_pes if n_pes is not None else rng.randint(1, 4)
    C = rng.randint(5, 30)
    a = [C + rng.randint(0, 3) for _ in range(m)]
    for i in rng.sample(range(m), n_pes):
        a[i] = rng.randint(3 * C, 12 * C)
    return a


# ------------------------------------------------------------ holgura

def holgura(m, R, a, modo="L", seg=2.0, corte=None):
    """Devuelve (holgura, plazos agotados, nodos, pila testigo).

    modo L: rectas finales con pila. modo A: primeros centros con pila.
    corte: si la holgura llega a ese valor, la funcion para (cota inferior).
    """
    g = Geo(m, R, a)
    h = 0
    lim = 0
    nodos = 0
    testigo = None
    if modo == "L":
        lineas = sorted(set(g.lmask), key=lambda L: g.w(L))  # rectas livianas primero
        for L in lineas:
            B = Busca(m, R, a, "L", None, None, recta=L)
            B.plazo = time.time() + seg
            e, p = B.buscar()
            nodos += B.nodos
            if e == "si":
                h += 1
                testigo = testigo or p
            elif e == "limite":
                lim += 1
            if corte is not None and h >= corte:
                break
        return h, lim, nodos, testigo
    for j in range(m):
        B = Busca(m, R, a, "A", None, None)
        B.plazo = time.time() + seg
        e, p = B.buscar(primero=j)
        nodos += B.nodos
        if e == "si":
            h += 1
            testigo = testigo or p
        elif e == "limite":
            lim += 1
        if corte is not None and h >= corte:
            break
    return h, lim, nodos, testigo


def existe(m, R, a, modo="L", seg=5.0, reinicios=10, semilla=0):
    """Existencia de pila. Devuelve ('si'|'no'|'limite', pila, completa)."""
    g = Geo(m, R, a)
    rng = random.Random(semilla)
    if modo == "L":
        lineas = list(set(g.lmask))
        hubo = False
        for L in lineas:
            B = Busca(m, R, a, "L", None, None, recta=L)
            B.plazo = time.time() + seg
            e, p = B.buscar()
            if e == "si":
                return e, p, True
            hubo |= e == "limite"
        if not hubo:
            return "no", None, True
        for _ in range(reinicios):
            for L in lineas:
                B = Busca(m, R, a, "L", None, random.Random(rng.random()), recta=L)
                B.plazo = time.time() + seg / 4
                e, p = B.buscar()
                if e == "si":
                    return e, p, False
        return "limite", None, False
    B = Busca(m, R, a, "A", None, None)
    B.plazo = time.time() + seg
    e, p = B.buscar()
    return e, p, e != "limite"


def comprobar(m, R, a, pila, modo):
    return verificar_pila(m, R, a, pila, modo)


def holgura_pares(m, R, a, seg=2.0):
    """Pares (recta final L, primer centro fuera de L) con pila. Devuelve (h, maximo, plazos agotados).

    El plazo vale por recta. Un plazo agotado deja la holgura como cota inferior.
    """
    g = Geo(m, R, a)
    h = mx = lim = 0
    for L in set(g.lmask):
        B = Busca(m, R, a, "L", None, None, recta=L)
        B.plazo = time.time() + seg
        for j in range(m):
            if L >> j & 1:
                continue
            mx += 1
            e, _ = B.buscar(primero=j)
            if e == "si":
                h += 1
            elif e == "limite":
                lim += 1
                B = Busca(m, R, a, "L", None, None, recta=L)
                B.plazo = time.time() + seg
    return h, mx, lim


class BuscaPref(Busca):
    """Busca con los primeros centros prescritos en la lista pref."""

    def __init__(self, *args, pref=(), **kw):
        super().__init__(*args, **kw)
        self.pref = list(pref)

    def centros(self, Q):
        k = self.m - bin(Q).count("1")
        if k < len(self.pref):
            j = self.pref[k]
            return [j] if Q >> j & 1 and not (self.recta is not None and self.recta >> j & 1) else []
        return super().centros(Q)


def holgura_pref(m, R, a, modo="L", prof=2, seg=2.0):
    """Holgura fina: prefijos de prof centros que completan una pila.

    modo L: suma sobre las rectas finales L. modo A: resto colineal cualquiera.
    Un prefijo que ya deja el resto final cuenta como prefijo completo.
    Devuelve (h, maximo, plazos agotados).
    """
    g = Geo(m, R, a)
    full = (1 << m) - 1
    restos = list(set(g.lmask)) if modo == "L" else [None]
    h = mx = lim = 0
    for L in restos:
        fuera = [j for j in range(m) if L is None or not L >> j & 1]
        prefs = [()]
        for _ in range(prof):
            nuevos = []
            for p in prefs:
                Q = full
                for x in p:
                    Q &= ~(1 << x)
                if (L is not None and Q == L) or (L is None and p and g.collinear(Q)):
                    nuevos.append(p)
                    continue
                for j in fuera:
                    if j not in p:
                        nuevos.append(p + (j,))
            prefs = nuevos
        for p in prefs:
            mx += 1
            B = BuscaPref(m, R, a, "L" if L is not None else "A", None, None, recta=L, pref=p)
            B.plazo = time.time() + seg
            e, _ = B.buscar()
            if e == "si":
                h += 1
            elif e == "limite":
                lim += 1
    return h, mx, lim
