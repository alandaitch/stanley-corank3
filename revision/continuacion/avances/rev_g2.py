# Revisión del grupo 2 (pesos uno y dos): teoremas I, U, D, D6 y lema 7.1.
# Hipótesis, órdenes, condiciones (a)(b)(c) y constructor de inserción: código propio.
# El certificado D' de la base se pide al material (dprima.py) y, aparte, el ideal completo
# se pide también a insercion.build. Todo ideal se verifica con rev_nucleo.verify.
import os, sys, random, itertools, time, json
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from rev_nucleo import *
MAT = os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "pesos-uno-y-dos")
sys.path.insert(1, MAT)
import nucleo as MN          # Geo del material (sólo para llamar a sus constructores)
import dprima as MD
import insercion as MI

# ------------------------------------------------------------ utilidades
def mass(L, w):
    return sum(w[p] for p in L)

def lines_through(p, lines):
    return [L for L in lines if p in L]

def groups(p, cur, lines, w):
    cs = set(cur)
    out = []
    for L in lines:
        if p in L:
            g = (L - {p}) & cs
            if g:
                out.append((frozenset(g), sum(w[x] for x in g), L))
    return out

def stack(floors):
    I, h0 = set(), 0
    for a, comp in floors:
        E = escalera(comp)
        for z in range(h0, h0 + a):
            for (x, y) in E:
                I.add((x, y, z))
        h0 += a
    return I

def escalera(comp):
    W = sum(comp)
    cuts = list(itertools.accumulate(comp))[:-1]
    return {(x, y) for l in cuts for x in range(W - l) for y in range(l)}

def dprime_ideal(pts, lines, w):
    Ls = restrict(pts, lines)
    G = MN.Geo(pts, [list(L) for L in Ls], {p: w[p] for p in pts})
    n, K, sec = MD.profile(G)
    fl, why = MD.dprime_floors(n, K, sec)
    if fl is None:
        return None
    return stack(fl)

# ------------------------------------------------------------ bases (lema 2.2)
def base1(pts, lines, w):
    I = dprime_ideal(pts, lines, w)
    return None if I is None else (I, 2)

def base2(pts, lines, b):
    I = dprime_ideal(pts, lines, {p: 1 for p in pts})
    if I is None:
        return None
    D = {(b*u[0]+v[0], b*u[1]+v[1], b*u[2]+v[2]) for u in I for v in itertools.product(range(b), repeat=3)}
    return D, 2

def base3(m_pts, apex, w, rng=None):
    comp = [w[x] for x in m_pts]
    if rng:
        rng.shuffle(comp)
    return {(x, y, z) for (x, y) in escalera(comp) for z in range(w[apex])}, 2

def kappa(I, s, n0):
    return n0 - 1 - max(m[s] for m in I)

# ------------------------------------------------------------ teorema I
def condiciones(base_pts, order, lines, w, kappa0, first_desig=None):
    """Devuelve (ok, motivo, designados). j=1: first_desig (conjunto) o el más pesado; j>=2: el más pesado."""
    cur = list(base_pts)
    prev_g = prev_a = None
    des = []
    for j, p in enumerate(order, start=1):
        gs = groups(p, cur, lines, w)
        if len(gs) < 2:
            return False, "menos de dos grupos en %s" % p, des
        if j == 1 and first_desig is not None and any(g == first_desig for g, _, _ in gs):
            G = next(x for x in gs if x[0] == first_desig)
        else:
            G = max(gs, key=lambda x: x[1])
        others = [x[1] for x in gs if x is not G]
        lim = 2 if j == 1 else prev_a + 1
        if others and max(others) > lim:
            return False, "(%s) grupo no designado %d > %d en j=%d" % ("a" if j == 1 else "b", max(others), lim, j), des
        if j == 1 and G[1] > kappa0:
            return False, "(c) g1=%d > holgura %d" % (G[1], kappa0), des
        if j > 1 and G[1] > prev_g + prev_a:
            return False, "(c) g_j=%d > %d+%d en j=%d" % (G[1], prev_g, prev_a, j), des
        des.append(G[0])
        prev_g, prev_a = G[1], w[p]
        cur.append(p)
    return True, "ok", des

