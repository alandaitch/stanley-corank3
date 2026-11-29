# Control propio del Teorema W y de la Proposición X: arma la pila de la prueba y la verifica contra h.
import sys, random, itertools
from rev_base import Geo, verificar, catalogo, hvec_formula
from rev_dprima import dprima, propiedades

def tau_(w):
    m = w // 2
    return m * (m - 1) if w % 2 == 0 else m * m

def marcar(cb, x, O, estrategia, rnd):
    """cb[B][j] tamaño fino en piso j (1..x). Marcado por prefijos (Lema V2).
    Devuelve mk[B][j] en {0,1} o None si no alcanza."""
    r = len(cb)
    mk = [[0] * (x + 2) for _ in range(r)]
    cmax = max((max(c[1:x + 1]) for c in cb), default=1)
    # mesetas
    mes = {}  # c -> lista de (B, ini, fin)
    for B in range(r):
        j = 1
        while j <= x:
            c = cb[B][j]; i0 = j
            while j + 1 <= x and cb[B][j + 1] == c: j += 1
            if c >= 2: mes.setdefault(c, []).append((B, i0, j))
            j += 1
    for c in range(cmax, 1, -1):
        L = mes.get(c, [])
        need = O.get(c, 0)
        forced = 0
        for (B, a, b) in L:
            if a >= 2 and cb[B][a - 1] == c + 1 and mk[B][a - 1] == 1:
                mk[B][a] = 1; forced += 1
        if forced > need: return None, 'forzadas > O_%d' % c
        extra = need - forced
        orden = list(L)
        if estrategia == 'llenar':
            orden.sort(key=lambda t: (t[2] - t[1]))  # mesetas cortas primero: se llenan
        else:
            rnd.shuffle(orden)
        # agregar marcas extendiendo prefijos, de a una por meseta en rondas (o llenando)
        while extra > 0:
            progreso = False
            for (B, a, b) in orden:
                if extra == 0: break
                j = a
                while j <= b and mk[B][j]: j += 1
                if j <= b:
                    if estrategia == 'llenar':
                        while j <= b and extra > 0:
                            mk[B][j] = 1; extra -= 1; j += 1
                    else:
                        mk[B][j] = 1; extra -= 1
                    progreso = True
            if not progreso: return None, 'no alcanzan incidencias c=%d' % c
    return mk, 'ok'

