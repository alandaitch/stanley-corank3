"""Buscador completo de pilas reales anidadas con orden de borrado libre.

Modo 'L': el resto final es una recta completa de N (conjetura A_L).
Modo 'A': el resto final es un conjunto colineal cualquiera (conjetura A).
El orden de borrado y el orden de bloques de cada piso son libres.

Estado de la busqueda: el conjunto Q de puntos restantes y los cortes del piso anterior.
El piso siguiente solo depende de ese estado.
Poda 1: un estado fallido con cortes F hace fallar todo estado con cortes dentro de F.
Poda 2: un estado exitoso con cortes F hace triunfar todo estado con cortes que contienen F.
Razon: mas cortes inferiores dan mas ventanas al piso superior.
"""
import os
import random
import sys
import time
from bisect import bisect_left

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import Geo  # noqa: E402

sys.setrecursionlimit(20000)


class Limite(Exception):
    pass


class Busca:
    def __init__(self, m, rectas, a, modo="L", limite=None, rng=None, recta=None, orden=None):
        self.g = Geo(m, rectas, a)
        self.orden = orden  # orden de borrado prescrito, o None (solo para validar)
        self.recta = recta  # mascara de la recta final prescrita, o None
        self.plazo = None  # hora limite (time.time()), o None
        self.m = m
        self.a = list(a)
        self.modo = modo
        self.limite = limite
        self.rng = rng
        self.nodos = 0
        self.lineas = set(self.g.lmask)
        self.exito = {}   # Q -> lista de conjuntos de cortes exitosos
        self.fallo = {}   # Q -> lista de conjuntos de cortes fallidos
        self._masa = {}

    # ------------------------------------------------------------ utilidades
    def masa(self, msk):
        r = self._masa.get(msk)
        if r is None:
            r = 0
            x = msk
            while x:
                b = x & -x
                r += self.a[b.bit_length() - 1]
                x ^= b
            self._masa[msk] = r
        return r

    def puntos(self, Q):
        return [i for i in range(self.m) if Q >> i & 1]

    def bloques(self, Q, j):
        return self.g.groups(Q, j)

    @staticmethod
    def cabe(lp, prev, tau):
        """Existe un corte l de prev con lp <= l <= lp + tau (Lema 4)."""
        k = bisect_left(prev, lp)
        return k < len(prev) and prev[k] <= lp + tau

    def ordenes(self, masas, prev, tau):
        """Composiciones de los bloques con todos los cortes dentro de ventanas."""
        cnt = {}
        for w in masas:
            cnt[w] = cnt.get(w, 0) + 1
        claves = sorted(cnt)
        if self.rng is not None:
            self.rng.shuffle(claves)
        d = len(masas)
        cur = []

        def rec(s):
            if len(cur) == d:
                yield tuple(cur)
                return
            for k in claves:
                if cnt[k]:
                    s2 = s + k
                    if len(cur) < d - 1 and prev is not None and not self.cabe(s2, prev, tau):
                        continue
                    cnt[k] -= 1
                    cur.append(k)
                    yield from rec(s2)
                    cur.pop()
                    cnt[k] += 1
        yield from rec(0)

    @staticmethod
    def cortes(comp):
        out = []
        s = 0
        for w in comp[:-1]:
            s += w
            out.append(s)
        return tuple(out)

    def centros(self, Q):
        if self.orden is not None:
            return [x for x in self.orden if Q >> x & 1][:1]
        if self.recta is not None:
            Q = Q & ~self.recta
        pts = self.puntos(Q)
        if self.rng is not None:
            self.rng.shuffle(pts)
        else:
            pts.sort(key=lambda i: -self.a[i])
        return pts

    def final_valido(self, Qn):
        if not self.g.collinear(Qn):
            return None
        if self.recta is not None:
            return Qn == self.recta
        if self.modo == "L":
            return Qn in self.lineas
        return True

    # ------------------------------------------------------------- memoria
    def consultar(self, Q, C):
        fs = frozenset(C)
        for F in self.fallo.get(Q, ()):
            if fs <= F:
                return False
        for F, pila in self.exito.get(Q, ()):
            if F <= fs:
                return pila
        return None

    def anotar(self, Q, C, ok, pila=None):
        fs = frozenset(C)
        if ok:
            L = self.exito.setdefault(Q, [])
            L[:] = [(F, p) for F, p in L if not fs <= F]
            L.append((fs, pila))
        else:
            L = self.fallo.setdefault(Q, [])
            L[:] = [F for F in L if not F <= fs]
            L.append(fs)

    # ------------------------------------------------------------- busqueda
    def piso(self, Q, j, prev):
        """Intenta borrar j de Q bajo los cortes prev. Devuelve la pila restante o None."""
        Qn = Q & ~(1 << j)
        fin = self.final_valido(Qn)
        if fin is False:
            return None
        masas = [self.masa(b) for b in self.bloques(Q, j)]
        for comp in self.ordenes(masas, prev, self.a[j]):
            if self.plazo is not None and time.time() > self.plazo:
                raise Limite
            if fin:
                return [(j, comp)]
            sub = self.resolver(Qn, self.cortes(comp))
            if sub is not None:
                return [(j, comp)] + sub
        return None

    def resolver(self, Q, prev):
        """Pila desde el estado (Q, prev). Q tiene rango 3."""
        r = self.consultar(Q, prev)
        if r is False:
            return None
        if r is not None:
            return r
        self.nodos += 1
        if self.limite is not None and self.nodos > self.limite:
            raise Limite
        if self.plazo is not None and self.nodos % 64 == 0 and time.time() > self.plazo:
            raise Limite
        for j in self.centros(Q):
            sub = self.piso(Q, j, prev)
            if sub is not None:
                self.anotar(Q, prev, True, sub)
                return sub
        self.anotar(Q, prev, False)
        return None

    def buscar(self, primero=None):
        """Devuelve (estado, pila). estado: 'si', 'no' o 'limite'."""
        Q = (1 << self.m) - 1
        try:
            if primero is None:
                pila = None
                for j in self.centros(Q):
                    pila = self.piso(Q, j, None)
                    if pila is not None:
                        break
            elif self.recta is not None and self.recta >> primero & 1:
                pila = None
            else:
                pila = self.piso(Q, primero, None)
        except Limite:
            return "limite", None
        return ("si" if pila is not None else "no"), pila

    def holgura(self):
        """Cantidad de primeros centros que completan una pila. None si agota el limite."""
        c = 0
        for j in range(self.m):
            e, _ = self.buscar(primero=j)
            if e == "limite":
                return None
            c += e == "si"
        return c