def construir(I0, s, base_pts, order, des, lines, w, rng=None):
    """Pegado (15) reiterado con el grupo designado al final. Coordenadas: y=s, z=otra, x=la tercera."""
    zax = [i for i in range(3) if i != s][0]
    xax = 3 - s - zax
    I = set(I0)
    cur = list(base_pts)
    for p, G in zip(order, des):
        gs = groups(p, cur, lines, w)
        rest = [x[1] for x in gs if x[0] != G]
        if rng:
            rng.shuffle(rest)
        comp = rest + [sum(w[x] for x in G)]
        E = escalera(comp)
        sec = {(m[xax], m[s]) for m in I if m[zax] == 0}
        if not sec <= E:
            return None, "sección fuera de E en %s" % p
        a = w[p]
        new = set()
        for (x, y) in E:
            for z in range(a):
                v = [0, 0, 0]; v[xax] = x; v[s] = y; v[zax] = z; new.add(tuple(v))
        for m in I:
            v = list(m); v[zax] += a; new.add(tuple(v))
        I = new
        cur.append(p)
    return I, "ok"

# ------------------------------------------------------------ hipótesis
def heavy_lines_of(p, lines, w, thr):
    return [L for L in lines if p in L and mass(L, w) >= thr]

def hyp_U(pts, lines, w):
    return all(len(heavy_lines_of(p, lines, w, 4)) <= 1 for p in pts if w[p] == 1)

def hyp_D_lines(pts, lines, w, thr=5):
    return all(len(heavy_lines_of(p, lines, w, thr)) <= 1 for p in pts if w[p] == 2)

def hyp_D_units(pts, lines, w):
    U = [p for p in pts if w[p] == 1]
    if is_rank3(U, lines):
        return "rango3"
    if any(sum(1 for p in L if w[p] == 1) >= 3 for L in lines):
        return "colineal"
    return None

def heavy_order(cls, lines, w, thr, rng, first=None):
    H = [L for L in lines if mass(L, w) >= thr and any(p in cls for p in L)]
    rng.shuffle(H)
    H.sort(key=lambda L: -mass(L, w))
    order, seen = [], set()
    if first is not None:
        order.append(first); seen.add(first)
    for L in H:
        ps = [p for p in L if p in cls and p not in seen]
        rng.shuffle(ps)
        for p in ps:
            order.append(p); seen.add(p)
    rest = [p for p in cls if p not in seen]
    rng.shuffle(rest)
    return order + rest

# ------------------------------------------------------------ recetas de U, D, D6
def receta_U(pts, lines, w, rng, all_x=False):
    """Devuelve lista de (base_pts, I0, s, kappa0, order, first_desig) según la prueba de U."""
    D = [p for p in pts if w[p] == 2]
    Uu = [p for p in pts if w[p] == 1]
    if len(D) <= 1:
        return "externo"
    out = []
    if is_rank3(D, lines):
        b = base2(D, restrict(D, lines), 2)
        if b is None:
            return "base D' falló"
        bases = [(list(D), b[0], b[1])]
    else:
        Lm = next(L for L in lines if set(D) <= L)
        xs = [p for p in Uu if p not in Lm]
        if not all_x:
            xs = xs[:1]
        bases = []
        for x in xs:
            I0, s = base3(D, x, w, rng)
            bases.append((list(D) + [x], I0, s))
    for bp, I0, s in bases:
        cls = [p for p in pts if p not in bp]
        order = heavy_order(cls, lines, w, 4, rng)
        out.append((bp, I0, s, kappa(I0, s, sum(w[p] for p in bp)), order, None))
    return out

