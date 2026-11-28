"""Base propia del revisor. No importa código del autor.

Contiene: cuerpos finitos chicos, planos, espacios al azar, vector h por
definición (conjuntos generadores), verificador de ideales, escaleras,
búsqueda propia de pilas finas y constructor propio del teorema T.
"""
import itertools
import random
import sys
from math import comb
from collections import Counter

sys.setrecursionlimit(100000)

# ------------------------------------------------------------ cuerpos

def campo(q):
    """Devuelve (elementos, suma, producto) de GF(q) para q primo o 4, 8, 9."""
    primos = {2: 2, 3: 3, 5: 5, 7: 7, 11: 11, 13: 13}
    if q in primos:
        return list(range(q)), (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    ext = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 0])}
    p, k, red = ext[q]  # x^k = -(red[0] + red[1] x + ...), polinomio irreducible

    def num(v):
        return sum(c * p ** i for i, c in enumerate(v))

    def vec(n):
        return [(n // p ** i) % p for i in range(k)]

    def suma(a, b):
        return num([(x + y) % p for x, y in zip(vec(a), vec(b))])

    def prod(a, b):
        va, vb = vec(a), vec(b)
        r = [0] * (2 * k)
        for i in range(k):
            for j in range(k):
                r[i + j] = (r[i + j] + va[i] * vb[j]) % p
        for d in range(2 * k - 1, k - 1, -1):
            c = r[d]
            if c:
                r[d] = 0
                for i in range(k):
                    r[d - k + i] = (r[d - k + i] - c * red[i]) % p
        return num(r[:k])

    els = list(range(q))
    # control: grupo multiplicativo
    for a in els[1:]:
        assert any(prod(a, b) == 1 for b in els[1:]), "no es cuerpo"
    return els, suma, prod


def plano_proyectivo(q):
    els, s, m = campo(q)
    pts = []
    for x in els:
        for y in els:
            pts.append((x, y, 1))
    for x in els:
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {v: i for i, v in enumerate(pts)}
    rectas = []
    for (a, b, c) in pts:  # recta a x + b y + c z = 0
        L = [i for i, (x, y, z) in enumerate(pts) if s(s(m(a, x), m(b, y)), m(c, z)) == 0]
        rectas.append(frozenset(L))
    assert len(set(rectas)) == q * q + q + 1
    assert all(len(L) == q + 1 for L in rectas)
    return len(pts), rectas


def restringir(rectas, sub):
    """Espacio inducido sobre sub, renumerado. Devuelve (m, rectas con >=2 puntos)."""
    sub = sorted(sub)
    nuevo = {v: i for i, v in enumerate(sub)}
    S = set(sub)
    out = set()
    for L in rectas:
        I = L & S
        if len(I) >= 2:
            out.add(frozenset(nuevo[v] for v in I))
    return len(sub), list(out)


def plano_afin(q):
    n, R = plano_proyectivo(q)
    inf = max(R, key=lambda L: min(L))  # cualquier recta
    inf = [L for L in R if (q * q) in L and (q * q + q) in L][0]
    return restringir(R, [v for v in range(n) if v not in inf])


def completar(m, grandes):
    """Agrega las rectas de dos puntos que faltan."""
    cub = set()
    out = []
    for L in grandes:
        L = frozenset(L)
        out.append(L)
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in cub, "dos rectas comparten un par"
            cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub:
            out.append(frozenset((a, b)))
    return out


def es_espacio_lineal(m, rectas):
    c = Counter()
    for L in rectas:
        for a, b in itertools.combinations(sorted(L), 2):
            c[(a, b)] += 1
    return len(c) == comb(m, 2) and all(v == 1 for v in c.values())


def espacio_rayos_al_azar(rng, gs, nexts, largo_min=3):
    """p = 0; rayos de tamaños gs; exteriores al azar como transversales parciales."""
    t = len(gs)
    pts = 1
    rayos = []
    for g in gs:
        rayos.append(list(range(pts, pts + g)))
        pts += g
    m = pts
    ray_de = {v: i for i, R in enumerate(rayos) for v in R}
    usados = set()
    ext = []
    for _ in range(nexts):
        ell = rng.randint(largo_min, t)
        for _intento in range(40):
            cuales = rng.sample(range(t), ell)
            L = [rng.choice(rayos[i]) for i in cuales]
            pares = set(itertools.combinations(sorted(L), 2))
            if not (pares & usados):
                usados |= pares
                ext.append(L)
                break
    grandes = [[0] + R for R in rayos if len(R) >= 2] + ext
    # rayos de un punto: recta de dos puntos con p, la agrega completar
    return m, completar(m, grandes)


# ------------------------------------------------------------ vector h

def h_desde_generadores(n, r, S):
    """S[k] = # conjuntos generadores de tamaño k. Devuelve h de la dual.

    T_X(1,x) = sum_k S[k] (x-1)^{k-r} = sum_i h_i x^{n-r-i}.
    """
    d = n - r
    coef = [0] * (d + 1)  # coef[e] de x^e
    for k in range(r, n + 1):
        e = k - r
        for j in range(e + 1):  # (x-1)^e = sum comb(e,j) x^j (-1)^{e-j}
            coef[j] += S[k] * comb(e, j) * (-1) ** (e - j)
    return [coef[d - i] for i in range(d + 1)]


def h_N(m, rectas, pesos):
    """h de N^*, N de rango 3 con clases paralelas de tamaños pesos[v]."""
    n = sum(pesos)
    S = []
    for k in range(n + 1):
        if k == 0:
            S.append(0)
            continue
        ns = sum(comb(w, k) for w in pesos)
        for L in rectas:
            mL = sum(pesos[v] for v in L)
            ns += comb(mL, k) - sum(comb(pesos[v], k) for v in L)
        S.append(comb(n, k) - ns)
    return h_desde_generadores(n, 3, S)


def h_rango2(clases):
    """h de la dual de una matroide de rango 2 con clases paralelas dadas."""
    n = sum(clases)
    S = [0] + [comb(n, k) - sum(comb(g, k) for g in clases) for k in range(1, n + 1)]
    return h_desde_generadores(n, 2, S)


def poly_add(a, b):
    r = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        r[i] += v
    for i, v in enumerate(b):
        r[i] += v
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def poly_shift(a, k):
    return [0] * k + list(a)


# ------------------------------------------------------------ ideales

def verificar(ideal, h):
    """Cierre, pureza y función de Hilbert contra h. Devuelve (ok, motivo)."""
    I = set(ideal)
    dim = len(next(iter(I)))
    for v in I:
        for i in range(dim):
            if v[i] > 0:
                w = list(v)
                w[i] -= 1
                if tuple(w) not in I:
                    return False, "no cerrado en %s" % (v,)
    d = len(h) - 1
    for v in I:
        maximal = True
        for i in range(dim):
            w = list(v)
            w[i] += 1
            if tuple(w) in I:
                maximal = False
                break
        if maximal and sum(v) != d:
            return False, "maximal de grado %d en %s, se esperaba %d" % (sum(v), v, d)
    c = Counter(sum(v) for v in I)
    hh = [c.get(i, 0) for i in range(max(d + 1, max(c) + 1))]
    while len(hh) > 1 and hh[-1] == 0:
        hh.pop()
    hz = list(h)
    while len(hz) > 1 and hz[-1] == 0:
        hz.pop()
    if hh != hz:
        return False, "Hilbert distinto: %s vs %s" % (hh, hz)
    return True, "ok"


def cortes(comp):
    out, acc = [], 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


def escalera(comp):
    """E(comp) = {(x,y): existe corte interno l con y < l <= W-1-x}."""
    W = sum(comp)
    E = set()
    for l in cortes(comp):
        for y in range(l):
            for x in range(W - l):
                E.add((x, y))
    return E


def serie2(E):
    c = Counter(x + y for x, y in E)
    return [c.get(i, 0) for i in range(max(c) + 1)] if E else [0]


# ------------------------------------------------------------ perfiles

def datos(m, rectas, p):
    """Rayos (tamaños sin p, con sus puntos) y exteriores de (N,p)."""
    rayos = [sorted(L - {p}) for L in rectas if p in L]
    ext = [L for L in rectas if p not in L]
    return rayos, ext


def rectas_Q(m, rectas, p):
    """Q = N - p renumerado: (W, rectas con >=2 puntos)."""
    return restringir(rectas, [v for v in range(m) if v != p])


# ------------------------------------------------------------ pilas finas

def buscar_pila(M0, cortes0, objetivo, Wk, limite=2_000_000):
    """Pila fina: pisos de masas M0-1, ..., Wk, cada uno con >=2 partes.

    cortes0: cortes del piso 0 (masa M0) o None si el primer piso es libre.
    objetivo: dict tamaño(>=1) -> número total de partes en todos los pisos.
    Ventana 1: cada corte l' del piso nuevo cumple l' o l'+1 en los cortes previos.
    Devuelve la lista de composiciones o None. Lanza RuntimeError al pasar el límite.
    """
    tam = max(objetivo) if objetivo else 1
    rest0 = [objetivo.get(w, 0) for w in range(tam + 1)]
    if any(v < 0 for v in rest0):
        return None
    masa_total = sum(range(Wk, M0))
    if sum(w * rest0[w] for w in range(tam + 1)) != masa_total:
        return None
    fallas = set()
    nodos = [0]

    def piso(mass, permit, rest, s, prev_key):
        # genera composiciones de mass con cortes en permit (o libres) respetando rest
        sol = []

        def rec(pos, partes):
            nodos[0] += 1
            if nodos[0] > limite:
                raise RuntimeError("limite")
            # cerrar con la parte final
            w = mass - pos
            if partes and w <= tam and rest[w] > 0:
                rest[w] -= 1
                partes.append(w)
                r = siguiente(s, partes, rest)
                if r is not None:
                    return r
                partes.pop()
                rest[w] += 1
            for l in range(pos + 1, mass):
                if permit is not None and l not in permit:
                    continue
                w = l - pos
                if w > tam:
                    break
                if rest[w] == 0:
                    continue
                rest[w] -= 1
                partes.append(w)
                r = rec(l, partes)
                if r is not None:
                    return r
                partes.pop()
                rest[w] += 1
            return None

        return rec(0, [])

    def siguiente(s, partes, rest):
        # partes: composición del piso s (masa M0-s)
        mass = M0 - s
        if mass == Wk:
            if all(v == 0 for v in rest):
                return [list(partes)]
            return None
        cs = set(cortes(partes))
        key = (s, tuple(sorted(cs)), tuple(rest))
        if key in fallas:
            return None
        nm = mass - 1
        permit = {l for l in range(1, nm) if l in cs or (l + 1) in cs}
        r = piso(nm, permit, rest, s + 1, key)
        if r is not None:
            return [list(partes)] + r
        fallas.add(key)
        return None

    rest = list(rest0)
    if M0 - 1 < Wk:
        return None
    if cortes0 is None:
        r = piso(M0 - 1, None, rest, 1, None)
        return r
    cs = set(cortes0)
    permit = {l for l in range(1, M0 - 1) if l in cs or (l + 1) in cs}
    return piso(M0 - 1, permit, rest, 1, None)


def objetivo_Q(W, rectasQ, Wk):
    """Conteos de partes de una pila fina de Q (pesos uno), según la cuenta de (N)."""
    lam = Counter(len(L) for L in rectasQ)
    obj = {}
    for mu in range(2, W + 1):
        v = sum(c for s, c in lam.items() if s > mu) - (1 if Wk > mu else 0)
        if v < 0:
            return None
        if v:
            obj[mu] = v
    masa = sum(range(Wk, W))
    uno = masa - sum(mu * v for mu, v in obj.items())
    if uno < 0:
        return None
    obj[1] = uno
    return obj


def objetivo_general(pesos, rectas, Wk):
    """Conteos de partes de tamaño >=2 de una pila fina de N ponderada (espesores 1).

    n_mu = sum_{nu>mu} (lambda_nu - pi_nu - [Wk=nu]), con pi_nu = sum_{a_v=nu}(d_v - 1).
    """
    n = sum(pesos)
    lam = Counter(sum(pesos[v] for v in L) for L in rectas)
    grado = Counter()
    for L in rectas:
        for v in L:
            grado[v] += 1
    pi = Counter()
    for v, a in enumerate(pesos):
        pi[a] += grado[v] - 1
    obj = {}
    for mu in range(2, n + 1):
        v = sum(lam[nu] - pi[nu] - (1 if nu == Wk else 0) for nu in range(mu + 1, n + 1))
        if v < 0:
            return None
        if v:
            obj[mu] = v
    masa = sum(range(Wk, n))
    uno = masa - sum(mu * v for mu, v in obj.items())
    if uno < 0:
        return None
    obj[1] = uno
    return obj


def ideal_pila(comps, z0=0):
    """Unión de E(comps[s]) x {z0+s}."""
    out = set()
    for s, c in enumerate(comps):
        for (x, y) in escalera(c):
            out.add((x, y, z0 + s))
    return out


def ideal_lema_P(pi, comps, a):
    """Gamma_a = E(pi) x [0,a)  unión  (Gamma' + a e3)."""
    E = escalera(pi)
    out = {(x, y, z) for (x, y) in E for z in range(a)}
    out |= ideal_pila(comps, a)
    return out


def ordenes(gs, limite=200):
    vistos = []
    for perm in itertools.permutations(gs):
        if perm not in vistos:
            vistos.append(perm)
            if len(vistos) >= limite:
                break
    return vistos


# ------------------------------------------------------------ teorema T

def bw_de(ext_tam):
    """b_w = #{exteriores con ell > w}, w >= 1 (incluye exteriores de 2 puntos)."""
    top = max(ext_tam) if ext_tam else 1
    return {w: sum(1 for e in ext_tam if e > w) for w in range(1, top)}


def resolver_T(gs, b, limite=500_000):
    """Busca n_{w,j} (w>=2, 2<=j<=t) del teorema T para el orden gs. Devuelve dict o None."""
    t = len(gs)
    h = [sum(gs[:j]) for j in range(t)]  # h[j] = g_0+...+g_{j-1}; torre j (0-indexada) usa h[j]
    ws = sorted(w for w in b if w >= 2 and b[w] > 0)
    if not ws:
        return {}
    nodos = [0]
    torres = list(range(1, t))

    def multisets(cap, wmax_idx):
        # multisets de anchos de ws con suma <= cap, en orden no creciente
        res = [[]]

        def rec(cap, i, cur):
            for k in range(i, -1, -1):
                w = ws[k]
                if w <= cap:
                    cur.append(w)
                    res.append(list(cur))
                    rec(cap - w, k, cur)
                    cur.pop()
        rec(cap, wmax_idx, [])
        return res

    def rec(idx, deficit, asign):
        nodos[0] += 1
        if nodos[0] > limite:
            raise RuntimeError("limite")
        if all(v <= 0 for v in deficit.values()):
            return dict(asign)
        if idx == len(torres):
            return None
        # cota: capacidad restante
        for w in ws:
            if deficit[w] > 0:
                cap = sum(h[j] * (gs[j] // w) for j in torres[idx:])
                if cap < deficit[w]:
                    return None
        j = torres[idx]
        opciones = multisets(gs[j], len(ws) - 1)
        # primero las que más cubren
        opciones.sort(key=lambda ms: -sum(min(h[j], max(deficit[w], 0)) for w in ms))
        for ms in opciones:
            nd = dict(deficit)
            for w in ms:
                nd[w] -= h[j]
            asign[j] = ms
            r = rec(idx + 1, nd, asign)
            if r is not None:
                return r
            del asign[j]
        return None

    return rec(0, {w: b[w] for w in ws}, {})


def ideal_T(gs, b, asign, a):
    """Construye las marcas del teorema T y el ideal del lema 0 (distancias por fuerza bruta)."""
    t = len(gs)
    W = sum(gs)
    l = [sum(gs[:i + 1]) for i in range(t)]  # l[i] = g_0+...+g_i
    h = [sum(gs[:j]) for j in range(t)]
    # torre j: columnas [W - l[j], W - l[j-1]), filas y < h[j]
    # ranuras: (j, inicio, ancho, altura)
    ranuras = []
    for j, ms in asign.items():
        col = W - l[j]
        for w in sorted(ms, reverse=True):
            ranuras.append([j, col, w, 0])
            col += w
        assert col <= W - l[j - 1]
    for w in sorted(set(x for ms in asign.values() for x in ms)):
        falta = b.get(w, 0)
        for r in ranuras:
            if r[2] == w:
                c = min(h[r[0]], falta)
                r[3] = c
                falta -= c
        assert falta == 0, "no alcanza la altura"
    E = escalera(gs)
    marcas = set()
    filas = max(y for _, y in E) + 1
    conteo = Counter()
    for y in range(filas):
        ancho = max(x for x, yy in E if yy == y) + 1
        seg_de = {}
        for (j, col, w, c) in ranuras:
            if y < h[j] and y >= h[j] - c:
                for x in range(col, col + w):
                    seg_de[x] = (col, w)
        x = 0
        while x < ancho:
            if x in seg_de:
                col, w = seg_de[x]
                marcas.add((col + w - 1, y))
                conteo[w] += 1
                x = col + w
            else:
                marcas.add((x, y))
                conteo[1] += 1
                x += 1
    # distancias por fuerza bruta
    hgt = {}
    for (x, y) in E:
        d = min((u - x) + (v - y) for (u, v) in marcas if u >= x and v >= y)
        hgt[(x, y)] = W - 2 - x - y - d
    ideal = {(x, y, z) for (x, y) in E for z in range(a)}
    for (x, y), hh in hgt.items():
        for z in range(hh):
            ideal.add((x, y, a + z))
    return ideal, conteo
