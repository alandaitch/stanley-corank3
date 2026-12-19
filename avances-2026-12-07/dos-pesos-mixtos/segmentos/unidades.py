#!/usr/bin/env python3
"""Control del Teorema de las unidades (UNIDADES.md).

Modos:
  familias CANT SEMILLA       espacios de cinco familias. Controla (W), (L) y (T) en D' y
                              el teorema con cada u de 2 a min(suma de lambda2 / n, n - 2).
                              Construye cada ideal y lo verifica.
  f4 CANT SEMILLA NMIN NMAX   Lema F4 en cada punto que lo cumple, con D' en Q - e.
  aritmetica NMAX             la desigualdad del Lema 5, entera hasta NMAX y con z3 sobre los reales.

Un espacio es una lista de rectas sobre los puntos 0..n-1. Cada par de puntos está en una sola recta.
"""
import itertools
import random
import sys
from collections import Counter
from math import comb


# ---------------------------------------------------------------- espacios

def completa(n, grandes):
    """Agrega las rectas de dos puntos que faltan."""
    usados = set()
    rectas = []
    for L in grandes:
        L = sorted(set(L))
        prs = list(itertools.combinations(L, 2))
        assert not any(p in usados for p in prs), 'dos rectas comparten un par'
        usados.update(prs)
        rectas.append(L)
    for p in itertools.combinations(range(n), 2):
        if p not in usados:
            rectas.append(list(p))
    return rectas


def agrega(grandes, usados, L):
    prs = list(itertools.combinations(L, 2))
    if any(p in usados for p in prs):
        return False
    usados.update(prs)
    grandes.append(L)
    return True


def fam_azar(rng):
    n = rng.randint(6, 30)
    grandes, usados = [], set()
    for _ in range(rng.randint(0, 4 * n)):
        s = rng.choice([3, 3, 4, 4, 5, 6])
        agrega(grandes, usados, sorted(rng.sample(range(n), min(s, n - 1))))
    return n, completa(n, grandes)


def fam_redes(rng):
    """Rondas de bloques disjuntos al azar. Da muchas rectas de dos puntos."""
    n = rng.randint(12, 45)
    tams = rng.choice([[4], [5], [4, 5], [4, 5, 6], [3, 4], [6, 7]])
    grandes, usados = [], set()
    for _ in range(rng.randint(1, 8)):
        pts = list(range(n))
        rng.shuffle(pts)
        i = 0
        while i < n:
            s = rng.choice(tams)
            B = sorted(pts[i:i + s])
            i += s
            if len(B) >= 3:
                agrega(grandes, usados, B)
    return n, completa(n, grandes)


