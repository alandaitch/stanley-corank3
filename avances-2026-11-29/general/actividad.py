"""Pilas de actividad: un orden lineal de los elementos define un multicomplejo.

Marco. N tiene rango 3 y n elementos. Una palabra w_1..w_n lista los puntos.
El punto p aparece a_p veces. La posicion es el orden lineal de los elementos.
Cada base {i<j<k} da el monomio (x, y, z):
  z = n - k.
  y = cantidad de e en (j,k) con w_e distinto de w_k.
  x = cantidad de e en (i,j) con w_e fuera de la recta de w_j y w_k.
El grado es la cantidad de elementos externamente pasivos de la base.
Entonces la funcion de Hilbert del conjunto es h, para toda palabra.
Falta pedir: el conjunto es un ideal de orden puro.

La seccion z = n - c se llama Lambda_c. Sus filas se indexan por y.
La fila y tiene largo rho_c(u): elementos bajo u fuera de la recta de u y c.
"""
import itertools
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia")))
import geom  # noqa: E402


def filas(g, w, c):
    """Largos de fila de Lambda_c para el prefijo w[0..c-1] (c es 1-based)."""
    pc = w[c - 1]
    cnt = [0] * g.m
    pref = []  # pref[u-1] = conteos antes de la posicion u
    for u in range(1, c):
        pref.append(cnt[:])
        cnt[w[u - 1]] += 1
    out = []
    for u in range(c - 1, 0, -1):
        pu = w[u - 1]
        if pu == pc:
            continue
        msk = g.line_of[pu][pc]
        cu = pref[u - 1]
        en = 0
        for p in range(g.m):
            if msk >> p & 1:
                en += cu[p]
        out.append(u - 1 - en)
    return out


def chequeo_nivel(rc, rprev, c):
    """Condiciones locales al agregar el elemento c. rc, rprev: largos de fila.
    (b) Lambda_c es ideal: largos no crecientes en y.
    (c) Lambda_{c-1} esta contenida en Lambda_c.
    (P) cada esquina de Lambda_c tiene grado c-3 o esta en Lambda_{c-1}."""
    for y in range(len(rc) - 1):
        if rc[y] < rc[y + 1]:
            return False
    for y, r in enumerate(rprev):
        if r > 0 and (y >= len(rc) or rc[y] < r):
            return False
    for y, r in enumerate(rc):
        if r == 0:
            break
        sig = rc[y + 1] if y + 1 < len(rc) else 0
        if r > sig:  # esquina (r-1, y)
            if r - 1 + y != c - 3:
                if not (y < len(rprev) and rprev[y] == r):
                    return False
    return True


def gamma(g, w):
    """Conjunto de monomios de la palabra w, por la definicion con bases."""
    n = len(w)
    out = []
    for k in range(1, n + 1):
        pk = w[k - 1]
        for j in range(1, k):
            pj = w[j - 1]
            if pj == pk:
                continue
            msk = g.line_of[pj][pk]
            y = sum(1 for e in range(j + 1, k) if w[e - 1] != pk)
            x = 0
            for i in range(j - 1, 0, -1):
                if msk >> w[i - 1] & 1:
                    continue
                # i es b_1; x cuenta los e en (i,j) fuera de la recta
                out.append((x, y, n - k))
                x += 1
    return out


def es_ideal_puro(G, d):
    S = set(G)
    if len(S) != len(G):
        return False, "repetidos"
    for (x, y, z) in S:
        if x and (x - 1, y, z) not in S:
            return False, "no ideal"
        if y and (x, y - 1, z) not in S:
            return False, "no ideal"
        if z and (x, y, z - 1) not in S:
            return False, "no ideal"
    for (x, y, z) in S:
        if x + y + z < d:
            if (x + 1, y, z) not in S and (x, y + 1, z) not in S and (x, y, z + 1) not in S:
                return False, "no puro"
    return True, "ok"


def hilbert(G, d):
    h = [0] * (d + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def buscar(g, limite=10 ** 7, primero=None):
    """Busca una palabra valida por DFS desde abajo. Devuelve (palabra, nodos)."""
    n = g.n
    resto = g.a[:]
    w = []
    nodos = [0]
    hist = [[]]  # hist[c] = filas de Lambda_c

    def dfs():
        c = len(w)
        if c == n:
            return True
        if nodos[0] > limite:
            return False
        cands = range(g.m)
        vistos = set()
        for p in cands:
            if resto[p] == 0:
                continue
            # simetria: puntos nuevos con igual rol no se distinguen aqui
            nodos[0] += 1
            w.append(p)
            resto[p] -= 1
            rc = filas(g, w, c + 1)
            if chequeo_nivel(rc, hist[-1], c + 1):
                hist.append(rc)
                if dfs():
                    return True
                hist.pop()
            w.pop()
            resto[p] += 1
        return False

    ok = dfs()
    return (list(w) if ok else None), nodos[0]


def verificar(g, w):
    """Verifica la palabra: ideal puro y funcion de Hilbert igual a h."""
    G = gamma(g, w)
    d = g.n - 3
    ok, msg = es_ideal_puro(G, d)
    if not ok:
        return False, msg
    h = geom.hvec_recursivo(g)
    if hilbert(G, d) != h:
        return False, "hilbert"
    return True, "ok"


if __name__ == "__main__":
    # prueba rapida: catalogo chico con pesos uno
    for m in (4, 5, 6, 7):
        cat = geom.catalogo(m)
        fallas = 0
        tot = 0
        for big in cat:
            g = geom.Geo(m, big, [1] * m)
            tot += 1
            w, nod = buscar(g)
            if w is None:
                fallas += 1
                print("FALLA", m, big)
            else:
                ok, msg = verificar(g, w)
                if not ok:
                    print("ERROR verificacion", m, big, w, msg)
        print(m, "geometrias", tot, "fallas", fallas)
