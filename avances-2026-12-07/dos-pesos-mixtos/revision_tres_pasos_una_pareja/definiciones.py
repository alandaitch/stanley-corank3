# definiciones.py
# Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
# Definición literal, escrita desde el §1 de la nota y el §1 de
# TRES_PASOS_DOS_PAREJAS.md. No importa los controles del autor.
#
# Uso: python3 -B definiciones.py
# Corre las autopruebas y escribe un resumen.

from itertools import permutations


def gale(X, Y):
    """X <= Y: para todo umbral, X tiene a lo sumo tantas letras sobre el
    umbral como Y."""
    letras = list(X) + list(Y)
    tope = (max(letras) + 1) if letras else 0
    for t in range(tope + 1):
        if sum(1 for x in X if x >= t) > sum(1 for y in Y if y >= t):
            return False
    return True


def prefijos(D):
    """Uniones de los primeros j bloques. Cuenta el vacío y el total."""
    r = [frozenset()]
    cur = set()
    for b in D:
        cur |= set(b)
        r.append(frozenset(cur))
    return r


def sirve(V, P, g):
    """V sirve a P, con letra nueva g."""
    if len(V) == len(P) and gale(P, V):
        return True
    if len(V) == len(P) + 1 and gale(V, set(P) | {g}):
        return True
    return False


def transicion(D, E, g):
    """D -> E: cada prefijo de D tiene un servidor en E."""
    PE = prefijos(E)
    return all(any(sirve(V, P, g) for V in PE) for P in prefijos(D))


def emparejamientos(n, kmin=0, kmax=None):
    """Emparejamientos parciales de 0..n-1, como tuplas de parejas."""
    if kmax is None:
        kmax = n // 2
    r = []

    def rec(desde, usado, cur):
        if len(cur) >= kmin:
            r.append(tuple(cur))
        if len(cur) == kmax:
            return
        for i in range(desde, n):
            if i in usado:
                continue
            for j in range(i + 1, n):
                if j in usado:
                    continue
                cur.append((i, j))
                rec(i + 1, usado | {i, j}, cur)
                cur.pop()

    rec(0, frozenset(), [])
    return r


def bloques(n, parejas):
    """Bloques de la palabra: parejas y letras sueltas."""
    en = {}
    for a, b in parejas:
        en[a] = b
        en[b] = a
    r = []
    for x in range(n):
        if x not in en:
            r.append((x,))
        elif en[x] > x:
            r.append((x, en[x]))
    return r


def disposiciones(n, parejas):
    """Todos los órdenes de los bloques."""
    return [list(o) for o in permutations(bloques(n, parejas))]


def es_disposicion(D, n, parejas):
    """D usa cada letra una vez y sus bloques son los de la palabra."""
    esperado = sorted(tuple(sorted(b)) for b in bloques(n, parejas))
    return sorted(tuple(sorted(b)) for b in D) == esperado


def lista_ordenada(c, p, q, S, orden_S=None):
    """La lista L_S: S creciente, el bloque [p q], las demás letras de
    W_{c-2} crecientes. orden_S da otro orden para S (límite b)."""
    assert 0 <= p < q <= c - 3
    assert all(0 <= s < p for s in S)
    cab = list(orden_S) if orden_S is not None else sorted(S)
    assert sorted(cab) == sorted(S)
    L = [(s,) for s in cab]
    L.append((p, q))
    for x in range(c - 2):
        if x != p and x != q and x not in S:
            L.append((x,))
    return L


def S_de(D, p):
    """S(D): letras de los bloques anteriores al primer bloque de D con una
    letra mayor o igual que p. Devuelve también ese orden."""
    S = []
    for b in D:
        if any(x >= p for x in b):
            return S
        S.extend(b)
    raise ValueError("D no tiene letras mayores o iguales que p")


def continuaciones(D, n, parejas, g):
    """Todas las disposiciones E de la palabra con D -> E. Fuerza bruta."""
    return [E for E in disposiciones(n, parejas) if transicion(D, E, g)]


