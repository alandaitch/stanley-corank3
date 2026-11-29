"""Algoritmo T con código propio, instrumentado.

Marco: N simple de rango 3, punto p, peso a en p.
Torre no creciente con masa final virtual g (1 <= g <= gmax): multiconjunto
= unión de {0..g_i-1} sobre todos los rayos, menos {0..g-1}.
Con g = g_L real es el tablero de rayos de `rayos/RESULTADO.md`, sección 6.
No importa código de otras carpetas.
"""
import itertools
from math import comb


def completar(m, rectas):
    """Agrega las rectas de dos puntos y controla el espacio lineal."""
    cub = {}
    out = []
    for L in rectas:
        L = tuple(sorted(set(L)))
        if len(L) < 2:
            continue
        for pq in itertools.combinations(L, 2):
            assert pq not in cub, "dos rectas comparten dos puntos"
            cub[pq] = 1
        out.append(L)
    for pq in itertools.combinations(range(m), 2):
        if pq not in cub:
            out.append(pq)
    return out


def perfil(m, rectas, p):
    rayos = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    ext = sorted((len(L) for L in rectas if p not in L), reverse=True)
    return rayos, ext


# ------------------------------------------------------------ tablero

def torre(rayos, g):
    """Torre no creciente. Devuelve k, js (1..k), huecos Z."""
    W = sum(rayos)
    k = W - g
    gmax = max(rayos)
    z = {}
    for u in range(1, gmax):
        zu = sum(max(gi - u, 0) for gi in rayos) - max(g - u, 0)
        if zu > 0:
            z[u] = zu
    js = [sum(1 for u in z if z[u] >= s) for s in range(1, k + 1)]
    return k, js, sorted(set(z.values()))


def demandas(ext):
    H = max(ext) if ext else 2
    J = H - 2
    return [sum(max(l - 1 - i, 0) for l in ext) for i in range(1, J + 1)]


def algoritmo_T(k, g, Z, E, log=None):
    """D' sobre el tablero con huecos. Filas: g de longitud k y [1,k-1] menos Z.

    Devuelve lista de cadenas o None. Si log es lista, agrega un dict por ronda.
    """
    Zs = set(Z)
    filas = [k] * g + [x for x in range(k - 1, 0, -1) if x not in Zs]
    filas.sort(reverse=True)
    J = len(E)
    nu = list(E)
    p = J
    chains = []
    reservas = []
    D = 0
    while any(nu[:p]):
        if len(filas) <= p:
            if log is not None:
                log.append(dict(falla=True, p=p, filas=list(filas), nu=nu[:p]))
            return None
        fp = filas[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q] >= u[q + 1]:
            q += 1
        rec = dict(p=p, q=q, nlibres=len(filas), oferta=u[1:], demanda=nu[:p],
                   area_libre=sum(filas), reservas_antes=len(reservas))
        pago = []
        dreg = 0
        if q > 0:
            for i in range(1, q + 1):
                nu[i - 1] -= u[i]
                pago.append(u[i])
            dreg = (u[0] - u[1]) + sum(filas[i] - u[i] for i in range(q + 1))
            filas = filas[q + 1:]
        dsal = 0
        salidas = []
        for i in range(q + 1, p + 1):
            rho = nu[i - 1]
            if rho > 0:
                nfil = 2 if i == 1 else 1
                for _ in range(nfil):
                    cand = [x for x in filas if x >= rho]
                    if not cand:
                        if log is not None:
                            log.append(dict(falla=True, motivo="salida", p=p))
                        return None
                    w = min(cand)
                    filas.remove(w)
                    reservas.append(w)
                    dsal += w - rho
                pago.append(rho)
                salidas.append((i, rho))
                nu[i - 1] = 0
        D += dreg + dsal
        rec.update(pago=pago, desp_regular=dreg, desp_salidas=dsal, D=D,
                   salidas=salidas)
        if log is not None:
            log.append(rec)
        if pago:
            chains.append(pago)
        p = q
        if q == 0:
            break
    if any(nu):
        return None
    return chains


def control_cadenas(chains, k, H, E):
    J = len(E)
    for c in chains:
        for a, b in zip(c, c[1:]):
            if not (a > b or a == b == k):
                return "cadena no válida"
    for i in range(J):
        if sum(c[i] for c in chains if len(c) > i) != E[i]:
            return "C1"
    for s in range(1, k + 1):
        T = sum(1 + sum(1 for x in c if x >= s) for c in chains if c[0] >= s)
        if T > H[s - 1]:
            return "C2"
    return None


# ------------------------------------------------------------ pisos

