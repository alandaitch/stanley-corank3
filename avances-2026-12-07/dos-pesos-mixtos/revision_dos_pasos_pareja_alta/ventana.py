#!/usr/bin/env python3
"""La ventana de la nota: cima, (H), intervalo, zona, (E0) a (E3),
tablas del Lema E, cambio del Lema I y proceso de la Proposición K.

Fuente: el texto de DOS_PASOS_PAREJA_ALTA.md, §1 a §4. No usa código ajeno.
"""
from itertools import combinations, product

from nucleo import invertir

# ----------------------------------------------------------------------
# Cimas
# ----------------------------------------------------------------------

def cimas_dos_parejas(c):
    """Toda palabra W_c con exactamente dos parejas.

    Devuelve tuplas (p, q, sep). p y q son las parejas, ordenadas.
    Con sep = True, p es la liviana y q la pesada.
    """
    res = []
    for a, b, d, e in combinations(range(c), 4):
        res.append(((a, b), (d, e), True))
        res.append(((a, d), (b, e), False))
        res.append(((a, e), (b, d), False))
    return res


def cimas_separadas(c):
    """Cimas con dos parejas separadas: tuplas (u, v, x, y), u < v < x < y."""
    return [(a, b, d, e) for a, b, d, e in combinations(range(c), 4)]


def vale_H(c, parejas_medio, x, y):
    """Hipótesis (H). parejas_medio son las parejas de W_{c-1}."""
    g = c - 1
    if y == g:
        return all(x not in p for p in parejas_medio)
    return (x, y) not in parejas_medio


def posiciones(B):
    pos = {}
    for i, blo in enumerate(B):
        for z in blo:
            pos[z] = i
    return pos


# ----------------------------------------------------------------------
# Estructura (E0) a (E3)
# ----------------------------------------------------------------------

class Datos:
    """Datos de una disposición B frente a una cima separada."""

    def __init__(self, B, c, u, v, x, y):
        self.B = B
        self.c = c
        self.g = c - 1
        self.n = c - 2
        self.u, self.v, self.x, self.y = u, v, x, y
        self.casoG = (y == c - 1)
        self.pos = posiciones(B)
        pos = self.pos
        self.I = [z for z in range(x, min(y, self.n) + 1)]
        self.pesadas = [z for z in range(y + 1, self.n + 1)]
        self.misma = (pos[u] == pos[v])
        if pos[u] <= pos[v]:
            self.l1, self.l2 = u, v
        else:
            self.l1, self.l2 = v, u
        if self.casoG:
            self.h1 = self.h2 = x
        elif pos[x] <= pos[y]:
            self.h1, self.h2 = x, y
        else:
            self.h1, self.h2 = y, x
        self.livianas = [blo for blo in B
                         if len(blo) == 2 and blo[0] < x and blo[1] < x]

    def en_zona(self, i):
        return (not self.misma) and self.pos[self.l1] < i < self.pos[self.l2]

    def suelta(self, z):
        return len(self.B[self.pos[z]]) == 1

    def E0(self):
        if self.misma:
            return False
        return all(self.en_zona(self.pos[z]) for z in self.I)

    def E1(self):
        return all(self.suelta(z) for z in self.I)

    def E2(self):
        return all(self.en_zona(self.pos[blo[0]]) for blo in self.livianas)

    def E3(self):
        pos = self.pos
        for a, b in self.livianas:
            i = pos[a]
            if i < pos[self.h1]:
                cota = self.l1
            elif i > pos[self.h2]:
                cota = self.l2
            else:
                cota = min(self.u, self.v)
            if not (a < cota and b < cota):
                return False
        return True

    def estructura(self):
        return self.E0() and self.E1() and self.E2() and self.E3()

    # --- letras pesadas -------------------------------------------------
    def bloques_pesados(self):
        return sorted({self.pos[z] for z in self.pesadas})

    def hip_K_antes(self):
        """Alguna letra de I está antes de todo bloque con letra pesada."""
        bp = self.bloques_pesados()
        if not bp:
            return True
        return any(self.pos[z] < bp[0] for z in self.I)

    def hip_K_despues(self):
        bp = self.bloques_pesados()
        if not bp:
            return True
        return any(self.pos[z] > bp[-1] for z in self.I)

    def rodeada(self):
        """Una letra pesada antes de toda letra de I y otra después."""
        bp = self.bloques_pesados()
        if not bp:
            return False
        pi = [self.pos[z] for z in self.I]
        return bp[0] < min(pi) and bp[-1] > max(pi)