def fam_dos(rng):
    """Dos rectas grandes que se cortan, y rectas al azar: J grande."""
    n = rng.randint(9, 50)
    K = rng.randint(4, (n + 1) // 2)
    J2 = rng.randint(3, min(K, n - K + 1))
    L0 = list(range(K))
    L1 = [0] + list(range(K, K + J2 - 1))
    grandes, usados = [], set()
    agrega(grandes, usados, L0)
    agrega(grandes, usados, L1)
    for _ in range(rng.randint(0, 3 * n)):
        s = rng.randint(3, max(3, min(K, 6)))
        agrega(grandes, usados, sorted(rng.sample(range(n), s)))
    return n, completa(n, grandes)


def fam_grilla(rng):
    """Filas y columnas de una grilla s x s, sin algunos puntos."""
    s = rng.randint(3, 8)
    pts = [(i, j) for i in range(s) for j in range(s)]
    quita = set(rng.sample(pts, rng.randint(0, s * s - 6)))
    pts = [q for q in pts if q not in quita]
    P = {q: a for a, q in enumerate(pts)}
    filas = [[P[(i, j)] for j in range(s) if (i, j) in P] for i in range(s)]
    cols = [[P[(i, j)] for i in range(s) if (i, j) in P] for j in range(s)]
    return len(pts), completa(len(pts), [L for L in filas + cols if len(L) >= 3])


def plano(q):
    """PG(2, q) con q primo."""
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    rectas = set()
    for a in pts:
        rectas.add(frozenset(i for i, p in enumerate(pts)
                             if (a[0] * p[0] + a[1] * p[1] + a[2] * p[2]) % q == 0))
    return len(pts), [sorted(L) for L in rectas]


PLANOS = {q: plano(q) for q in (2, 3, 5, 7)}


def fam_plano(rng):
    """Un subconjunto al azar de un plano proyectivo."""
    n0, R0 = PLANOS[rng.choice((2, 3, 5, 7))]
    keep = sorted(rng.sample(range(n0), rng.randint(6, n0)))
    ren = {p: i for i, p in enumerate(keep)}
    grandes = [[ren[p] for p in L if p in ren] for L in R0]
    return len(keep), completa(len(keep), [L for L in grandes if len(L) >= 3])


FAMILIAS = [('azar', fam_azar), ('redes', fam_redes), ('dos', fam_dos),
            ('grilla', fam_grilla), ('plano', fam_plano)]


def restringe(n, rectas, e):
    """Q - e con los puntos renumerados."""
    ren = {p: i for i, p in enumerate(x for x in range(n) if x != e)}
    out = []
    for L in rectas:
        M = [ren[p] for p in L if p != e]
        if len(M) >= 2:
            out.append(M)
    return n - 1, out


def colineal(n, rectas):
    return max(len(L) for L in rectas) == n


def lambdas(n, rectas):
    l2 = [0] * n
    for L in rectas:
        if len(L) == 2:
            for q in L:
                l2[q] += 1
    return l2


# ---------------------------------------------------------------- serie e ideales

def serie(n, rectas):
    """h_i del dual de Q, rango n - 3 (BANDAS, §1)."""
    def c2(x):
        return comb(x, 2) if x >= 2 else 0
    return [c2(i + 2) - sum(c2(i + len(L) - n + 2) for L in rectas if len(L) >= 3)
            for i in range(n - 2)]


def chequea(G, grado, h):
    """Ideal de orden, puro de grado `grado`, con h_i puntos en grado i."""
    for (x, y, z) in G:
        assert min(x, y, z) >= 0
        for d in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            assert min(d) < 0 or d in G, 'no es ideal'
    cuenta = [0] * (grado + 1)
    for (x, y, z) in G:
        g = x + y + z
        assert g <= grado, 'grado alto'
        cuenta[g] += 1
        if g < grado:
            assert any(s in G for s in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1))), 'no es puro'
    assert cuenta == list(h), ('serie', cuenta, list(h))


def escalera(W, cortes, z=0):
    return {(x, y, z) for l in cortes for x in range(W - l) for y in range(l)}


def cortes(comp):
    out, acc = [], 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


# ---------------------------------------------------------------- D' (informe de D', §2)

