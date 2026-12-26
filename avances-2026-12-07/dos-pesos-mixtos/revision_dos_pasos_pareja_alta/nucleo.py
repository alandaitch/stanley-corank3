#!/usr/bin/env python3
"""Definiciones propias del revisor.

Fuente: el texto de DOS_PASOS_PAREJA_ALTA.md, §1, y de
TRES_PASOS_DOS_PAREJAS.md, §1. No usa código ajeno.

Hay dos juegos de funciones.
- Literal: conjuntos de Python y la definición palabra por palabra.
- Rápido: máscaras de bits y una tabla del orden de Gale.
El programa definiciones.py compara los dos juegos.

Una palabra W_m es (m, parejas). Las parejas son tuplas (a, b) con a < b.
Una disposición es una tupla de bloques. Un bloque es una tupla de letras.
"""
from itertools import permutations

# ----------------------------------------------------------------------
# Juego literal
# ----------------------------------------------------------------------

def gale_lit(X, Y, tope):
    """X <= Y en el orden de Gale. Umbrales de 0 a tope."""
    for t in range(tope + 1):
        if sum(1 for z in X if z >= t) > sum(1 for z in Y if z >= t):
            return False
    return True


def sirve_lit(V, P, g):
    """El prefijo nuevo V sirve al prefijo viejo P. La letra nueva es g."""
    V = frozenset(V)
    P = frozenset(P)
    if len(V) == len(P) and gale_lit(P, V, g + 1):
        return True
    if len(V) == len(P) + 1 and gale_lit(V, P | {g}, g + 1):
        return True
    return False


def prefijos_lit(D):
    """Prefijos de una disposición. Cuenta el vacío y el total."""
    res = [frozenset()]
    acc = set()
    for blo in D:
        acc |= set(blo)
        res.append(frozenset(acc))
    return res


def transicion_lit(D, E, g):
    """D -> E: cada prefijo de D tiene un servidor entre los prefijos de E."""
    pe = prefijos_lit(E)
    for P in prefijos_lit(D):
        if not any(sirve_lit(V, P, g) for V in pe):
            return False
    return True


# ----------------------------------------------------------------------
# Palabras y disposiciones
# ----------------------------------------------------------------------

def emparejamientos(m):
    """Todos los emparejamientos parciales de las letras 0..m-1."""
    res = []

    def rec(libres, act):
        if not libres:
            res.append(tuple(act))
            return
        a = libres[0]
        resto = libres[1:]
        rec(resto, act)
        for i, b in enumerate(resto):
            rec(resto[:i] + resto[i + 1:], act + [(a, b)])

    rec(list(range(m)), [])
    return res


def bloques(m, parejas):
    """Bloques de la palabra: parejas y letras sueltas."""
    en_pareja = set()
    for a, b in parejas:
        en_pareja.add(a)
        en_pareja.add(b)
    blo = [tuple(p) for p in parejas]
    blo += [(z,) for z in range(m) if z not in en_pareja]
    return sorted(blo)


def disposiciones(m, parejas):
    """Todas las disposiciones de la palabra."""
    return list(permutations(bloques(m, parejas)))


def invertir(D):
    return tuple(reversed(D))


def texto(D):
    partes = []
    for blo in D:
        if len(blo) == 1:
            partes.append(str(blo[0]))
        else:
            partes.append("[" + " ".join(str(z) for z in blo) + "]")
    return " ".join(partes)


def leer(s):
    """Lee una disposición escrita como '0 [1 2] 3'."""
    res = []
    s = s.replace("[", " [ ").replace("]", " ] ")
    dentro = None
    for tok in s.split():
        if tok == "[":
            dentro = []
        elif tok == "]":
            res.append(tuple(sorted(dentro)))
            dentro = None
        elif dentro is not None:
            dentro.append(int(tok))
        else:
            res.append((int(tok),))
    return tuple(res)


def parejas_de(D):
    return tuple(sorted(b for b in D if len(b) == 2))