# ----------------------------------------------------------------------
# Tablas del Lema E
# ----------------------------------------------------------------------
# Cada tabla da: los bloques nombrados en orden, las letras quitadas,
# los bloques nuevos con su lugar y V en cada tramo.
# Un tramo es (letras que salen, letras que entran, regla).

def _ordenes_internos(B, todos):
    """Órdenes de las letras dentro de cada pareja de B.

    Con todos = True da los 2^k órdenes. Si no, da dos: creciente y
    decreciente en todas las parejas a la vez.
    """
    pares = [i for i, blo in enumerate(B) if len(blo) == 2]
    if todos:
        for bits in product((0, 1), repeat=len(pares)):
            vuelta = dict(zip(pares, bits))
            yield tuple(tuple(reversed(blo)) if vuelta.get(i) else blo
                        for i, blo in enumerate(B))
    else:
        yield B
        if pares:
            yield tuple(tuple(reversed(blo)) for blo in B)


def armar(Bord, poner, quitar):
    """Arma E. Bord es B con un orden dentro de cada pareja.

    poner: letra -> bloque nuevo, puesto en el lugar de esa letra.
    quitar: letras quitadas. Toda otra letra queda como bloque suelto.
    Devuelve E y, para cada bloque de E, el índice del bloque de B
    que le da lugar.
    """
    E = []
    lugar = []
    for i, blo in enumerate(Bord):
        for z in blo:
            if z in poner:
                E.append(tuple(sorted(poner[z])))
                lugar.append(i)
            elif z in quitar:
                continue
            else:
                E.append((z,))
                lugar.append(i)
    return tuple(E), lugar


