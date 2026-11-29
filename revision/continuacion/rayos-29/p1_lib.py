"""Biblioteca propia del revisor (Parte I). No importa código del autor.

Geometría: espacio lineal simple en puntos 0..m-1, lista de todas las rectas.
h(N(a)^*): por vector f de la matroide M = N(a)^* (complementos de generadores de N(a)).
Ideal de una pila fina: celdas explícitas, cierre, pureza y conteo por grado.
"""
import itertools, random
from math import comb


def completar(m, big):
    cub = set()
    for L in big:
        cub.update(itertools.combinations(sorted(L), 2))
    rs = [frozenset(L) for L in big]
    rs += [frozenset(pq) for pq in itertools.combinations(range(m), 2) if pq not in cub]
    return rs


def es_espacio(m, rectas):
    for pq in itertools.combinations(range(m), 2):
        c = sum(1 for L in rectas if pq[0] in L and pq[1] in L)
        if c != 1:
            return False
    return not any(len(L) == m for L in rectas)


def aleatorio(m, intentos=40, tam=(3, 4, 5), rng=random):
    """Espacio lineal aleatorio: agrega rectas largas que no comparten pares."""
    big = []
    usados = set()
    for _ in range(intentos):
        s = rng.choice(tam)
        if s > m - 1:
            continue
        L = rng.sample(range(m), s)
        pares = set(itertools.combinations(sorted(L), 2))
        if pares & usados:
            continue
        big.append(L)
        usados |= pares
    return completar(m, big)


def pg_puntos(q):
    """Plano proyectivo PG(2,q) para q primo."""
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    lines = []
    for P in pts:  # rectas como vectores duales
        S = frozenset(i for i, Q in enumerate(pts) if sum(a * b for a, b in zip(P, Q)) % q == 0)
        lines.append(S)
    return len(pts), list(set(lines))


def subespacio(m, rectas, keep):
    keep = sorted(keep)
    idx = {v: i for i, v in enumerate(keep)}
    out = set()
    for L in rectas:
        S = frozenset(idx[v] for v in L if v in idx)
        if len(S) >= 2:
            out.add(S)
    return len(keep), list(out)


# ------------------------------------------------------------ h por vector f

def h_vector(m, rectas, p, a):
    """h de M = N(a)^*. Cuenta generadores de N(a) por tamaño, sin fórmulas de rectas."""
    n = m - 1 + a
    d = n - 3
    otros = [v for v in range(m) if v != p]
    # sp[s] = cantidad de subconjuntos generadores de N(a) de tamaño s
    sp = [0] * (n + 1)
    linesets = [L for L in rectas]
    for r in range(len(otros) + 1):
        for S in itertools.combinations(otros, r):
            Sset = set(S)
            for j in range(a + 1):
                pts = Sset | ({p} if j > 0 else set())
                if len(pts) < 3:
                    continue
                if any(pts <= L for L in linesets):
                    continue
                sp[r + j] += comb(a, j)
    # independientes de M de tamaño i: generadores de tamaño n-i
    f = [sp[n - i] for i in range(d + 1)]
    # sum f_i (x-1)^{d-i} = sum h_j x^{d-j}
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        e = d - i
        for t in range(e + 1):  # (x-1)^e = sum C(e,t) x^t (-1)^{e-t}
            j = d - t
            h[j] += fi * comb(e, t) * (-1) ** (e - t)
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h


# ------------------------------------------------------------ pilas

def cortes(comp):
    out, s = [], 0
    for w in comp[:-1]:
        s += w
        out.append(s)
    return out


def escalera(comp):
    M = sum(comp)
    cel = set()
    for l in cortes(comp):
        for x in range(M - l):
            for y in range(l):
                cel.add((x, y))
    return cel


def ideal_pila(pila):
    G = set()
    for s, comp in enumerate(pila):
        for (x, y) in escalera(comp):
            G.add((x, y, s))
    return G


def controlar_ideal(G, grado):
    """Devuelve (cerrado, puro, hilbert)."""
    cerr = True
    for (x, y, z) in G:
        for c in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(c) >= 0 and c not in G:
                cerr = False
    puro = True
    for (x, y, z) in G:
        if (x + 1, y, z) in G or (x, y + 1, z) in G or (x, y, z + 1) in G:
            continue
        if x + y + z != grado:
            puro = False
    hil = [0] * (grado + 1 if G else 1)
    for (x, y, z) in G:
        if x + y + z >= len(hil):
            hil += [0] * (x + y + z + 1 - len(hil))
        hil[x + y + z] += 1
    while len(hil) > 1 and hil[-1] == 0:
        hil.pop()
    return cerr, puro, hil


def ventanas_ok(pila):
    for s in range(len(pila) - 1):
        A = set(cortes(pila[s]))
        for l2 in cortes(pila[s + 1]):
            if l2 not in A and (l2 + 1) not in A:
                return False
    return True


def verificar_pila(m, rectas, p, a, pila, hcache=None):
    n = m - 1 + a
    for s, comp in enumerate(pila):
        assert sum(comp) == n - (s + 1), (s, comp, n)
        assert len(comp) >= 2
    if not ventanas_ok(pila):
        return False, "ventanas"
    G = ideal_pila(pila)
    c, pu, hil = controlar_ideal(G, n - 3)
    key = (p, a)
    if hcache is not None and key in hcache:
        h = hcache[key]
    else:
        h = h_vector(m, rectas, p, a)
        if hcache is not None:
            hcache[key] = h
    if not c:
        return False, "no cerrado"
    if not pu:
        return False, "no puro"
    if hil != h:
        return False, "hilbert %s vs h %s" % (hil, h)
    return True, "ok"


# ------------------------------------------------------------ perfil de rayos

def perfil(m, rectas, p, L):
    rayos = [R for R in rectas if p in R]
    g = {R: len(R) - 1 for R in rayos}
    otros = sorted((len(R) - 1 for R in rayos if R != L), reverse=True)
    ext = sorted((len(R) for R in rectas if p not in R), reverse=True)
    return len(L) - 1, otros, ext