def pila_gruesa(n, K, x, cadenas, lineas_par_impar, estrategia='llenar', rnd=None, f_e=0, thin_floor1_twos=0):
    """lineas_par_impar: lista de (p_L, impar) para L != L0 (p_L = floor(w/2)).
    Construye f_e pisos finos (el primero con thin_floor1_twos doses) y x pisos gruesos."""
    r = len(cadenas)
    cb = []
    for c in cadenas:
        row = [0] * (x + 2)
        for j in range(1, x + 1):
            row[j] = 1 + sum(1 for l in c if l >= j)
        cb.append(row)
    E = {}; O = {}
    for (p, imp) in lineas_par_impar:
        for c in range(0, p):  # p >= c+1
            if imp: O[c] = O.get(c, 0) + 1
            else: E[c] = E.get(c, 0) + 1
    mk, msg = marcar(cb, x, O, estrategia, rnd or random.Random(0))
    if mk is None: return None, msg
    T = [[2 * cb[B][j] + mk[B][j] if cb[B][j] >= 2 else 0 for j in range(x + 2)] for B in range(r)]
    # forzadas
    F3 = F2 = 0
    forz = {}  # (B,j) -> tamaño
    for B in range(r):
        for j in range(2, x + 1):
            if cb[B][j] == 1 and cb[B][j - 1] == 2:
                s = T[B][j - 1] - 2
                forz[(B, j)] = s
                if s == 3: F3 += 1
                else: F2 += 1
    n3 = O.get(1, 0) - F3; n2 = E.get(1, 0) - F2
    if n3 < 0 or n2 < 0: return None, 'forzadas exceden'
    q3 = [n3 // x + (1 if j < n3 % x else 0) for j in range(x)]
    q2 = [n2 // x + (1 if j < n2 % x else 0) for j in range(x)]
    pisos = []
    W = n
    for s in range(f_e):
        W -= 1
        if s == 0 and thin_floor1_twos:
            comp = [2] * thin_floor1_twos + [1] * (W - 2 * thin_floor1_twos)
        else:
            comp = [1] * W
        pisos.append((1, comp))
    anchos = [T[B][1] for B in range(r)]
    colas = []
    for j in range(1, x + 1):
        W -= 2
        comp = []
        for B in range(r):
            if cb[B][j] >= 2:
                comp += [T[B][j]] + [1] * (anchos[B] - T[B][j])
            elif (B, j) in forz:
                comp += [forz[(B, j)]] + [1] * (anchos[B] - forz[(B, j)])
            else:
                comp += [1] * anchos[B]
        cola = W - sum(anchos)
        colas.append(cola)
        ocup = 3 * q3[j - 1] + 2 * q2[j - 1]
        if cola < max(ocup, 2): return None, 'cola chica piso %d: %d < %d' % (j, cola, max(ocup, 2))
        comp += [3] * q3[j - 1] + [2] * q2[j - 1] + [1] * (cola - ocup)
        pisos.append((2, comp))
    return pisos, ('ok', min(colas) if colas else None)

def caso_W(g, L0, parte, estrategia='llenar', rnd=None):
    """g: Geo con unidades sólo en L0 (índice de recta). parte 'a' o 'b'."""
    pesos = g.pesos
    L0s = g.rectas[L0]
    D = [p for p in range(len(pesos)) if pesos[p] == 2]
    a0 = sum(1 for p in D if p in L0s); x = len(D) - a0
    u0 = sum(1 for p in L0s if pesos[p] == 1)
    K = g.masa(L0s); n = g.n
    lp = []
    dmas = []
    for i, L in enumerate(g.rectas):
        if i == L0: continue
        d = sum(1 for p in L if pesos[p] == 2); u = sum(1 for p in L if pesos[p] == 1)
        assert u <= 1
        lp.append((d, u == 1)); dmas.append(d)
    J = max(dmas) - 2
    if J >= 1:
        t = 0 if parte == 'a' else max(J, J + 2 - a0)
        Ks = a0 + t
        cad = dprima(Ks, x, dmas)
        if cad is None: return None, 'D prima falla (K*=%d, x=%d)' % (Ks, x)
        e = propiedades(cad, Ks, x, dmas)
        if e: return None, 'propiedades D prima: %s' % e[:2]
    else:
        cad = []
    pisos, msg = pila_gruesa(n, K, x, cad, lp, estrategia, rnd)
    if pisos is None: return None, msg
    ok, m2 = verificar(g, pisos, K)
    return ok, (m2, msg, len(cad), max(len(c) for c in cad) if cad else 0)

def geo_con_unidades(P, lines, L0idx_lines, dobles_L0, u_extra):
    """Espacio del catálogo; L0 = una recta (tupla de puntos); todo punto fuera de L0 es doble;
    en L0 los puntos de dobles_L0 son dobles y el resto unidades; se agregan u_extra unidades nuevas en L0."""
    L0 = set(L0idx_lines)
    pesos = [2 if (p not in L0 or p in dobles_L0) else 1 for p in range(P)]
    nuevas = list(range(P, P + u_extra))
    pesos += [1] * u_extra
    grandes = [tuple(L) for L in lines if set(L) != L0]
    grandes.append(tuple(sorted(L0)) + tuple(nuevas))
    g = Geo(pesos, grandes)
    L0i = [i for i, L in enumerate(g.rectas) if L == frozenset(grandes[-1])][0]
    return g, L0i

def todas_rectas(P, lines):
    S = [frozenset(L) for L in lines]
    cub = set()
    for L in S:
        for a, b in itertools.combinations(sorted(L), 2): cub.add((a, b))
    out = list(S)
    for a, b in itertools.combinations(range(P), 2):
        if (a, b) not in cub: out.append(frozenset((a, b)))
    return out