def pared(chains, k, H):
    """Lema 4: pared de un lado. Devuelve lista de composiciones omega_s."""
    def tam(c, s):
        if c is None or chains[c][0] < s:
            return 1
        return 1 + sum(1 for x in chains[c] if x >= s)
    items = [i for i, c in enumerate(chains) if c[0] >= 1]
    T1 = sum(tam(i, 1) for i in items)
    items = items + [None] * (H[0] - T1)
    out = [[tam(i, 1) for i in items]]
    for s in range(1, k):
        delta = H[s - 1] - H[s]
        nuevo = []
        afect = [idx for idx, it in enumerate(items)
                 if it is not None and tam(it, s + 1) < tam(it, s)]
        ultimo = afect[-1] if afect else None
        for idx, it in enumerate(items):
            if idx in afect:
                w = tam(it, s)
                keep = it if (tam(it, s + 1) >= 2) else None
                nuevo.append(keep)
                if not (delta == 1 and idx == ultimo):
                    nuevo.append(None)
            else:
                nuevo.append(it if (it is None or tam(it, s + 1) >= 2) else None)
        if delta == 1 and not afect:
            pos = max(i for i, it in enumerate(nuevo) if it is None)
            del nuevo[pos]
        items = nuevo
        out.append([tam(i, s + 1) for i in items])
        assert sum(out[-1]) == H[s], (s, sum(out[-1]), H[s])
    return out


def ideal(pisos, n):
    """Celdas del ideal: piso s (0-index) -> E(pi_s) x {s}."""
    cel = set()
    for s, comp in enumerate(pisos):
        M = sum(comp)
        cuts = list(itertools.accumulate(comp))[:-1]
        for l in cuts:
            for x in range(M - l):
                for y in range(l):
                    cel.add((x, y, s))
    return cel


def verificar(cel, h, n):
    """Ideal de orden, puro de grado n-3, función de Hilbert h."""
    for (x, y, z) in cel:
        for d in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(d) >= 0 and d not in cel:
                return "no cerrado"
        if all(e not in cel for e in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1))):
            if x + y + z != n - 3:
                return "no puro"
    hf = [0] * (n - 2)
    for c in cel:
        hf[sum(c)] += 1
    if hf != h:
        return "h distinto"
    return None


# ------------------------------------------------------------ h por otra vía

def h_dual(m, rectas, p, a):
    """h de M = N(a)^* por conteo de generadores de N(a).

    T_M(x,1) = T_N(1,x) = sum_{A genera} (x-1)^{|A|-3} = sum_i h_i x^{n-3-i}.
    Conjuntos no generadores: vacío, dentro de una clase de puntos, o de rango 2
    (dentro de una única recta y no dentro de una clase).
    """
    w = [1] * m
    w[p] = a
    n = sum(w)
    ng = [0] * (n + 1)
    ng[0] = 1
    for j in range(1, n + 1):
        ng[j] += sum(comb(wx, j) for wx in w)
        for L in rectas:
            ML = sum(w[x] for x in L)
            ng[j] += comb(ML, j) - sum(comb(w[x], j) for x in L)
    span = [comb(n, j) - ng[j] for j in range(n + 1)]
    # sum_j span_j (x-1)^(j-3) como polinomio en x: coeficiente de x^d
    d = n - 3
    coef = [0] * (d + 1)
    for j in range(3, n + 1):
        e = j - 3
        for t in range(e + 1):
            coef[t] += span[j] * comb(e, t) * (-1) ** (e - t)
    return [coef[d - i] for i in range(d + 1)]


def h_bases_bruto(m, rectas, p, a):
    """h por enumeración de bases (sólo espacios chicos): h_i vía T_M(x,1)."""
    w = [1] * m
    w[p] = a
    elems = [x for x in range(m) for _ in range(w[x])]
    n = len(elems)
    lineset = [set(L) for L in rectas]

    def genera(A):
        pts = set(elems[i] for i in A)
        if len(pts) < 3:
            return False
        return not any(pts <= L for L in lineset)
    d = n - 3
    coef = [0] * (d + 1)
    for j in range(3, n + 1):
        cnt = sum(1 for A in itertools.combinations(range(n), j) if genera(A))
        e = j - 3
        for t in range(e + 1):
            coef[t] += cnt * comb(e, t) * (-1) ** (e - t)
    return [coef[d - i] for i in range(d + 1)]


def resolver(m, rectas, p, g, a_list=(1, 2, 3), log=None, verif=True):
    """Corre T con masa final virtual g y verifica los ideales. Devuelve (ok, motivo)."""
    rayos, ext = perfil(m, rectas, p)
    W = sum(rayos)
    k, js, Z = torre(rayos, g)
    H = [W - s - js[s - 1] for s in range(1, k + 1)]
    E = demandas(ext)
    if k < 1:
        return False, "k<1"
    if any(H[s] > H[s - 1] for s in range(1, k)) or len(Z) != len(set(
            sum(max(gi - u, 0) for gi in rayos) - max(g - u, 0) for u in range(1, max(rayos)))) :
        return False, "torre imposible"
    chains = algoritmo_T(k, g, Z, E, log)
    if chains is None:
        return False, "T falla"
    err = control_cadenas(chains, k, H, E)
    if err:
        return False, err
    if not verif:
        return True, None
    om = pared(chains, k, H)
    for a in a_list:
        pisos = [om[s] + [a + js[s]] for s in range(k)]
        n = W + 1 + a - 1 + 1 - 1  # n = W + a
        n = W + a
        cel = ideal(pisos, n)
        h = h_dual(m, rectas, p, a)
        err = verificar(cel, h, n)
        if err:
            return False, "a=%d: %s" % (a, err)
    return True, None