def buscar_continuaciones(D, n, parejas, g):
    """Genera las disposiciones E de la palabra con D -> E.
    Arma E bloque por bloque. Poda: un prefijo P de D con |P|+1 letras o
    menos que el prefijo armado ya tiene todos sus servidores posibles.
    Al completar E revisa D -> E entera."""
    PD = prefijos(D)
    bl = bloques(n, parejas)

    def rec(E, PE, usados):
        tam = len(PE[-1])
        for P in PD:
            if len(P) + 1 <= tam and not any(sirve(V, P, g) for V in PE):
                return
        if len(E) == len(bl):
            if transicion(D, E, g):
                yield list(E)
            return
        for i, b in enumerate(bl):
            if i in usados:
                continue
            E.append(b)
            PE.append(PE[-1] | frozenset(b))
            usados.add(i)
            yield from rec(E, PE, usados)
            usados.discard(i)
            PE.pop()
            E.pop()

    yield from rec([], [frozenset()], set())


def tiene_continuacion(D, n, parejas, g):
    for _ in buscar_continuaciones(D, n, parejas, g):
        return True
    return False


def buscar_cadena(L, n1, par1, n2, par2):
    """Busca B de W1 y E de W2 con L -> B -> E. W1 tiene n1 letras."""
    for B in buscar_continuaciones(L, n1, par1, n1 - 1):
        for E in buscar_continuaciones(B, n2, par2, n2 - 1):
            return B, E
    return None


def ternas_de(parejas, punto):
    return [frozenset((a, b, punto)) for a, b in parejas]


def es_sistema(listas_de_ternas):
    """Dos ternas distintas comparten a lo sumo un punto."""
    todas = [t for l in listas_de_ternas for t in l]
    for i in range(len(todas)):
        for j in range(i + 1, len(todas)):
            if len(todas[i] & todas[j]) >= 2:
                return False
    return True


def txt(D):
    return " ".join("[%s]" % " ".join(map(str, b)) if len(b) > 1 else str(b[0])
                    for b in D)


def autopruebas():
    n = 0
    # Orden de Gale: casos a mano.
    assert gale({0, 1}, {0, 1})
    assert gale({0, 1}, {0, 2})
    assert not gale({0, 2}, {0, 1})
    assert gale(set(), {3})
    assert not gale({3}, set())
    assert gale({1}, {0, 2})
    assert not gale({0, 3}, {1, 2})
    assert gale({1, 2}, {0, 3}) is False
    n += 8
    # Ejemplo de Once puntos, §7: W_4 sin parejas, D = 0 1 3 2, sin
    # continuación en W_5 con {1,2} y {3,4}.
    D = [(0,), (1,), (3,), (2,)]
    assert continuaciones(D, 5, ((1, 2), (3, 4)), 4) == []
    n += 1
    # Ejemplo de la nota, §6 (c): W_4 con {0,1},{2,3} y D = 0 2 1.
    assert continuaciones([(0,), (2,), (1,)], 4, ((0, 1), (2, 3)), 3) == []
    n += 1
    # El vacío y el total siempre tienen servidor.
    for par in emparejamientos(3):
        for D in disposiciones(3, par):
            for par2 in emparejamientos(4):
                for E in disposiciones(4, par2):
                    P = prefijos(D)
                    V = prefijos(E)
                    assert sirve(V[0], P[0], 3)
                    assert sirve(V[-1], P[-1], 3)
                    n += 1
    # Cantidades de emparejamientos con a lo sumo dos parejas.
    f = lambda m: 1 + m * (m - 1) // 2 + (m * (m - 1) // 2) * ((m - 2) * (m - 3) // 2) // 2
    for m in range(1, 9):
        assert len(emparejamientos(m, 0, 2)) == f(m)
        n += 1
    # El buscador con poda da lo mismo que la fuerza bruta.
    for par in emparejamientos(4):
        for D in disposiciones(4, par):
            for par2 in emparejamientos(5):
                a = sorted(continuaciones(D, 5, par2, 4))
                b = sorted(buscar_continuaciones(D, 5, par2, 4))
                assert a == b
                n += 1
    # Lista ordenada del ejemplo de la nota: c = 11, p = 1, q = 8.
    assert txt(lista_ordenada(11, 1, 8, [])) == "[1 8] 0 2 3 4 5 6 7"
    assert txt(lista_ordenada(11, 1, 8, [0])) == "0 [1 8] 2 3 4 5 6 7"
    n += 2
    return n


if __name__ == "__main__":
    print("definiciones.py: autopruebas bien:", autopruebas())
