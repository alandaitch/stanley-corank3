# N con pesos {1,2} bajo (H1); construcción del Teorema C (Lema S como en la prueba) e ideal contra h.
# Código propio del revisor.
import itertools, random
from math import comb
from rv_core import dprima, pisos, medidas
from rv_geo import h_vector, ideal_de_pila, verificar_ideal


def armar_N(mS, LS, L0p, u0, rng, frac=1.0):
    """S' con mS puntos y rectas LS (todas), L0p recta (frozenset, puede tener 0 o 1 puntos: entonces no es
    recta de S'). Agrega u0 unidades a L0. Secantes: por unidad, emparejamiento al azar de rectas de dos
    puntos de S' que no cortan L0p, sin repetir pares. Devuelve dict con N y datos."""
    X = [p for p in range(mS) if p not in L0p]
    dos = [y for y in LS if len(y) == 2 and not (y & L0p)]
    libres = set(dos)
    U = list(range(mS, mS + u0))
    secantes = []
    for u in U:
        cand = list(libres)
        rng.shuffle(cand)
        cubiertos = set()
        for y in cand:
            if rng.random() > frac:
                continue
            if not (y & cubiertos):
                cubiertos |= y
                secantes.append((u, y))
                libres.discard(y)
    sec_set = {y for (u, y) in secantes}
    peso = {p: 2 for p in range(mS)}
    for u in U:
        peso[u] = 1
    rectasN = []
    L0N = frozenset(set(L0p) | set(U))
    rectasN.append(L0N)
    pares = []
    for y in LS:
        if y == L0p:
            continue
        if y in sec_set:
            continue
        rectasN.append(y)
        pares.append(y)
    for (u, y) in secantes:
        rectasN.append(frozenset(set(y) | {u}))
    for u in U:
        cub = set()
        for (uu, y) in secantes:
            if uu == u:
                cub |= y
        for yy in X:
            if yy not in cub:
                rectasN.append(frozenset({u, yy}))
    # puntos de L0p con... ya están en L0N. Rectas de S' por puntos de L0p ya incluidas.
    a0 = len(L0p)
    x = len(X)
    Npar = len(pares)
    J = max([len(y) - 2 for y in LS if y != L0p] + [0])
    return dict(peso=peso, rectas=rectasN, a0=a0, x=x, u0=u0, E=len(secantes), Npar=Npar, J=J,
                pares=pares, mS=mS)


def es_lineal_pesos(D):
    pts = list(D["peso"])
    cnt = {}
    for y in D["rectas"]:
        for c in itertools.combinations(sorted(y), 2):
            cnt[c] = cnt.get(c, 0) + 1
    return len(cnt) == comb(len(pts), 2) and all(v == 1 for v in cnt.values())


def lema_S(phi, Z, beta):
    c = list(phi)
    malo = lambda v: v % 3 == beta
    s = sum(c)
    assert s >= Z
    while s > Z:
        bad = [j for j in range(len(c)) if malo(c[j])]
        if not bad:
            break
        c[bad[0]] -= 1
        s -= 1
    if s > Z:
        while s >= Z + 2:
            j = next(j for j in range(len(c)) if c[j] > 0)
            nv = c[j] - 1
            if malo(nv):
                nv -= 1
            s -= c[j] - nv
            c[j] = nv
        if s == Z + 1:
            j = next(j for j in range(len(c)) if c[j] > 0)
            c[j] -= 1
            s -= 1
    assert s == Z and all(0 <= c[j] <= phi[j] for j in range(len(c)))
    return c


def teorema_C(D, variante="literal", orden="rondas", o2="ultima_medio", reparto="lemaS", construir=True):
    """Devuelve dict con hipótesis, criterio y verificación del ideal."""
    u0, a0, x, E, Npar, J = D["u0"], D["a0"], D["x"], D["E"], D["Npar"], D["J"]
    t, eps = u0 // 2, u0 % 2
    delta = max(E - (u0 - 2) * x, 0)
    H3 = (a0 + t >= J + 2) and (a0 + t >= 2)
    H4 = (Npar >= delta) if J == 0 else (Npar >= x // 2 + comb(J + 1, 2) + delta)
    out = dict(H3=H3, H4=H4, delta=delta, t=t, eps=eps)
    if not H3:
        return out
    Kc = a0 + t
    ms = [len(y) - 1 for y in D["pares"]] + [1] * E + [1] * (t * x)
    run = dprima(Kc, x, ms, variante)
    ch = run["cadenas"]
    if orden == "rondas":
        o = list(range(len(ch)))
    elif orden == "103":
        o = sorted(range(len(ch)), key=lambda i: -ch[i][0])
    elif orden == "inverso":
        o = sorted(range(len(ch)), key=lambda i: (-ch[i][0], -i))
    else:
        o = list(orden)
    fl = pisos(Kc, x, ch, o, o2)
    med = medidas(Kc, x, run, fl)
    Z = E + t * x
    phi = med["phi"][1:]
    out.update(F=sum(phi), Z=Z, W=med["W"], sumv=sum(med["v"][1:]), perdida=med["perdida"])
    if reparto == "lemaS":
        if sum(phi) < Z:
            out["criterio"] = False
            return out
        beta = 1 if eps == 0 else 2
        c = lema_S(phi, Z, beta)
    else:  # voraz sobre v (criterio 10.7 con v)
        v = med["v"][1:]
        if sum(v) < Z:
            out["criterio"] = False
            return out
        c, rest = [], Z
        for vj in v:
            cj = min(vj, rest)
            c.append(cj)
            rest -= cj
    cap = sum((2 * cj + eps) // 3 for cj in c)
    out["cap3"] = cap
    out["criterio"] = cap >= E
    v = med["v"][1:]
    out["c_le_v"] = all(c[j] <= v[j] for j in range(x))
    if not out["criterio"] or not construir:
        return out
    # s_j voraz
    s, rest = [], E
    for cj in c:
        sj = min((2 * cj + eps) // 3, rest)
        s.append(sj)
        rest -= sj
    pila = []
    for j in range(x):
        comp = [tt[2] for tt in fl[j]]
        cj = c[j]
        assert all(p == 1 for p in comp[len(comp) - cj:]) if cj else True
        base = comp[: len(comp) - cj]
        o_j = 2 * cj + eps - 3 * s[j]
        nuevo = [2 * p for p in base] + [3] * s[j] + [1] * o_j
        pila.append((2, nuevo))
    n = sum(D["peso"].values())
    h = h_vector(D["peso"], D["rectas"])
    G = ideal_de_pila(pila)
    ok, msg = verificar_ideal(G, h, n - 3)
    out["ideal"] = ok
    out["msg"] = msg
    out["n"] = n
    return out
