# Pilas con espesores uno y dos: búsqueda exacta propia, sigma, construcción G. Código propio.
# La búsqueda usa el conteo del lema 7.1 y la regla de ventanas para podar.
# Toda pila hallada se verifica contra h con el verificador propio.
import random, sys, time, itertools
from math import comb
from collections import Counter
from r2_nucleo import *

def datos(G, L0):
    K = G.mass(L0)
    sec = [G.mass(L) for L in G.lines if L != L0]
    n = G.n
    need = [0] * (n + 3)
    for c in range(2, n + 2):
        need[c] = sum(1 for m in sec if m >= c + 1)
    return n, K, sec, need

def sigma(G):
    L0 = max(G.lines, key=G.mass); K = G.mass(L0)
    t = sum(1 for p in G.pts if G.w[p] == 2)
    su = sum(sum(1 for p in L if G.w[p] == 1) // 2 for L in G.lines)
    return t + su - K // 2 - (G.n - K) // 2

def bprima(G):
    L0 = max(G.lines, key=G.mass)
    b = len(G.lines) - 1
    return b - sum(len(G.thru(p)) - 1 for p in G.pts if G.w[p] == 2)

class Limite(Exception):
    pass

def buscar(G, L0, espesores=None, limite=200000, rng=None):
    """Busca una PVE con recta terminal L0. espesores: None (libres en {1,2}) o lista fija.
    Devuelve (pisos o None, 'hallada'|'no existe'|'límite')."""
    n, K, sec, need0 = datos(G, L0)
    H = n - K
    nodos = [0]
    fallos = set()
    def consumir(need, c, tau, sgn):
        if c >= 2: need[c] -= sgn
        if tau == 2: need[c + 1] -= sgn
    def piso(alt, low, need, idx):
        # alt: altura alcanzada; low: cortes del piso inferior (None en el fondo)
        if alt == H:
            return [] if all(v == 0 for v in need) else None
        key = (alt, low, tuple(need), idx)
        if key in fallos:
            return None
        nodos[0] += 1
        if nodos[0] > limite:
            raise Limite()
        taus = [espesores[idx]] if espesores is not None else [2, 1]
        for tau in taus:
            if alt + tau > H:
                continue
            W = n - alt - tau
            if W < 2: continue
            for comp in compos(W, tau, low, need):
                r = piso(alt + tau, frozenset(cortes(comp)), need_after(need, comp, tau), idx + 1)
                if r is not None:
                    return [(tau, comp)] + r
        fallos.add(key)
        return None
    def need_after(need, comp, tau):
        nd = list(need)
        for c in comp: consumir(nd, c, tau, 1)
        return nd
    def compos(W, tau, low, need):
        # genera composiciones de W con >= 2 partes, ventanas y presupuesto
        nd = list(need)
        out = []
        def rec(pos, parts):
            if pos == W:
                if len(parts) >= 2:
                    out.append(tuple(parts))
                return
            for c in range(W - pos, 0, -1):
                end = pos + c
                if end < W and low is not None and not any(l in low for l in range(end, end + tau + 1)):
                    continue
                if c >= 2 and nd[c] <= 0: continue
                if tau == 2 and nd[c + 1] <= 0: continue
                consumir(nd, c, tau, 1)
                parts.append(c)
                rec(end, parts)
                parts.pop()
                consumir(nd, c, tau, -1)
        rec(0, [])
        return out
    try:
        r = piso(0, None, need0, 0)
    except Limite:
        return None, "límite"
    if r is None:
        return None, "no existe"
    return r, "hallada"

def buscar_todas_L0(G, espesores=None, limite=200000):
    K = max(G.mass(L) for L in G.lines)
    estado = "no existe"
    for L0 in [L for L in G.lines if G.mass(L) == K]:
        r, e = buscar(G, L0, espesores, limite)
        if r is not None:
            ok, why = verificar(pila(r), hvec(G))
            return r, ("hallada" if ok else "HALLADA PERO FALLA: " + why)
        if e == "límite":
            estado = "límite"
    return None, estado

# ---------------------------------------------------------------- construcción G
def construir_G(G, m, v, rng):
    """m pisos gruesos al fondo; v[j] partes de tamaño dos en el piso j. Devuelve (estado, hipótesis)."""
    L0 = max(G.lines, key=G.mass)
    n, K, sec, _ = datos(G, L0)
    n3 = sum(1 for x in sec if x == 3); n4 = sum(1 for x in sec if x == 4)
    unos = [n - 2 * (j + 1) - 2 * v[j] for j in range(m)]
    if any(u < 0 for u in unos) or any(unos[j] + v[j] < 2 for j in range(m)):
        return "inválida", None
    if sum(unos) > n3 or sum(v) > n4:
        return "inválida", None
    resto = sorted(sec)
    for _ in range(sum(unos)): resto.remove(3)
    for _ in range(sum(v)): resto.remove(4)
    n2 = n - 2 * m
    mL = [x - 1 for x in resto]
    k2 = n2 - K
    if k2 < 1:
        return "inválida", None
    J2 = max(mL) - 1 if mL else 0
    R = {i: sum(max(x - i, 0) for x in mL) for i in range(1, J2 + 1)}
    beta = {i: sum(1 for x in mL if x >= i + 1) for i in range(0, J2 + 1)}
    A = K * k2 + comb(k2, 2)
    dem = 2 * R.get(1, 0) + sum(R[i] for i in range(2, J2 + 1))
    bres = A - dem
    formula = bprima(G) + sum(vj - 1 for vj in v)
    hip = (J2 >= 1 and J2 < k2 and K >= J2 + 2 and bres >= k2 // 2 + comb(J2, 2) + J2 - 1 and
           all(R[i] - k2 < beta[i] + (i + 1) * comb(beta[i], 2) for i in R if R[i] > k2))
    comps = dprima_pisos(n2, K, mL)
    if comps is None:
        return ("FALLA_D'" if hip else "D' no aplica"), (hip, bres, formula)
    pisos = []
    for j in range(m):
        parts = [2] * v[j] + [1] * unos[j]; rng.shuffle(parts)
        pisos.append((2, parts))
    pisos += [(1, c) for c in comps]
    ok, why = verificar(pila(pisos), hvec(G))
    return ("ok" if ok else "FALLA_ideal:" + why), (hip, bres, formula)