def dprima(K, kap, big):
    """Devuelve las cadenas, cada una lista de (nivel, etiqueta, filas), y las filas libres al final."""
    J = max(big) - 1
    nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
    libres = [kap] * K + list(range(kap - 1, 0, -1))
    p = J
    cadenas = []
    while any(nu):
        assert len(libres) > p, 'falta f_p'
        fp = libres[p]
        u = [min(kap, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            cad.append((1, u[1], (libres[0], libres[1])))
            for i in range(2, q + 1):
                cad.append((i, u[i], (libres[i],)))
            for i in range(1, q + 1):
                nu[i] -= u[i]
            del libres[:q + 1]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v == 0:
                continue
            filas = []
            for _ in range(2 if i == 1 else 1):
                cand = [j for j, l in enumerate(libres) if l >= v]
                assert cand, 'una salida no halla fila'
                filas.append(libres.pop(cand[-1]))
            cad.append((i, v, tuple(filas)))
            nu[i] = 0
        cadenas.append(cad)
        p = q
    return cadenas, libres


def datos_dprima(n, rectas):
    K = max(len(L) for L in rectas)
    kap = n - K
    L0 = next(L for L in rectas if len(L) == K)
    big = [len(L) - 1 for L in rectas if L is not L0 and len(L) >= 3]
    if big:
        cads, libres = dprima(K, kap, big)
        J = max(big) - 1
    else:
        cads, libres, J = [], [kap] * K + list(range(kap - 1, 0, -1)), 0
    return dict(K=K, kap=kap, J=J, b=len(rectas) - 1, cads=cads, libres=libres)


def pisos(n, kap, cads):
    """Pisos de D' (informe de D', §4). Una unidad suelta va primero.
    Si ningún ladrillo pierde, se quita la última unidad suelta."""
    etq = [[x[1] for x in c] for c in cads]
    partes = [[1 + len(t), j] for j, t in enumerate(etq)]
    sueltas = n - 1 - sum(w for w, _ in partes)
    assert sueltas >= 0
    partes = ([[1, -1]] if sueltas else []) + partes + [[1, -1] for _ in range(sueltas - 1)]
    out = [[x[:] for x in partes]]
    for s in range(1, kap):
        afect = [a for a, (w, j) in enumerate(partes) if j >= 0 and s in etq[j]]
        if afect:
            nuevo = []
            for a, (w, j) in enumerate(partes):
                if a in afect:
                    nuevo.append([w - 1, j if w - 1 >= 2 else -1])
                    if a != afect[-1]:
                        nuevo.append([1, -1])
                else:
                    nuevo.append([w, j])
        else:
            b = max(a for a, (w, j) in enumerate(partes) if j < 0)
            nuevo = [x for a, x in enumerate(partes) if a != b]
        partes = nuevo
        assert sum(w for w, _ in partes) == n - s - 1
        out.append([x[:] for x in partes])
    return out


def gamma(n, kap, ps):
    G = set()
    for s in range(1, kap + 1):
        G |= escalera(n - s, cortes([w for w, _ in ps[s - 1]]), s - 1)
    return G


def cara_entre_pisos(ps):
    c = 0
    for comp in ps:
        if comp[0] != [1, -1]:
            break
        c += 1
    return c


# ---------------------------------------------------------------- Lema F4 y el teorema

def lema_f4(n, rectas, e):
    """G = A + (G' + e_z). Devuelve None si Q - e es colineal o si K'(e) < B(e)."""
    por_e = [len(L) for L in rectas if e in L]
    l2 = por_e.count(2)
    tres = por_e.count(3)
    grandes = [s for s in por_e if s >= 4]
    B = sum(s - 1 for s in grandes)
    n1, resto = restringe(n, rectas, e)
    if colineal(n1, resto):
        return None
    Kp = max(len(L) for L in resto)
    if Kp < B:
        return None
    comp = [1] * l2 + [2] * tres + [s - 1 for s in grandes]
    assert sum(comp) == n - 1
    A = escalera(n - 1, cortes(comp))
    d = datos_dprima(n1, resto)
    Gp = gamma(n1, d['kap'], pisos(n1, d['kap'], d['cads']))
    chequea(Gp, n1 - 3, serie(n1, resto))
    assert all(c <= n - 2 - Kp for (x, y, c) in Gp)
    return A | {(x, c, y + 1) for (x, y, c) in Gp}


def ideal_con_unidades(n, rectas, u):
    """La construcción del Teorema de las unidades. Devuelve (caso, G)."""
    l2 = lambdas(n, rectas)
    assert 2 <= u <= n - 2 and sum(l2) >= n * u
    K = max(len(L) for L in rectas)
    if K >= n - u:
        e = max(range(n), key=lambda q: l2[q])
        assert l2[e] >= u
        n1, resto = restringe(n, rectas, e)
        if colineal(n1, resto):
            return 'caso 1, casi lápiz', {(x, y, 0) for x in range(n - 2) for y in range(n - 2 - x)}
        G = lema_f4(n, rectas, e)
        assert G is not None, 'F4 no aplica en el caso 1'
        return 'caso 1', G
    d = datos_dprima(n, rectas)
    assert u <= d['kap'] - 1
    ps = pisos(n, d['kap'], d['cads'])
    assert cara_entre_pisos(ps) >= u, 'caso 2 sin cara entre pisos'
    return 'caso 2', {(x, z, y) for (x, y, z) in gamma(n, d['kap'], ps)}


def controla_dprima(n, rectas):
    """(W), (L) y (T) en la corrida de D' sobre Q. Devuelve el margen de (W)."""
    d = datos_dprima(n, rectas)
    K, kap, J, b = d['K'], d['kap'], d['J'], d['b']
    if kap < 2:
        return None
    usadas = Counter()
    for c in d['cads']:
        for (_, _, fs) in c:
            usadas.update(fs)
    todas = Counter([kap] * K + list(range(1, kap)))
    libres = todas - usadas
    assert libres == Counter(d['libres']) and sum(usadas.values()) == sum(todas.values()) - len(d['libres'])
    W = b - sum(l * c for l, c in libres.items())
    cotaW = kap // 2 + comb(J + 1, 2)
    assert W <= cotaW, ('W', n, K, kap, J, W, cotaW)
    ps = pisos(n, kap, d['cads'])
    for s in range(1, kap + 1):
        ls = sum(1 for x in ps[s - 1] if x == [1, -1])
        assert ls == n - s - sum(w for w, j in ps[s - 1] if j >= 0)
        assert ls >= sum(c for l, c in libres.items() if l >= s), ('L', n, s)
    c2 = cara_entre_pisos(ps)
    for u in range(1, kap):
        if b > kap // 2 + comb(J + 1, 2) + comb(u, 2):
            assert max(libres, default=0) >= u and c2 >= u, ('T', n, u)
    return cotaW - W


# ---------------------------------------------------------------- modos

def modo_familias(cant, semilla):
    rng = random.Random(semilla)
    tot = Counter()
    margen = {}
    for t in range(cant):
        nombre, fam = FAMILIAS[t % len(FAMILIAS)]
        n, rectas = fam(rng)
        if n < 5 or colineal(n, rectas):
            continue
        m = controla_dprima(n, rectas)
        if m is not None:
            tot[nombre + ': D′ controlado'] += 1
            margen[nombre] = min(margen.get(nombre, m), m)
        h = serie(n, rectas)
        umax = min(sum(lambdas(n, rectas)) // n, n - 2)
        for u in range(2, umax + 1):
            caso, G = ideal_con_unidades(n, rectas, u)
            chequea(G, n - 3, h)
            assert all((n - 3 - i, i, 0) in G for i in range(u)), ('unidades', n, u, caso)
            tot[nombre + ': ' + caso] += 1
    for k in sorted(tot):
        print(k, tot[k])
    print('margen mínimo de (W) por familia:', margen)


def modo_f4(cant, semilla, nmin, nmax):
    rng = random.Random(semilla)
    tot = Counter()
    for t in range(cant):
        nombre, fam = FAMILIAS[t % len(FAMILIAS)]
        n, rectas = fam(rng)
        if not (nmin <= n <= nmax) or colineal(n, rectas):
            continue
        h = serie(n, rectas)
        l2 = lambdas(n, rectas)
        for e in range(n):
            G = lema_f4(n, rectas, e)
            if G is None:
                tot['no aplica'] += 1
                continue
            chequea(G, n - 3, h)
            assert all((n - 3 - i, i, 0) in G for i in range(min(l2[e], n - 2)))
            tot['F4 verificado'] += 1
    print(dict(tot))


def modo_aritmetica(nmax):
    peor = None
    casos = 0
    for n in range(4, nmax + 1):
        for K in range(3, n - 2):
            kap = n - K
            for J in range(1, K - 1):
                for u in range(2, kap):
                    casos += 1
                    A = -(-n * u // 2) + 1
                    B = (K - 1) * (J + 1) + 1
                    T = kap // 2 + comb(J + 1, 2) + comb(u, 2)
                    m = max(A, B) - T
                    assert m > 0, (n, K, J, u)
                    if peor is None or m < peor[0]:
                        peor = (m, n, K, J, u)
    print('enteros: %d casos con n <= %d, margen mínimo %s' % (casos, nmax, peor))
    try:
        import z3
    except ImportError:
        print('z3 no está instalado')
        return
    K, kap, J, u = z3.Reals('K kap J u')
    n = K + kap
    s = z3.SolverFor('QF_NRA')
    s.add(K >= J + 2, J >= 1, u >= 2, u <= kap - 1)
    s.add(n * u / 2 + 1 <= kap / 2 + J * (J + 1) / 2 + u * (u - 1) / 2)
    s.add((K - 1) * (J + 1) + 1 <= kap / 2 + J * (J + 1) / 2 + u * (u - 1) / 2)
    print('z3, negación sobre los reales:', s.check())


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'familias':
        modo_familias(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'f4':
        modo_f4(*(int(a) for a in sys.argv[2:6]))
    elif modo == 'aritmetica':
        modo_aritmetica(int(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