def buscar(m, rectas, a, modo="L", limite=None, rng=None, segundos=None):
    """Modo A: una sola busqueda. Modo L: una busqueda por cada recta final.

    En modo L el limite de nodos y el de segundos valen por recta. Devuelve (estado, pila).
    """
    def nueva(md, recta=None):
        B = Busca(m, rectas, a, md, limite, rng, recta=recta)
        if segundos is not None:
            B.plazo = time.time() + segundos
        return B
    if modo == "A":
        return nueva("A").buscar()
    g = Geo(m, rectas, a)
    lineas = sorted(set(g.lmask), key=lambda L: -g.w(L))
    if rng is not None:
        rng.shuffle(lineas)
    hubo_limite = False
    for L in lineas:
        e, p = nueva("L", L).buscar()
        if e == "si":
            return e, p
        if e == "limite":
            hubo_limite = True
    return ("limite" if hubo_limite else "no"), None


def holgura_L(m, rectas, a, limite=None, segundos=None):
    """Pares (recta final, primer centro) que completan una pila. None si agota un limite.

    El limite de segundos vale por recta.
    """
    g = Geo(m, rectas, a)
    c = 0
    for L in set(g.lmask):
        B = Busca(m, rectas, a, "L", limite, None, recta=L)
        if segundos is not None:
            B.plazo = time.time() + segundos
        for j in range(m):
            if L >> j & 1:
                continue
            e, _ = B.buscar(primero=j)
            if e == "limite":
                return None
            c += e == "si"
    return c


def buscar_reinicios(m, rectas, a, modo="L", limite=10**5, reinicios=20, semilla=0,
                     limite_completo=None):
    """Primero busqueda completa con limite_completo nodos. Despues reinicios al azar.

    Devuelve (estado, pila, completa). completa=True si la respuesta es exacta.
    """
    if limite_completo is not None:
        e, p = buscar(m, rectas, a, modo, limite_completo)
        if e != "limite":
            return e, p, True
    rng = random.Random(semilla)
    for _ in range(reinicios):
        e, p = buscar(m, rectas, a, modo, limite, random.Random(rng.random()))
        if e == "si":
            return e, p, False
        if e == "no":
            return e, p, True
    return "limite", None, False


# ------------------------------------------------------------ verificacion

def verificar_pila(m, rectas, a, pila, modo="L"):
    """Chequeo independiente: bloques reales, rango, resto final y anidamiento por ventanas.

    No usa la clase Busca. Recalcula las rectas por pares.
    """
    import itertools
    big = [frozenset(L) for L in rectas]

    def recta(i, j):
        for L in big:
            if i in L and j in L:
                return L
        return frozenset((i, j))

    def colineal(S):
        S = sorted(S)
        if len(S) <= 2:
            return True
        L = recta(S[0], S[1])
        return all(x in L for x in S)

    Q = set(range(m))
    prev = None
    for t, (j, comp) in enumerate(pila):
        if j not in Q or colineal(Q):
            return "rango"
        Qn = Q - {j}
        grupos = {}
        for x in Qn:
            grupos.setdefault(recta(j, x), []).append(x)
        reales = sorted(sum(a[x] for x in G) for G in grupos.values())
        if sorted(comp) != reales:
            return "bloques"
        cortes = list(itertools.accumulate(comp))[:-1]
        if prev is not None:
            for lp in cortes:
                if not any(lp <= l <= lp + a[j] for l in prev):
                    return "anidamiento"
        prev = cortes
        Q = Qn
    if not colineal(Q):
        return "resto no colineal"
    if modo == "L":
        L = recta(*sorted(Q)[:2])
        if set(L) != Q:
            return "resto no es recta"
    return "ok"