def receta_D(pts, lines, w, rng, thr=5, all_x=False):
    Uu = [p for p in pts if w[p] == 1]
    D = [p for p in pts if w[p] == 2]
    if not D:
        return "teorema A"
    kind = hyp_D_units(pts, lines, w)
    if kind == "rango3":
        b = base1(Uu, restrict(Uu, lines), w)
        if b is None:
            return "base D' falló"
        bases = [(list(Uu), b[0], b[1])]
    else:
        Lm = next(L for L in lines if set(Uu) <= L)
        xs = [p for p in D if p not in Lm]
        if not all_x:
            xs = xs[:1]
        bases = []
        for x in xs:
            I0, s = base3(Uu, x, w, rng)
            bases.append((list(Uu) + [x], I0, s))
    out = []
    for bp, I0, s in bases:
        cls = [p for p in pts if p not in bp]
        order = heavy_order(cls, lines, w, thr, rng)
        out.append((bp, I0, s, kappa(I0, s, sum(w[p] for p in bp)), order, None))
    return out

def arranques_D6(pts, lines, w):
    Uu = set(p for p in pts if w[p] == 1)
    D = [p for p in pts if w[p] == 2]
    heavy = [L for L in lines if mass(L, w) >= 6 and any(w[p] == 2 for p in L)]
    res = []
    if heavy:
        top = max(mass(L, w) for L in heavy)
        for L in heavy:
            if mass(L, w) != top:
                continue
            for p in L:
                if w[p] == 2 and all(len(M & Uu) <= 2 for M in lines if p in M and M != L):
                    res.append((p, L))
    else:
        for p in D:
            Ms = [M for M in lines if p in M]
            best = max(len(M & Uu) for M in Ms)
            for L in Ms:
                if len(L & Uu) == best and all(len(M & Uu) <= 2 for M in Ms if M != L):
                    res.append((p, L))
    return res

def receta_D6(pts, lines, w, rng, debil=False):
    Uu = [p for p in pts if w[p] == 1]
    if not is_rank3(Uu, lines):
        return "U sin rango 3"
    st = arranques_D6(pts, lines, w)
    if debil:
        if st:
            return "tiene arranque"
        Us = set(Uu)
        st = [(p, max((M for M in lines if p in M), key=lambda M: (mass(M, w), len(M & Us)))) for p in pts if w[p] == 2]
    if not st:
        return "sin arranque"
    b = base1(Uu, restrict(Uu, lines), w)
    if b is None:
        return "base D' falló"
    I0, s = b
    out = []
    for (p0, L0) in st[:3]:
        cls = [p for p in pts if w[p] == 2]
        order = [p0]
        rest_l0 = [p for p in L0 if w[p] == 2 and p != p0]
        rng.shuffle(rest_l0)
        order += rest_l0
        tail = heavy_order([p for p in cls if p not in order], lines, w, 6, rng)
        order += tail
        G1 = frozenset(L0 & set(Uu))
        if not G1 and not debil:
            STATS["D6: l* sin unidades (G1 vacío)"] += 1
        out.append((list(Uu), I0, s, kappa(I0, s, len(Uu)), order, G1 if G1 else None))
    return out

# ------------------------------------------------------------ evaluación de una instancia
STATS = Counter()
FALLAS = []

