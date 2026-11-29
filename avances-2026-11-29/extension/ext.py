"""Lema de extension E(d): medicion por estados.

Estado: (m, big, a, T). m puntos, big = rectas de 3 o mas puntos, a = pesos, T = certificado.
Paso: elemento nuevo e. Es paralelo a un punto, o es un punto nuevo sobre d rectas
previas disjuntas de a pares (cada una con 2 o mas puntos) y generico en lo demas.
Busqueda del paso: la regla de construir.py (firma monotona, regla de la recta), con salida temprana.
Verificador propio: ideal de orden puro y funcion de Hilbert contra h por conteo de generadores.

Uso: python3 ext.py <semilla> <tope_pesos> <segundos> <m_min> <m_max> <etiqueta>
"""
import itertools
import os
import random
import sys
import time
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "general")))
import geom_local  # noqa: F401,E402
import geom  # noqa: E402

REG = os.path.join(AQUI, "registros")


# ------------------------------------------------------------ verificador propio
_cache_h = {}


def h_propio(m, big, a):
    """h del dual: suma sobre conjuntos generadores A de y^(n-|A|) (1-y)^(|A|-3)."""
    clave = (m, tuple(sorted(tuple(sorted(L)) for L in big)), tuple(a))
    if clave in _cache_h:
        return _cache_h[clave]
    n = sum(a)
    Ls = [frozenset(x) for x in big]
    pol = [[0] + [comb(a[p], k) for k in range(1, a[p] + 1)] for p in range(m)]
    f = [0] * (n + 1)
    for r in range(3, m + 1):
        for S in itertools.combinations(range(m), r):
            fs = frozenset(S)
            if any(fs <= x for x in Ls):
                continue
            q = [1]
            for p in S:
                nq = [0] * (len(q) + len(pol[p]) - 1)
                for i, x in enumerate(q):
                    if x:
                        for j, y in enumerate(pol[p]):
                            nq[i + j] += x * y
                q = nq
            for k, x in enumerate(q):
                f[k] += x
    h = [0] * (n - 2)
    for k in range(3, n + 1):
        if f[k]:
            for j in range(k - 3 + 1):
                h[n - k + j] += f[k] * comb(k - 3, j) * (-1) ** j
    _cache_h[clave] = h
    return h


def hilb_propio(T, d):
    S = set()
    for (a, b, c) in T:
        for x in range(a + 1):
            for y in range(b + 1):
                for z in range(c + 1):
                    S.add((x, y, z))
    cnt = [0] * (d + 1)
    for mm in S:
        cnt[sum(mm)] += 1
    return cnt, S


def es_certificado(T, m, big, a):
    d = sum(a) - 3
    if any(sum(t) != d for t in T):
        return False
    return hilb_propio(T, d)[0] == h_propio(m, big, a)


def verificar_paso(T, f, V, m2, big2, a2):
    """Control propio del paso completo: firma monotona, regla de la recta, certificado."""
    for t, k in zip(T, f):
        o = [j for j in range(3) if j != k]
        for t2, k2 in zip(T, f):
            if t2[k] >= t[k] and t2[o[0]] <= t[o[0]] and t2[o[1]] <= t[o[1]] and k2 != k:
                return False
    U = []
    for t, k in zip(T, f):
        q = list(t)
        q[k] += 1
        U.append(tuple(q))
    for v in V:
        for t, k in zip(T, f):
            o = [j for j in range(3) if j != k]
            if v[k] - 1 >= t[k] and v[o[0]] <= t[o[0]] and v[o[1]] <= t[o[1]]:
                return False
    if len(set(U + list(V))) != len(U) + len(V):
        return False
    return es_certificado(U + list(V), m2, big2, a2)


# ------------------------------------------------------------ busqueda del paso
class Tope(Exception):
    pass


def gen_firmas(T, rng):
    k = len(T)
    cono = [[[] for _ in range(3)] for _ in range(k)]
    for u in range(k):
        for v in range(k):
            if u == v:
                continue
            for i in range(3):
                if T[v][i] >= T[u][i] and all(T[v][j] <= T[u][j] for j in range(3) if j != i):
                    cono[u][i].append(v)
    conoset = [[set(c) for c in cc] for cc in cono]
    f = [-1] * k

    def rec(u):
        if u == k:
            yield tuple(f)
            return
        ejes = [0, 1, 2]
        if rng is not None:
            rng.shuffle(ejes)
        for i in ejes:
            ok = True
            for v in cono[u][i]:
                if v < u and f[v] != i:
                    ok = False
                    break
            if ok:
                for v in range(u):
                    if i != f[v] and u in conoset[v][f[v]]:
                        ok = False
                        break
            if ok:
                f[u] = i
                yield from rec(u + 1)
                f[u] = -1

    yield from rec(0)