# ----------------------------------------------------------------------
# Juego rápido
# ----------------------------------------------------------------------

class Tablas:
    """Tabla del orden de Gale para las letras 0..M-1."""

    def __init__(self, M):
        self.M = M
        n = 1 << M
        self.pc = [bin(i).count("1") for i in range(n)]
        # firma[X] = cantidad de letras >= t, para cada t
        firma = []
        for X in range(n):
            firma.append(tuple(self.pc[X >> t] for t in range(M)))
        self.firma = firma
        self._gale = {}

    def gale(self, X, Y):
        k = (X, Y)
        r = self._gale.get(k)
        if r is None:
            fx = self.firma[X]
            fy = self.firma[Y]
            r = all(a <= b for a, b in zip(fx, fy))
            self._gale[k] = r
        return r


def mascara(letras):
    r = 0
    for z in letras:
        r |= 1 << z
    return r


def pref_masc(D):
    res = [0]
    acc = 0
    for blo in D:
        for z in blo:
            acc |= 1 << z
        res.append(acc)
    return res


def transicion_rap(T, pd, pe, g):
    """Transición con máscaras. pd y pe son listas de prefijos."""
    gb = 1 << g
    pc = T.pc
    gale = T.gale
    for P in pd:
        kp = pc[P]
        ok = False
        for V in pe:
            kv = pc[V]
            if kv == kp:
                if gale(P, V):
                    ok = True
                    break
            elif kv == kp + 1:
                if gale(V, P | gb):
                    ok = True
                    break
        if not ok:
            return False
    return True


def viva_dp(T, pb, bloques_e, g):
    """B tiene continuación en la palabra de bloques bloques_e.

    Programación dinámica sobre conjuntos de bloques de E.
    pb: prefijos de B, como máscaras. Devuelve True o False.

    Un prefijo P de B con k letras pide un prefijo de E con k letras
    y P <= V, o uno con k+1 letras y V <= P+g. Los prefijos de E de una
    cadena tienen tamaños distintos. Entonces la condición es local:
    mira dos prefijos seguidos de E.
    """
    pc = T.pc
    gale = T.gale
    gb = 1 << g
    por_tam = {pc[P]: P for P in pb}
    eb = [mascara(b) for b in bloques_e]
    k = len(eb)
    lleno = (1 << k) - 1
    union = [0] * (1 << k)
    for S in range(1, 1 << k):
        bajo = S & (-S)
        i = bajo.bit_length() - 1
        union[S] = union[S ^ bajo] | eb[i]

    def sirve_i(S):
        V = union[S]
        P = por_tam.get(pc[V])
        return P is not None and gale(P, V)

    def sirve_ii(S):
        V = union[S]
        P = por_tam.get(pc[V] - 1)
        return P is not None and gale(V, P | gb)

    llega = [False] * (1 << k)
    llega[0] = True
    # orden creciente de S: todo subconjunto propio es menor
    for S in range(1 << k):
        if not llega[S]:
            continue
        s = pc[union[S]]
        a_s = sirve_i(S)
        hay_s = s in por_tam
        for i in range(k):
            if S >> i & 1:
                continue
            S2 = S | (1 << i)
            if llega[S2]:
                continue
            s2 = pc[union[S2]]
            ok = True
            if hay_s and not a_s:
                # el prefijo de B de s letras pide el servidor por (ii)
                if not (s2 == s + 1 and sirve_ii(S2)):
                    ok = False
            if ok and s2 == s + 2 and (s + 1) in por_tam:
                if not sirve_ii(S2):
                    ok = False
            if ok:
                llega[S2] = True
    return llega[lleno]


def viva_bruta(B, m_arriba, parejas_arriba, g):
    """B tiene continuación. Recorre toda disposición E. Definición literal."""
    for E in disposiciones(m_arriba, parejas_arriba):
        if transicion_lit(B, E, g):
            return E
    return None
