"""Núcleo propio del revisor (Parte II). No usa el código del autor.

- geometría desde catalog3_10.pkl
- h(N(a)^*) por actividad externa de bases de N(a)
- D' (C27, sección 2) sobre un tablero genérico
- pila de la sección 4 de C27 con un ladrillo designado al final
- ideales, control de cierre, pureza y función de Hilbert
- torre mixta, tablero B_j, ideal pegado del Lema 14
"""
import itertools, pickle, os, random
from collections import Counter

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))


def catalogo(m):
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    out = []
    for big in d[m]:
        if any(len(L) == m for L in big):
            continue
        out.append(completar(m, [tuple(sorted(L)) for L in big]))
    return out


def completar(m, big):
    cub = set()
    for L in big:
        cub.update(itertools.combinations(sorted(L), 2))
    rs = [frozenset(L) for L in big]
    rs += [frozenset(pq) for pq in itertools.combinations(range(m), 2) if pq not in cub]
    return rs


def es_espacio_lineal(m, rectas):
    c = Counter()
    for L in rectas:
        for pq in itertools.combinations(sorted(L), 2):
            c[pq] += 1
    return all(c[pq] == 1 for pq in itertools.combinations(range(m), 2))


# ------------------------------------------------------------ h por bases

def h_dual_bases(m, rectas, pesos):
    """h(M^*) para M = N con pesos (clases paralelas). Por actividad externa.
    h_i = #{B base de N(pesos): ext(B) = r(M^*) - i}, r(M^*) = n - 3."""
    elems = []
    for x in range(m):
        for c in range(pesos[x]):
            elems.append(x)
    n = len(elems)
    col = set()
    for L in rectas:
        if len(L) >= 3:
            for tr in itertools.combinations(sorted(L), 3):
                col.add(tr)

    def colineal(a, b, c):
        return tuple(sorted((a, b, c))) in col

    cnt = Counter()
    for B in itertools.combinations(range(n), 3):
        u = [elems[i] for i in B]
        if len(set(u)) < 3 or colineal(*u):
            continue
        ext = 0
        for e in range(n):
            if e in B:
                continue
            ue = elems[e]
            circ = None
            for b in B:
                if elems[b] == ue:
                    circ = (e, b)
                    break
            if circ is None:
                for b1, b2 in itertools.combinations(B, 2):
                    if colineal(ue, elems[b1], elems[b2]):
                        circ = (e, b1, b2)
                        break
            if circ is None:
                circ = (e,) + B
            if min(circ) == e:
                ext += 1
        cnt[ext] += 1
    r = n - 3
    h = [0] * (r + 1)
    for ext, c in cnt.items():
        h[r - ext] += c
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h


def h_rango2(clases):
    """h del dual de una matroide de rango 2 sin lazos con clases paralelas."""
    elems = []
    for i, g in enumerate(clases):
        elems += [i] * g
    n = len(elems)
    cnt = Counter()
    for B in itertools.combinations(range(n), 2):
        if elems[B[0]] == elems[B[1]]:
            continue
        ext = 0
        for e in range(n):
            if e in B:
                continue
            circ = None
            for b in B:
                if elems[b] == elems[e]:
                    circ = (e, b)
            if circ is None:
                circ = (e,) + B
            if min(circ) == e:
                ext += 1
        cnt[ext] += 1
    r = n - 2
    h = [0] * (r + 1)
    for ext, c in cnt.items():
        h[r - ext] += c
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h


# ------------------------------------------------------------ D'

