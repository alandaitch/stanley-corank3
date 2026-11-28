#!/usr/bin/env python3
"""Seccion 4 del informe: de las cadenas al ideal Gamma. Codigo propio del revisor.

Arma los pisos, las escaleras y el ideal. Chequea cortes, anidamiento,
cierre por divisores, pureza y cantidades por grado.
"""
from math import comb


class FallaGamma(Exception):
    """Falla una afirmacion de la seccion 4."""


def tam(cad, s):
    """Tamano del ladrillo de la cadena en el piso s."""
    return 1 + sum(1 for t in cad if t >= s)


def arma_pisos(n, k, cads, rng=None, quita=0):
    """Devuelve las composiciones de los pisos 1..k como listas de [tamano, cadena].

    cadena = -1 marca una unidad suelta. rng mezcla el orden inicial.
    quita: unidad suelta que se borra si nadie pierde. 0 = ultima, 1 = primera, 2 = al azar.
    """
    partes = [[tam(c, 1), j] for j, c in enumerate(cads)]
    sueltas = n - 1 - sum(x[0] for x in partes)
    if sueltas < 0:
        raise FallaGamma("piso 1: los ladrillos superan n - 1")
    partes += [[1, -1] for _ in range(sueltas)]
    if rng is not None:
        rng.shuffle(partes)
    pisos = [[x[:] for x in partes]]
    for s in range(1, k):
        afect = [a for a, (w, j) in enumerate(partes) if j >= 0 and s in cads[j]]
        nuevo = []
        if afect:
            ult = afect[-1]
            conj = set(afect)
            for a, (w, j) in enumerate(partes):
                if a in conj:
                    if cads[j].count(s) != 1:
                        raise FallaGamma("un ladrillo pierde mas de una unidad")
                    w2 = w - 1
                    nuevo.append([w2, j if w2 >= 2 else -1])
                    if a != ult:
                        nuevo.append([1, -1])
                else:
                    nuevo.append([w, j])
        else:
            unidades = [a for a, (w, j) in enumerate(partes) if j < 0]
            if not unidades:
                raise FallaGamma("no hay unidad suelta para quitar")
            if quita == 0:
                b = unidades[-1]
            elif quita == 1:
                b = unidades[0]
            else:
                b = rng.choice(unidades)
            nuevo = [x for a, x in enumerate(partes) if a != b]
        partes = nuevo
        pisos.append([x[:] for x in partes])
    return pisos


def cortes(comp):
    """Sumas parciales internas."""
    out, t = [], 0
    for w, _ in comp[:-1]:
        t += w
        out.append(t)
    return out


def chequea_pisos(n, k, cads, pisos):
    """Chequea totales, ladrillos, dos partes y la regla de cortes."""
    previo = None
    for s in range(1, k + 1):
        comp = pisos[s - 1]
        W = n - s
        if sum(w for w, _ in comp) != W:
            raise FallaGamma("piso %d: total distinto de n - s" % s)
        if len(comp) < 2:
            raise FallaGamma("piso %d: menos de dos partes" % s)
        esperado = sorted(tam(c, s) for c in cads if c and c[0] >= s)
        hay = sorted(w for w, j in comp if j >= 0)
        if esperado != hay:
            raise FallaGamma("piso %d: ladrillos distintos de los previstos" % s)
        if any(w != 1 for w, j in comp if j < 0):
            raise FallaGamma("piso %d: unidad suelta de tamano distinto de uno" % s)
        if any(w != tam(cads[j], s) for w, j in comp if j >= 0):
            raise FallaGamma("piso %d: ladrillo con tamano de otra cadena" % s)
        cs = set(cortes(comp))
        if previo is not None:
            for l in cs:
                if l not in previo and l + 1 not in previo:
                    raise FallaGamma("piso %d: corte %d sin corte anterior" % (s, l))
        previo = cs


def perfil_escalera(W, cs):
    """ancho[y] = cantidad de x con (x, y) en la escalera."""
    cs = sorted(cs)
    ancho = []
    a = 0
    for y in range(cs[-1] if cs else 0):
        while cs[a] <= y:
            a += 1
        ancho.append(W - cs[a])
    return ancho


def arma_gamma(n, k, pisos):
    """Devuelve el conjunto de celdas (x, y, z) de Gamma."""
    celdas = set()
    for s in range(1, k + 1):
        W = n - s
        for l in cortes(pisos[s - 1]):
            for x in range(W - l):
                for y in range(l):
                    celdas.add((x, y, s - 1))
    return celdas


