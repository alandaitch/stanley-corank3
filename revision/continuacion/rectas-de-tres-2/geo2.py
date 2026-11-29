"""Herramientas propias del revisor para la segunda parte de rectas de tres puntos.

No importa código del autor. Usa solo la biblioteca estándar.
Geometría, órdenes de borrado Pa y R1, pisos, buscador exacto de pilas y anidamiento.
"""
import itertools


class Geo:
    """Espacio lineal sobre 0..m-1. Las ternas dadas son las rectas de 3 puntos."""

    def __init__(self, m, ternas):
        self.m = m
        self.tercero = {}
        for t in ternas:
            assert len(set(t)) == 3
            for x, y in itertools.permutations(t, 2):
                z = (set(t) - {x, y}).pop()
                assert (x, y) not in self.tercero, "dos ternas comparten un par"
                self.tercero[(x, y)] = z
        self.ternas = [tuple(sorted(t)) for t in ternas]

    def colineal(self, Q):
        Q = sorted(Q)
        if len(Q) <= 2:
            return True
        if len(Q) > 3:
            return False
        return self.tercero.get((Q[0], Q[1])) == Q[2]

    def bloques(self, c, Q):
        """Bloques del piso de centro c sobre Q - c. Cada bloque es una tupla ordenada."""
        resto = sorted(set(Q) - {c})
        usados = set()
        out = []
        for x in resto:
            if x in usados:
                continue
            z = self.tercero.get((c, x))
            if z is not None and z in resto:
                b = (x, z) if x < z else (z, x)
            else:
                b = (x,)
            usados.update(b)
            out.append(b)
        return out


def orden_r1(geo, a, p1):
    """R1: primer centro p1; después el punto de peso máximo, desempate por número."""
    Q = set(range(geo.m)) - {p1}
    orden = [p1]
    while not geo.colineal(Q):
        c = min(Q, key=lambda x: (-a[x], x))
        orden.append(c)
        Q.discard(c)
    return orden


def primer_centro_pa(geo, a, variante):
    """Primer centro de Pa. variante 'A' o 'B' solo actúa si la recta h1 h2 no tiene tercer punto."""
    r = sorted(range(geo.m), key=lambda x: (-a[x], x))
    h1, h2 = r[0], r[1]
    z = geo.tercero.get((h1, h2))
    if z is not None:
        return z, "tercero"
    return (h1, "A") if variante == "A" else (h2, "B")


def pisos(geo, orden):
    """Bloques de cada piso. Controla rango 3 de cada Q_s y fin colineal."""
    Q = set(range(geo.m))
    out = []
    for c in orden:
        assert not geo.colineal(Q)
        out.append(geo.bloques(c, Q))
        Q.discard(c)
    assert geo.colineal(Q)
    return out


def cortes_de(masas):
    acc, out = 0, []
    for w in masas[:-1]:
        acc += w
        out.append(acc)
    return out


def en_ventana(lp, cortes_inf, t):
    return any(lp <= l <= lp + t for l in cortes_inf)


def anida(masas_inf, masas_sup, t):
    ci = cortes_de(masas_inf)
    return all(en_ventana(lp, ci, t) for lp in cortes_de(masas_sup))


def perms_distintas(seq):
    """Permutaciones distintas de una lista de valores (con repetidos)."""
    return sorted(set(itertools.permutations(seq)))


def buscar_pila(a, P, orden):
    """Buscador exacto por órdenes vivos, de arriba hacia abajo.

    P: bloques por piso. orden: orden de borrado.
    vivos[s]: dict sucesión de masas -> sucesión del piso s+1 que la sigue (testigo).
    Devuelve (lista de órdenes de bloques por piso, número de vivos por piso) o (None, conteo).
    """
    k = len(P)
    masas = [[sum(a[x] for x in b) for b in Ps] for Ps in P]
    vivos = [None] * k
    vivos[k - 1] = {s: None for s in perms_distintas(masas[k - 1])}
    for s in range(k - 2, -1, -1):
        t = a[orden[s + 1]]
        sup = sorted(masas[s + 1])
        Wsup = sum(sup)
        vs = vivos[s + 1]
        nuevo = {}
        for inf in perms_distintas(masas[s]):
            ci = cortes_de(inf)
            hallado = None
            # DFS sobre el orden superior con poda por cortes
            pila = [(0, tuple(), tuple(sup))]
            while pila and hallado is None:
                acc, pref, rest = pila.pop()
                if not rest:
                    if pref in vs:
                        hallado = pref
                    continue
                vistos = set()
                for j, w in enumerate(rest):
                    if w in vistos:
                        continue
                    vistos.add(w)
                    nacc = acc + w
                    nrest = rest[:j] + rest[j + 1:]
                    if nrest and not en_ventana(nacc, ci, t):
                        continue
                    pila.append((nacc, pref + (w,), nrest))
            if hallado is not None:
                nuevo[inf] = hallado
        vivos[s] = nuevo
    conteo = [len(v) for v in vivos]
    if not vivos[0]:
        return None, conteo
    # reconstruir sucesiones de masas y después órdenes de bloques
    seqs = [next(iter(vivos[0]))]
    for s in range(k - 1):
        seqs.append(vivos[s][seqs[-1]])
    pila_bloques = []
    for s in range(k):
        libres = list(P[s])
        ob = []
        for w in seqs[s]:
            b = next(b for b in libres if sum(a[x] for x in b) == w)
            libres.remove(b)
            ob.append(b)
        pila_bloques.append(ob)
    return pila_bloques, conteo


def es_pila_anidada(geo, a, orden, pila_bloques):
    """Control independiente: bloques reales, partición y anidamiento de cada transición."""
    P = pisos(geo, orden)
    for s in range(len(P)):
        assert sorted(map(tuple, pila_bloques[s])) == sorted(P[s])
    for s in range(len(P) - 1):
        mi = [sum(a[x] for x in b) for b in pila_bloques[s]]
        ms = [sum(a[x] for x in b) for b in pila_bloques[s + 1]]
        if not anida(mi, ms, a[orden[s + 1]]):
            return False
    return True