def tablas_aplicables(d, modo):
    """Usos de las tablas en la orientación de d (un objeto Datos).

    modo = 'fila': toda fila cuya columna «Orden en B y condición» vale.
    modo = 'cierre': solo los usos que hace el cierre de la prueba, sin
    invertir. El llamador invierte B aparte.

    Devuelve tuplas (nombre, nombrados, poner, quitar, tramos).
    nombrados: una letra por cada bloque nombrado, en el orden de la fila.
    """
    B, pos = d.B, d.pos
    u, v, x, y, g = d.u, d.v, d.x, d.y, d.g
    l1, l2, h1, h2 = d.l1, d.l2, d.h1, d.h2
    res = []
    if d.misma:
        return res
    pares = [blo for blo in B if len(blo) == 2]

    def companera(z):
        blo = B[pos[z]]
        if len(blo) == 1:
            return None
        return blo[0] if blo[1] == z else blo[1]

    if d.casoG:
        if not (pos[l1] < pos[x] < pos[l2]):
            return res
        # G6: [l1 w], x, l2
        w = companera(l1)
        if w is not None and w != x and w != l2:
            # primer punto del cierre: no pide nada más
            res.append(('G6', [l1, x, l2],
                        {l1: (x, g), x: (w,), l2: (u, v)},
                        {l1, w, x, l2},
                        [({l1, w}, {x, g}, 'i'),
                         ({l1}, {g}, 'i'),
                         (set(), {g}, 'ii')]))
        sueltas_uv = d.suelta(u) and d.suelta(v)
        todas_en_zona = all(d.en_zona(pos[blo[0]]) for blo in pares)
        for a, b in pares:
            i = pos[a]
            if x in (a, b) or l1 in (a, b) or l2 in (a, b):
                continue
            # G7: l1, x, [a b], l2 con a < b y l2 < b
            if pos[x] < i < pos[l2] and l2 < b:
                if modo == 'fila' or (sueltas_uv and todas_en_zona):
                    res.append(('G7', [l1, x, a, l2],
                                {l1: (u, v), x: (a,), a: (x, g), l2: (b,)},
                                {l1, x, a, b, l2},
                                [(set(), {l2}, 'ii'),
                                 ({x}, {l2, a}, 'ii'),
                                 ({b}, {l2, g}, 'ii'),
                                 (set(), {g}, 'ii')]))
            # G8: [a b], l1, x, l2 con a < b < x
            if i < pos[l1] and b < x:
                if modo == 'fila' or sueltas_uv:
                    res.append(('G8', [a, l1, x, l2],
                                {a: (x, g), l1: (b,), x: (a,), l2: (u, v)},
                                {a, b, l1, x, l2},
                                [({a, b}, {x, g}, 'i'),
                                 ({a, l1}, {x, g}, 'i'),
                                 ({l1}, {g}, 'i'),
                                 (set(), {g}, 'ii')]))
        return res

    # ---- caso L ----
    if pos[h1] == pos[h2]:
        return res
    if not (pos[l1] < pos[h1] and pos[h2] < pos[l2]):
        return res
    e1 = d.E1()
    e2 = d.E2()
    xy_sueltas = d.suelta(x) and d.suelta(y)
    # L6a: l1, h1, [h2 q], l2
    q = companera(h2)
    if q is not None and q != h1 and q != l1 and q != l2:
        res.append(('L6a', [l1, h1, h2, l2],
                    {l1: (u, v), h1: (q,), h2: (x, y), l2: (g,)},
                    {l1, h1, h2, q, l2},
                    [(set(), {l2}, 'ii'),
                     ({h1}, {l2, q}, 'ii'),
                     (set(), {l2}, 'ii'),
                     (set(), {g}, 'ii')]))
    # L7: [l1 w], h1, h2, l2 con w < x
    w = companera(l1)
    if w is not None and w < x and w != l2:
        if modo == 'fila' or e1:
            res.append(('L7', [l1, h1, h2, l2],
                        {l1: (x, y), h1: (w,), h2: (g,), l2: (u, v)},
                        {l1, w, h1, h2, l2},
                        [({l1, w}, {x, y}, 'i'),
                         ({l1}, {h2}, 'i'),
                         ({l1}, {g}, 'i'),
                         (set(), {g}, 'ii')]))
    for p in pares:
        if any(t in p for t in (l1, l2, h1, h2)):
            continue
        i = pos[p[0]]
        # L6b y L6c: pareja [z q] con x < z < y
        for z, q in ((p[0], p[1]), (p[1], p[0])):
            if not (x < z < y):
                continue
            if modo == 'cierre' and not xy_sueltas:
                continue
            if pos[h2] < i < pos[l2]:
                res.append(('L6b', [l1, h1, h2, z, l2],
                            {l1: (u, v), h1: (q,), h2: (z,), z: (x, y),
                             l2: (g,)},
                            {l1, h1, h2, z, q, l2},
                            [(set(), {l2}, 'ii'),
                             ({h1}, {l2, q}, 'ii'),
                             ({x, y}, {l2, q, z}, 'ii'),
                             (set(), {l2}, 'ii'),
                             (set(), {g}, 'ii')]))
            if pos[h1] < i < pos[h2]:
                res.append(('L6c', [l1, h1, z, h2, l2],
                            {l1: (u, v), h1: (q,), z: (x, y), h2: (z,),
                             l2: (g,)},
                            {l1, h1, h2, z, q, l2},
                            [(set(), {l2}, 'ii'),
                             ({h1}, {l2, q}, 'ii'),
                             ({z}, {l2, h2}, 'ii'),
                             (set(), {l2}, 'ii'),
                             (set(), {g}, 'ii')]))
        a, b = p
        if not (a < b < x):
            continue
        # L8: [a b], l1, h1, h2, l2 con a < b < x
        if i < pos[l1]:
            if modo == 'fila' or e1:
                res.append(('L8', [a, l1, h1, h2, l2],
                            {a: (x, y), l1: (b,), h1: (a,), h2: (g,),
                             l2: (u, v)},
                            {a, b, l1, h1, h2, l2},
                            [({a, b}, {x, y}, 'i'),
                             ({a, l1}, {x, y}, 'i'),
                             ({l1}, {h2}, 'i'),
                             ({l1}, {g}, 'i'),
                             (set(), {g}, 'ii')]))
        # L9a: l1, h1, h2, [a b], l2 con a < b < x y l2 < b
        if pos[h2] < i < pos[l2] and l2 < b:
            if modo == 'fila' or (e1 and e2):
                res.append(('L9a', [l1, h1, h2, a, l2],
                            {l1: (u, v), h1: (a,), h2: (g,), a: (x, y),
                             l2: (b,)},
                            {l1, h1, h2, a, b, l2},
                            [(set(), {l2}, 'ii'),
                             ({h1}, {l2, a}, 'ii'),
                             ({x, y}, {l2, a, g}, 'ii'),
                             ({b}, {l2, g}, 'ii'),
                             (set(), {g}, 'ii')]))
        # L9b: l1, h1, [a b], h2, l2 con a < b < x y l2 < b
        if pos[h1] < i < pos[h2] and l2 < b:
            if modo == 'fila' or (e1 and e2):
                res.append(('L9b', [l1, h1, a, h2, l2],
                            {l1: (u, v), h1: (a,), a: (x, y), h2: (g,),
                             l2: (b,)},
                            {l1, h1, h2, a, b, l2},
                            [(set(), {l2}, 'ii'),
                             ({h1}, {l2, a}, 'ii'),
                             ({b}, {l2, h2}, 'ii'),
                             ({b}, {l2, g}, 'ii'),
                             (set(), {g}, 'ii')]))
    return res