def buscar(T, h, rng, tope, solo_eje=False):
    """Devuelve (T ordenado, firma, V) o None. Lanza Tope si agota el presupuesto."""
    d = len(h) - 1
    T = sorted(T)
    nuevas = h[d] - len(T)
    if nuevas < 0:
        return None
    tops = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    if solo_eje:
        firmas = iter([(i,) * len(T) for i in range(3)])
    else:
        firmas = gen_firmas(T, rng)
    nodos = [0]
    for f in firmas:
        nodos[0] += 1
        if nodos[0] > tope:
            raise Tope()
        T1 = []
        for t, i in zip(T, f):
            q = list(t)
            q[i] += 1
            T1.append(tuple(q))
        c1, S = hilb_propio(T1, d)
        if any(c1[j] > h[j] for j in range(d + 1)):
            continue
        if nuevas == 0:
            if c1 == h:
                return T, f, []
            continue

        def en_recta(tp):
            for t, i in zip(T, f):
                if tp[i] - 1 >= t[i] and all(tp[j] <= t[j] for j in range(3) if j != i):
                    return False
            return True

        cand = [t for t in tops if t not in S and en_recta(t)]
        if len(cand) < nuevas:
            continue
        if rng is not None:
            rng.shuffle(cand)
        cuenta = c1[:]
        eleg = []

        def rec(i0, faltan):
            if faltan == 0:
                return cuenta == h
            for i in range(i0, len(cand) - faltan + 1):
                nodos[0] += 1
                if nodos[0] > tope:
                    raise Tope()
                a, b, c = cand[i]
                nv = [(x, y, z) for x in range(a + 1) for y in range(b + 1) for z in range(c + 1)
                      if (x, y, z) not in S]
                for mm in nv:
                    cuenta[sum(mm)] += 1
                if all(cuenta[j] <= h[j] for j in range(d + 1)):
                    S.update(nv)
                    eleg.append(cand[i])
                    if rec(i + 1, faltan - 1):
                        return True
                    eleg.pop()
                    S.difference_update(nv)
                for mm in nv:
                    cuenta[sum(mm)] -= 1
            return False

        if rec(0, nuevas):
            return T, f, list(eleg)
    return None


# ------------------------------------------------------------ extensiones de un estado
def lineas(m, big):
    cov = set()
    for L in big:
        cov.update(itertools.combinations(sorted(L), 2))
    return [tuple(sorted(L)) for L in big] + [p for p in itertools.combinations(range(m), 2) if p not in cov]


def extensiones(m, big, d):
    Ls = lineas(m, big)
    out = []
    for C in itertools.combinations(Ls, d):
        if all(not (set(x) & set(y)) for x, y in itertools.combinations(C, 2)):
            out.append(C)
    return out


def extender(m, big, a, C):
    bigset = [tuple(sorted(L)) for L in big]
    big2 = [L for L in bigset if L not in C] + [tuple(L) + (m,) for L in C]
    return m + 1, tuple(sorted(big2)), tuple(a) + (1,)


def probar(estado, tipo, dato, rng, tope, solo_eje=False):
    """tipo 'par': dato = punto. tipo 'nuevo': dato = tupla de rectas previas.
    Devuelve 'si', 'no' o 'tope'."""
    m, big, a, T = estado
    if tipo == "par":
        a2 = list(a)
        a2[dato] += 1
        m2, big2, a2 = m, big, tuple(a2)
    else:
        m2, big2, a2 = extender(m, big, a, dato)
    h = h_propio(m2, big2, a2)
    try:
        r = buscar(T, h, rng, tope, solo_eje=solo_eje)
    except Tope:
        return "tope"
    if r is None:
        return "no"
    Ts, f, V = r
    assert verificar_paso(Ts, f, V, m2, big2, a2), ("verificador propio rechaza", estado, tipo, dato)
    return "si"