def chequea_gamma(n, celdas, h):
    """Chequea ideal de orden, pureza y cantidades por grado contra h."""
    for (x, y, z) in celdas:
        if x and (x - 1, y, z) not in celdas:
            raise FallaGamma("no cierra por divisores en x")
        if y and (x, y - 1, z) not in celdas:
            raise FallaGamma("no cierra por divisores en y")
        if z and (x, y, z - 1) not in celdas:
            raise FallaGamma("no cierra por divisores en z")
    cuenta = [0] * (n - 2)
    for (x, y, z) in celdas:
        g = x + y + z
        if g > n - 3:
            raise FallaGamma("monomio de grado mayor que n - 3")
        cuenta[g] += 1
        if g < n - 3 and (x + 1, y, z) not in celdas and (x, y + 1, z) not in celdas \
                and (x, y, z + 1) not in celdas:
            raise FallaGamma("maximal de grado menor que n - 3")
    if cuenta != list(h):
        raise FallaGamma("cantidades por grado distintas: %s contra %s" % (cuenta, list(h)))
    return cuenta


def hilbert_por_perfiles(n, k, pisos):
    """Variante sin conjunto de celdas. Chequea ideal y pureza con perfiles. Devuelve cantidades por grado."""
    cuenta = [0] * (n - 2)
    previo = None
    for s in range(1, k + 1):
        W = n - s
        an = perfil_escalera(W, cortes(pisos[s - 1]))
        if any(an[y] < an[y + 1] for y in range(len(an) - 1)) or not an or an[-1] <= 0:
            raise FallaGamma("perfil no decreciente")
        if previo is not None:
            if len(an) > len(previo) or any(an[y] > previo[y] for y in range(len(an))):
                raise FallaGamma("escaleras no anidadas")
        z = s - 1
        for y, a in enumerate(an):
            # celdas (x, y, z) con x < a
            for x in range(a):
                cuenta[x + y + z] += 1
        previo = an
    return cuenta


def chequea_pureza_perfiles(n, k, pisos):
    """Pureza con perfiles: cada celda sin vecina superior tiene grado n - 3."""
    perf = [perfil_escalera(n - s, cortes(pisos[s - 1])) for s in range(1, k + 1)]

    def esta(x, y, z):
        return z < k and y < len(perf[z]) and x < perf[z][y]
    for z in range(k):
        an = perf[z]
        for y, a in enumerate(an):
            x = a - 1                       # ultima celda de la fila
            if esta(x, y + 1, z) or esta(x, y, z + 1):
                continue
            if x + y + z != n - 3:
                raise FallaGamma("maximal de grado %d" % (x + y + z))
    return True


# ---------------------------------------------------------------- vector h

def h_por_tamanos(n, tamanos):
    """Vector h desde n y los tamanos de todas las rectas. Formula de la seccion 4."""
    num = [0] * (n + 1)
    num[0] = 1
    for t in tamanos:
        num[n - t] -= 1
    return [sum(num[j] * comb(d - j + 2, 2) for j in range(d + 1)) for d in range(n - 2)]


def h_por_definicion(n, lineas):
    """Vector h de M = N* por definicion.

    I es independiente en M si algun base de N evita I. Base de N: terna no alineada.
    """
    en_recta = set()
    for L in lineas:
        L = sorted(L)
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                for c in range(b + 1, len(L)):
                    en_recta.add((L[a], L[b], L[c]))
    bases = []
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                if (a, b, c) not in en_recta:
                    bases.append((1 << a) | (1 << b) | (1 << c))
    d = n - 3
    f = [0] * (d + 1)
    lleno = (1 << n) - 1
    for I in range(1 << n):
        t = bin(I).count("1")
        if t > d:
            continue
        resto = lleno ^ I
        if any(B & resto == B for B in bases):
            f[t] += 1
    h = []
    for j in range(d + 1):
        h.append(sum((-1) ** (j - i) * comb(d - i, j - i) * f[i] for i in range(j + 1)))
    return h


def h_por_definicion2(n, lineas):
    """Vector h de M = N* por definicion, para n mayor.

    Un conjunto no genera N si cabe en una recta. Los enumera como mascaras, sin repetir.
    Los independientes de M de tamano i son los complementos de generadores de tamano n - i.
    Sirve si las rectas tienen pocos puntos.
    """
    no_gen = set()
    for L in lineas:
        pts = sorted(L)
        t = len(pts)
        for sub in range(1 << t):
            mask = 0
            for a in range(t):
                if sub >> a & 1:
                    mask |= 1 << pts[a]
            no_gen.add(mask)
    cuenta = [0] * (n + 1)
    for mask in no_gen:
        cuenta[bin(mask).count("1")] += 1
    d = n - 3
    f = [comb(n, i) - cuenta[n - i] for i in range(d + 1)]
    return [sum((-1) ** (j - i) * comb(d - i, j - i) * f[i] for i in range(j + 1)) for j in range(d + 1)]