def evaluar(tag, pts, lines, w, rng, all_x=False, adversario=False, material=True):
    """Aplica las recetas de los teoremas cuyas hipótesis se cumplen. Con adversario=True,
    también aplica cada receta cuando falla exactamente la hipótesis de rectas pesadas."""
    Ls = restrict(pts, lines)
    if not is_rank3(pts, Ls):
        return
    h = None
    teos = []
    hU, hD5, hD6 = hyp_U(pts, Ls, w), hyp_D_lines(pts, Ls, w, 5), hyp_D_lines(pts, Ls, w, 6)
    uk = hyp_D_units(pts, Ls, w)
    if hU:
        teos.append(("U", receta_U))
    elif adversario:
        teos.append(("U-debil", receta_U))
    if uk and hD5:
        teos.append(("D", receta_D))
    elif adversario and uk and not hD5:
        teos.append(("D-debil", receta_D))
    if adversario and not uk and any(w[p] == 2 for p in pts) and any(w[p] == 1 for p in pts):
        Uu = [p for p in pts if w[p] == 1]
        if len(Uu) == 2:
            teos.append(("D-dos-unidades", lambda P, L, W, r, all_x=False: receta_D_dos(P, L, W, r)))
    if uk == "rango3" and hD6:
        teos.append(("D6", lambda P, L, W, r, all_x=False: receta_D6(P, L, W, r)))
        if adversario:
            teos.append(("D6-sin-arranque", lambda P, L, W, r, all_x=False: receta_D6(P, L, W, r, debil=True)))
    for name, rec in teos:
        r = rec(pts, Ls, w, rng, all_x=all_x) if name not in ("D6", "D-dos-unidades", "D6-sin-arranque") else rec(pts, Ls, w, rng)
        if isinstance(r, str):
            STATS[name + ":" + r] += 1
            continue
        for (bp, I0, s, k0, order, fd) in r:
            ok, why, des = condiciones(bp, order, Ls, w, k0, fd)
            if not ok:
                STATS[name + ":condiciones fallan"] += 1
                if name in ("U", "D", "D6"):
                    FALLAS.append((tag, name, "condiciones", why, sorted(pts), {str(p): w[p] for p in pts}))
                    continue
                # adversario: se construye igual con el más pesado designado
                cur, des = list(bp), []
                for j, p in enumerate(order):
                    gs = groups(p, cur, Ls, w)
                    G = (next((g for g, _, _ in gs if g == fd), None) if j == 0 and fd else None) or max(gs, key=lambda x: x[1])[0]
                    des.append(G); cur.append(p)
                I, why2 = construir(I0, s, bp, order, des, Ls, w, rng)
                if I is None:
                    STATS[name + ":sin condiciones, seccion falla"] += 1
                else:
                    if h is None:
                        h = hvec_count(w, Ls)
                    STATS[name + (":sin condiciones, ideal ok" if verify(I, h)[0] else ":sin condiciones, ideal malo")] += 1
                continue
            I, why2 = construir(I0, s, bp, order, des, Ls, w, rng)
            if I is None:
                STATS[name + ":seccion"] += 1
                FALLAS.append((tag, name, "seccion", why2, sorted(pts)))
                continue
            if h is None:
                h = hvec_count(w, Ls)
            ok3, why3 = verify(I, h)
            if not ok3:
                STATS[name + ":ideal falla"] += 1
                FALLAS.append((tag, name, "ideal", why3, sorted(pts)))
                continue
            STATS[name + ":verificado"] += 1
        # constructor del material, una vez por instancia y teorema
        if material and name in ("U", "D") and not isinstance(r, str):
            bp, I0, s, k0, order, fd = r[0]
            G = MN.Geo(pts, [list(L) for L in Ls], {p: w[p] for p in pts})
            if name == "U" and is_rank3([p for p in pts if w[p] == 2], Ls):
                cert, why = MI.build(G, bp, order, "dilated")
            elif name == "D" and uk == "rango3":
                cert, why = MI.build(G, bp, order, "dprime")
            else:
                cert, why = MI.build(G, (bp[:-1], bp[-1]), order, "rank2")
            if cert is None:
                STATS[name + ":material falla"] += 1
                FALLAS.append((tag, name, "material", why, sorted(pts)))
            else:
                if h is None:
                    h = hvec_count(w, Ls)
                okm, wm = verify(cert.mons, h)
                STATS[name + (":material verificado" if okm else ":material ideal falla")] += 1
                if not okm:
                    FALLAS.append((tag, name, "material ideal", wm, sorted(pts)))

def receta_D_dos(pts, lines, w, rng):
    """Adversario: D con U colineal de dos unidades (fuera de la hipótesis)."""
    Uu = [p for p in pts if w[p] == 1]
    D = [p for p in pts if w[p] == 2]
    Lm = next(L for L in lines if set(Uu) <= L)
    xs = [p for p in D if p not in Lm]
    if not xs:
        return "sin apice"
    I0, s = base3(Uu, xs[0], w, rng)
    bp = Uu + [xs[0]]
    order = heavy_order([p for p in pts if p not in bp], lines, w, 5, rng)
    return [(bp, I0, s, kappa(I0, s, sum(w[p] for p in bp)), order, None)]