# ------------------------------------------------------------ estados por pilas al azar
def pila_al_azar(m, big, a, w, rng, tope):
    """Pila tropical voraz al azar. Devuelve la lista de estados visitados y la traba (o None)."""
    pesos = [0] * m
    for p in w[:3]:
        pesos[p] += 1
    T = [(0, 0, 0)]
    estados = []
    traba = None
    g = geom.Geo(m, big, [1] * m)
    for i in range(3, len(w) + 1):
        idx = [p for p in range(m) if pesos[p] > 0]
        mapa = {v: k for k, v in enumerate(idx)}
        bigN = [tuple(mapa[q] for q in L if q in mapa) for L in big]
        bigN = tuple(sorted(L for L in bigN if len(L) >= 3))
        est = (len(idx), bigN, tuple(pesos[p] for p in idx), tuple(sorted(T)))
        estados.append(est)
        if i == len(w):
            break
        p = w[i]
        if pesos[p] > 0:
            tipo, dato, dd = "par", mapa[p], "par"
        else:
            C = []
            for L in g.lines:
                if p in L:
                    pr = tuple(sorted(mapa[q] for q in L if q != p and q in mapa))
                    if len(pr) >= 2:
                        C.append(pr)
            tipo, dato, dd = "nuevo", tuple(sorted(C)), len(C)
        if tipo == "par":
            a2 = list(est[2])
            a2[dato] += 1
            m2, big2, a2 = est[0], bigN, tuple(a2)
        else:
            m2, big2, a2 = extender(est[0], bigN, est[2], dato)
        h = h_propio(m2, big2, a2)
        try:
            r = buscar(T, h, rng, tope)
        except Tope:
            break
        if r is None:
            traba = (est, tipo, dato, dd)
            break
        Ts, f, V = r
        assert verificar_paso(Ts, f, V, m2, big2, a2)
        T = []
        for t, k in zip(Ts, f):
            q = list(t)
            q[k] += 1
            T.append(tuple(q))
        T += V
        pesos[p] += 1
    return estados, traba


def palabra_valida(m, big, a, rng):
    elems = [p for p in range(m) for _ in range(a[p])]
    g = geom.Geo(m, big, [1] * m)
    for _ in range(200):
        w = elems[:]
        rng.shuffle(w)
        if len(set(w[:3])) == 3 and not g.collinear(sum(1 << p for p in w[:3])):
            return w
    return None


if __name__ == "__main__":
    semilla = int(sys.argv[1])
    tope_pesos = int(sys.argv[2])
    segundos = float(sys.argv[3])
    m_min, m_max = int(sys.argv[4]), int(sys.argv[5])
    etiqueta = sys.argv[6]
    max_masa = int(sys.argv[7]) if len(sys.argv) > 7 else 10
    por_d = int(sys.argv[8]) if len(sys.argv) > 8 else 6
    rng = random.Random(semilla)
    t0 = time.time()
    cats = {m: geom.catalogo(m) for m in range(m_min, m_max + 1)}
    cuenta = {}
    vistos = set()
    fallas = open(os.path.join(REG, "fallas_%s.txt" % etiqueta), "w")
    trabas = 0
    pilas = 0
    TOPE = 4000

    def suma(k, r):
        c = cuenta.setdefault(k, {"si": 0, "no": 0, "tope": 0})
        c[r] += 1

    while time.time() - t0 < segundos:
        m = rng.randint(m_min, m_max)
        big = rng.choice(cats[m])
        a = [rng.randint(1, tope_pesos) for _ in range(m)]
        while sum(a) > max_masa:
            a[rng.randrange(m)] = 1
        w = palabra_valida(m, big, a, rng)
        if w is None:
            continue
        estados, traba = pila_al_azar(m, big, a, w, rng, TOPE)
        pilas += 1
        if traba is not None:
            trabas += 1
            fallas.write("TRABA %r\n" % (traba,))
            fallas.flush()
        for est in estados:
            if est in vistos or sum(est[2]) < 4:
                continue
            vistos.add(est)
            assert es_certificado(est[3], est[0], est[1], est[2])
            me = est[0]
            for p in range(me):
                r = probar(est, "par", p, rng, TOPE)
                suma("par", r)
                if r == "no":
                    fallas.write("FALLA par %r punto %d\n" % (est, p))
                    fallas.flush()
            if me >= 8:
                continue
            for d in range(0, 4):
                exts = extensiones(me, est[1], d)
                if len(exts) > por_d:
                    exts = rng.sample(exts, por_d)
                for C in exts:
                    r = probar(est, "nuevo", C, rng, TOPE)
                    suma("d%d" % d, r)
                    if r == "no":
                        fallas.write("FALLA d%d %r rectas %r\n" % (d, est, C))
                        fallas.flush()
                    if d == 0:
                        r2 = probar(est, "nuevo", C, None, TOPE, solo_eje=True)
                        suma("d0_eje", r2)
                    if d == 1:
                        r2 = probar(est, "nuevo", C, None, TOPE, solo_eje=True)
                        suma("d1_eje", r2)
            if time.time() - t0 > segundos:
                break
    fallas.close()
    print("etiqueta", etiqueta, "semilla", semilla, "tope_pesos", tope_pesos, "puntos", m_min, m_max,
          "masa max", max_masa)
    print("pilas", pilas, "trabas en pila voraz", trabas, "estados distintos", len(vistos))
    for k in sorted(cuenta):
        print(k, cuenta[k])
    print("segundos", round(time.time() - t0, 1))
