# PVE propias: ideal, verificación directa y dos buscadores exactos.
# Buscador 1: programa entero propio (flujo de cortes, HiGHS vía scipy).
# Buscador 2: búsqueda en profundidad exhaustiva (sólo n chico).
import itertools
import numpy as np

def ideal(n, pisos):
    """pisos: lista de (tau, composición), de abajo hacia arriba. Devuelve el conjunto de celdas."""
    G = set(); z0 = 0; W = n
    for t, comp in pisos:
        W -= t
        assert sum(comp) == W, (W, comp)
        cortes = list(itertools.accumulate(comp))[:-1]
        for z in range(z0, z0 + t):
            for l in cortes:
                for x in range(W - l):
                    for y in range(l):
                        G.add((x, y, z))
        z0 += t
    return G

def verificar(G, h):
    """Cierre, pureza de grado d=len(h)-1 y función de Hilbert igual a h."""
    d = len(h) - 1
    for (x, y, z) in G:
        for c in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(c) >= 0 and c not in G:
                return False, "cierre"
    for (x, y, z) in G:
        if x + y + z < d and not any(c in G for c in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1))):
            return False, "pureza"
        if x + y + z > d:
            return False, "grado"
    cnt = [0] * (d + 1)
    for c in G:
        cnt[sum(c)] += 1
    return (cnt == list(h)), ("ok" if cnt == list(h) else "hilbert")

def ventanas_ok(n, pisos):
    W = n; prev = None
    for t, comp in pisos:
        W -= t
        cs = set(itertools.accumulate(comp[:-1]))
        if len(comp) < 2: return False
        if prev is not None:
            for l in cs:
                if not any(c in prev for c in range(l, l + t + 1)): return False
        prev = cs
    return True

def Lam(sec):
    return lambda l: sum(1 for m in sec if m >= l)

# ---------- buscador 1: programa entero ----------
def buscar_milp(n, K, sec, patron, tl=120, cmax=None):
    """Existe PVE con espesores 'patron' (de abajo hacia arriba), último total K y (7.1)?"""
    from scipy.optimize import milp, LinearConstraint, Bounds
    H = n - K; assert sum(patron) == H
    La = Lam(sec); M = max(sec) if sec else 2
    if cmax is None: cmax = max(2, M)
    Ws = []; W = n
    for t in patron:
        W -= t; Ws.append(W)
    var = {}  # (s,i,j) -> índice
    for s, W in enumerate(Ws):
        for i in range(W):
            for j in range(i + 1, min(W, i + cmax) + 1):
                if (i, j) == (0, W): continue
                c = j - i
                if c >= 2 and patron[s] == 1 and La(c + 1) == 0: continue
                if patron[s] == 2 and La(c + 2) == 0: continue  # y_c <= Lambda_{c+2}
                var[(s, i, j)] = len(var)
    nv = len(var); rows = []; lo = []; hi = []
    def fila(coefs, a, b):
        r = np.zeros(nv)
        for k, v in coefs: r[k] += v
        rows.append(r); lo.append(a); hi.append(b)
    for s, W in enumerate(Ws):
        fila([(var[k], 1) for k in var if k[0] == s and k[1] == 0], 1, 1)
        fila([(var[k], 1) for k in var if k[0] == s and k[2] == W], 1, 1)
        for l in range(1, W):
            fila([(var[k], 1) for k in var if k[0] == s and k[2] == l] +
                 [(var[k], -1) for k in var if k[0] == s and k[1] == l], 0, 0)
    entra = lambda s, l: [var[k] for k in var if k[0] == s and k[2] == l]
    for s in range(len(Ws) - 1):
        t = patron[s + 1]
        for l in range(1, Ws[s + 1]):
            co = [(k, 1) for k in entra(s + 1, l)]
            for m in range(l, l + t + 1):
                if 1 <= m <= Ws[s] - 1:
                    co += [(k, -1) for k in entra(s, m)]
            fila(co, -np.inf, 0)
    cm = max([j - i for (_, i, j) in var] + [2])
    for c in range(2, cm + 2):
        co = []
        for (s, i, j), k in var.items():
            sz = j - i
            if patron[s] == 1 and sz == c: co.append((k, 1))
            if patron[s] == 2 and sz in (c, c - 1): co.append((k, 1))
        fila(co, La(c + 1), La(c + 1))
    A = np.array(rows)
    res = milp(np.zeros(nv), constraints=LinearConstraint(A, lo, hi), integrality=np.ones(nv),
               bounds=Bounds(0, 1), options={"time_limit": tl, "presolve": True})
    if res.status == 0:
        x = np.round(res.x).astype(int); pisos = []
        for s, W in enumerate(Ws):
            arcs = sorted((i, j) for (ss, i, j), k in var.items() if ss == s and x[k] == 1)
            comp = []; pos = 0
            d = dict(arcs)
            while pos < W:
                comp.append(d[pos] - pos); pos = d[pos]
            pisos.append((patron[s], comp))
        return "ok", pisos
    if res.status == 2:
        return "infactible", None
    return "tiempo", None

# ---------- buscador 2: profundidad exhaustiva ----------
def buscar_dfs(n, K, sec, patron, limite=None):
    """Recorre todas las PVE con ese patrón, poda por (7.1) parcial y memoria de estados fallidos."""
    La = Lam(sec); H = n - K
    cm = max([m for m in sec] + [3]) + 2
    target = {c: La(c + 1) for c in range(2, cm + 1)}
    Ws = []; W = n
    for t in patron:
        W -= t; Ws.append(W)
    fallidos = set(); visitas = [0]
    def comps(W, t, acc, prevcuts):
        # composiciones de W con >=2 partes, ventanas contra prevcuts, poda por acc
        out = []
        def rec(pos, parts, a):
            if pos == W:
                if len(parts) >= 2: out.append((tuple(parts), a))
                return
            for c in range(1, W - pos + 1):
                if pos == 0 and c == W: continue
                nxt = pos + c
                if nxt < W and prevcuts is not None and not any(m in prevcuts for m in range(nxt, nxt + t + 1)):
                    continue
                a2 = dict(a); bad = False
                for cc in ((c,) if t == 1 else (c, c + 1)):
                    if cc >= 2:
                        a2[cc] = a2.get(cc, 0) + 1
                        if a2[cc] > target.get(cc, 0): bad = True
                if bad: continue
                rec(nxt, parts + [c], a2)
        rec(0, [], acc)
        return out
    def go(s, prevcuts, acc):
        visitas[0] += 1
        if limite and visitas[0] > limite: raise TimeoutError
        key = (s, prevcuts, tuple(sorted(acc.items())))
        if key in fallidos: return None
        if s == len(Ws):
            if all(acc.get(c, 0) == target[c] for c in target): return []
            fallidos.add(key); return None
        for comp, a2 in comps(Ws[s], patron[s], acc, prevcuts):
            cuts = frozenset(itertools.accumulate(comp[:-1]))
            r = go(s + 1, cuts, a2)
            if r is not None: return [(patron[s], list(comp))] + r
        fallidos.add(key); return None
    try:
        r = go(0, None, {})
    except TimeoutError:
        return "tiempo", None
    return ("ok", r) if r is not None else ("infactible", None)

def patrones(H):
    if H == 0:
        yield (); return
    for t in (1, 2):
        if t <= H:
            for p in patrones(H - t): yield (t,) + p