def dprima(filas, k, dem):
    """D' de C27 sección 2. filas: lista de longitudes. dem: dem[i-1]=R_i.
    Devuelve lista de cadenas (cada una lista de etiquetas por nivel 1..), o None si falla."""
    libres = sorted(filas, reverse=True)
    nu = [0] + list(dem)
    p = len(dem)
    cadenas = []
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            return cadenas
        if len(libres) <= p:
            return None
        fp = libres[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad.append(u[i])
            libres = libres[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                rho = nu[i]
                cad.append(rho)
                veces = 2 if i == 1 else 1
                for _ in range(veces):
                    cand = [j for j, f in enumerate(libres) if f >= rho]
                    if not cand:
                        return None
                    j = max(cand, key=lambda j: (-libres[j], j))  # menor suficiente
                    libres.pop(j)
                nu[i] = 0
        if cad:
            cadenas.append(cad)
        p = q
        if p == 0:
            return cadenas


def control_cadenas(cads, dem, cap, k):
    """(C1) sumas por nivel, monotonía, (C2) capacidad: cap(s) filas >= s."""
    J = len(dem)
    for c in cads:
        for a, b in zip(c, c[1:]):
            if not (a > b or a == b == k):
                return False
        if any(x < 1 or x > k for x in c):
            return False
    for i in range(J):
        if sum(c[i] for c in cads if len(c) > i) != dem[i]:
            return False
    for s in range(1, k + 1):
        T = sum(1 + sum(1 for x in c if x >= s) for c in cads if c[0] >= s)
        if T > cap(s):
            return False
    return True


def pila_de_cadenas(cads, Wtot, kpisos, designada=None, rng=None):
    """Sección 4 de C27. Piso s tiene suma Wtot - s. designada: índice de cadena puesta al final.
    Devuelve lista de composiciones (listas de enteros)."""
    rng = rng or random.Random(0)

    def tam(ci, s):
        return 1 + sum(1 for x in cads[ci] if x >= s)

    vivos = [ci for ci in range(len(cads)) if cads[ci][0] >= 1]
    otros = [ci for ci in vivos if ci != designada]
    rng.shuffle(otros)
    M1 = Wtot - 1
    nun = M1 - sum(tam(ci, 1) for ci in vivos)
    if nun < 0:
        return None
    items = [("B", ci) for ci in otros] + [("U", None)] * nun
    rng.shuffle(items)
    if designada is not None and designada in vivos:
        items.append(("B", designada))
    # normalizar ladrillos de tamaño 1
    pisos = []
    for s in range(1, kpisos + 1):
        items = [("U", None) if (it[0] == "B" and tam(it[1], s) == 1) else it for it in items]
        comp = [tam(it[1], s) if it[0] == "B" else 1 for it in items]
        assert sum(comp) == Wtot - s, (sum(comp), Wtot - s)
        pisos.append(comp)
        if s == kpisos:
            break
        afect = [idx for idx, it in enumerate(items) if it[0] == "B" and tam(it[1], s + 1) < tam(it[1], s)]
        for idx in afect:
            assert tam(items[idx][1], s) - tam(items[idx][1], s + 1) == 1
        nuevo = []
        if afect:
            ult = afect[-1]
            for idx, it in enumerate(items):
                nuevo.append(it)
                if idx in afect and idx != ult:
                    nuevo.append(("U", None))
        else:
            us = [idx for idx, it in enumerate(items) if it[0] == "U"]
            if not us:
                return None
            quita = rng.choice(us)
            nuevo = [it for idx, it in enumerate(items) if idx != quita]
        items = nuevo
    return pisos


def escalera(comp):
    M = sum(comp)
    cuts = list(itertools.accumulate(comp))[:-1]
    pts = set()
    for l in cuts:
        for u in range(M - l):
            for v in range(l):
                pts.add((u, v))
    return pts


def ideal_de_pisos(pisos):
    G = set()
    for s, comp in enumerate(pisos):
        for (u, v) in escalera(comp):
            G.add((u, v, s))
    return G


def verificar(G, h, grado):
    """cierre, pureza de grado 'grado', y conteo por grado igual a h."""
    for (x, y, z) in G:
        for d in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(d) >= 0 and d not in G:
                return "cierre"
    for (x, y, z) in G:
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            if x + y + z != grado:
                return "pureza"
    c = Counter(x + y + z for (x, y, z) in G)
    hh = [c[i] for i in range(max(c) + 1)] if c else [0]
    if hh != list(h):
        return "hilbert %s vs %s" % (hh[:12], list(h)[:12])
    return "ok"


# ------------------------------------------------------------ geometría (N,p)

def datos(m, rectas, p):
    rayos = [L - {p} for L in rectas if p in L]
    ext = [L for L in rectas if p not in L]
    return rayos, ext


def Q_rectas(m, rectas, p):
    """rectas de Q = N\\p, renumerando puntos."""
    pts = [x for x in range(m) if x != p]
    idx = {x: i for i, x in enumerate(pts)}
    rs = []
    for L in rectas:
        L2 = frozenset(idx[x] for x in L if x != p)
        if len(L2) >= 2:
            rs.append(L2)
    return m - 1, rs, idx


def dprima_Q(Wq, rsQ, L0):
    """D' para Q con recta final L0. Devuelve (cads, k, R, cadena_primera_idx) o None."""
    K = len(L0)
    k = Wq - K
    sec = [L for L in rsQ if L != L0]
    J = max(len(L) for L in sec) - 2 if sec else 0
    R = [sum(max(len(L) - 1 - i, 0) for L in sec) for i in range(1, J + 1)]
    filas = [k] * K + list(range(1, k))
    cads = dprima(filas, k, R)
    return cads, k, R, J


def lambdas(k, R):
    c = [min(k, r) for r in R]
    return [1 + sum(1 for ci in c if ci >= s) for s in range(1, k + 1)]


def torre_mixta(gT, theta):
    z = lambda u: sum(max(g - u, 0) for g in gT)
    zt = z(theta)
    alta = []
    for s in range(1, zt + 1):
        u, cnt = 1, 0
        while z(u) >= s:
            cnt += 1
            u += 1
        alta.append(cnt)
    baja = []
    for g in sorted(gT, key=lambda g: -min(g, theta)):
        baja += list(range(min(g, theta) - 1, -1, -1))
    return alta + baja


def es_T_torre(js, gT):
    ms = Counter()
    for g in gT:
        for v in range(g):
            ms[v] += 1
    if Counter(js) != ms:
        return False
    if js and js[-1] != 0:
        return False
    return all(js[i + 1] >= js[i] - 1 for i in range(len(js) - 1))


def tablero_B(W, js):
    B = set()
    for z in range(len(js)):
        for y in range(W - z - 1 - js[z]):
            B.add((y, z))
    return B


def esquinas(js):
    kT = len(js)
    return [s for s in range(1, kT + 1) if s == kT or js[s] >= js[s - 1]]


def pegar(B, Gq, a):
    G = set()
    for (y, z) in B:
        for x in range(a):
            G.add((x, y, z))
    for (x, y, z) in Gq:
        G.add((x + a, y, z))
    return G