def es_disposicion_de_cima(E, c, u, v, x, y):
    """E tiene los bloques [u v] y [x y] y cada otra letra una vez, suelta."""
    esperado = sorted([(u, v), (x, y)] +
                      [(z,) for z in range(c) if z not in (u, v, x, y)])
    return sorted(E) == esperado


# ----------------------------------------------------------------------
# Lema I
# ----------------------------------------------------------------------

def cambios_lema_I(B, n, forma):
    """Cambios que el Lema I permite en B. forma: 'directa' o 'invertida'.

    Devuelve tuplas (a, b). Sigue el enunciado, con sus tres condiciones.
    """
    pos = posiciones(B)
    res = []
    for b in range(n + 1):
        if len(B[pos[b]]) != 1:
            continue
        if forma == 'directa':
            otras = [z for z in pos if pos[z] < pos[b]]
            cond3 = (b == n) or (pos[n] > pos[b])
        else:
            otras = [z for z in pos if pos[z] > pos[b]]
            cond3 = (b == n) or (pos[n] < pos[b])
        if not otras:
            continue
        if not all(z < b for z in otras):      # condición 1
            continue
        a = max(otras)                         # condición 2
        if len(B[pos[a]]) != 1:
            continue
        if not cond3:                          # condición 3
            continue
        res.append((a, b))
    return res


def cambiar(B, a, b):
    """B con las letras sueltas a y b cambiadas de lugar."""
    res = []
    for blo in B:
        if blo == (a,):
            res.append((b,))
        elif blo == (b,):
            res.append((a,))
        else:
            res.append(blo)
    return tuple(res)


def cambiar_bloques(B, i, j):
    """B con los bloques de índices i y j cambiados de lugar."""
    L = list(B)
    L[i], L[j] = L[j], L[i]
    return tuple(L)


# ----------------------------------------------------------------------
# Proceso de la Proposición K, primera forma
# ----------------------------------------------------------------------

def paso_K(B, c, u, v, x, y):
    """Un paso del proceso, como lo dice la prueba. Devuelve (a, b).

    A: los bloques anteriores a todo bloque con letra pesada.
    b: la letra más pesada de A. a: la letra más pesada anterior a b.
    Lanza AssertionError si algo de la prueba no vale.
    """
    d = Datos(B, c, u, v, x, y)
    bp = d.bloques_pesados()
    fin = bp[0] if bp else len(B)
    letrasA = [z for blo in B[:fin] for z in blo]
    assert letrasA, 'A vacío'
    b = max(letrasA)
    assert b in d.I, 'b fuera de I'
    assert d.suelta(b), 'b no es suelta'
    antes = [z for blo in B[:d.pos[b]] for z in blo]
    assert antes, 'no hay letras antes de b'
    assert all(z < b for z in antes), 'falla la condición 1'
    a = max(antes)
    assert d.suelta(a), 'a no es suelta'
    assert b == d.n or d.pos[d.n] > d.pos[b], 'falla la condición 3'
    return a, b
