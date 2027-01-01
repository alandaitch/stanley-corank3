#!/usr/bin/env python3
"""Biblioteca propia de la revision de prueba_HI2_INFORME.md.
Escrita sin leer los prueba_HI2_*.py.

Convenciones.
- Puntos 0..k-1. Un patron es una lista de lugares; un lugar es una lista de pares (i, j).
- sigma es una lista de puntos: sigma[0] es la etapa 1.
- S(u) es la tupla ordenada de etapas de los primeros puntos de los pares del lugar u.
- Sitios 1..n con n = k-1. Una familia es una lista de tuplas de etapas.
"""
import random
import itertools


def tramos(S):
    res = []
    for s in S:
        if res and res[-1][1] == s - 1:
            res[-1][1] = s
        else:
            res.append([s, s])
    return [tuple(t) for t in res]


def stage_sets(places, sigma):
    pos = {v: i + 1 for i, v in enumerate(sigma)}
    out = []
    for pl in places:
        S = tuple(sorted(min(pos[i], pos[j]) for (i, j) in pl))
        assert len(set(S)) == len(S)
        out.append(S)
    return out


# ---------------------------------------------------------------------------
# Decision por la DEFINICION (E1): busqueda completa de omega.
# ---------------------------------------------------------------------------
def serves_def(Sl, k, limit_nodes=None):
    """Existe un orden omega de todos los lugares tal que, para todo segmento
    inicial P y todo s en 1..k-1, |T_s cap P| - |T_{s+1} cap P| esta en {0,1}.
    Busqueda en profundidad sobre segmentos iniciales, con memoria de los
    segmentos fallidos. Los lugares con el mismo S son intercambiables: se usa
    siempre el primero sin colocar de cada clase (completo por simetria)."""
    m = len(Sl)
    classes = {}
    for u, S in enumerate(Sl):
        classes.setdefault(S, []).append(u)
    classes = list(classes.values())
    full = (1 << m) - 1
    a = [0] * (k + 2)  # a[s] = |T_s cap P|, a[k] = a[k+1] = 0
    failed = set()
    cnt = [0]

    def ok():
        for s in range(1, k):
            d = a[s] - a[s + 1]
            if d < 0 or d > 1:
                return False
        return True

    def dfs(mask):
        if mask == full:
            return True
        if mask in failed:
            return False
        cnt[0] += 1
        for mem in classes:
            u = -1
            for x in mem:
                if not (mask >> x) & 1:
                    u = x
                    break
            if u < 0:
                continue
            for s in Sl[u]:
                a[s] += 1
            good = ok()
            if good and dfs(mask | (1 << u)):
                for s in Sl[u]:
                    a[s] -= 1
                return True
            for s in Sl[u]:
                a[s] -= 1
        failed.add(mask)
        return False

    return dfs(0)


def check_omega_def(Sl, k, omega):
    """Controla (E1) por definicion para un orden omega (lista de indices de lugar)."""
    if sorted(omega) != list(range(len(Sl))):
        return False
    a = [0] * (k + 2)
    for u in omega:
        for s in Sl[u]:
            a[s] += 1
        for s in range(1, k):
            if a[s] - a[s + 1] not in (0, 1):
                return False
    return True


# ---------------------------------------------------------------------------
# Criterio del Lema R: proceso libre.
# ---------------------------------------------------------------------------
def fire_effect(tr, occ):
    """tr: lista de tramos (p,q). occ: mascara de sitios ocupados (bit s-1).
    Devuelve la nueva mascara o None si no es legal."""
    new = occ
    for (p, q) in tr:
        if (occ >> (q - 1)) & 1:
            return None
        if p >= 2:
            if not (occ >> (p - 2)) & 1:
                return None
    for (p, q) in tr:
        if p >= 2:
            new &= ~(1 << (p - 2))
        new |= 1 << (q - 1)
    return new


def free_moves(occ, n):
    """Pasos libres posibles: (s, nueva_mascara)."""
    res = []
    for s in range(1, n + 1):
        if (occ >> (s - 1)) & 1:
            continue
        if s == 1:
            res.append((1, occ | 1))
        elif (occ >> (s - 2)) & 1:
            res.append((s, (occ & ~(1 << (s - 2))) | (1 << (s - 1))))
    return res


def fires_path(fam, n):
    """fam: lista de tuplas (conjuntos S no vacios). Busca una corrida del proceso
    libre que dispara todo. Devuelve lista de eventos ('F', i) / ('P', s) o None."""
    m = len(fam)
    trs = [tramos(S) for S in fam]
    full = (1 << m) - 1
    # clases de conjuntos iguales (intercambiables)
    first_unfired = {}
    seen = set()
    parent = {}
    start = (0, 0)
    seen.add(start)
    stack = [start]
    classes = {}
    for i, S in enumerate(fam):
        classes.setdefault(S, []).append(i)
    classes = list(classes.values())
    while stack:
        st = stack.pop()
        occ, mask = st
        if mask == full:
            ev = []
            while st in parent:
                st, e = parent[st]
                ev.append(e)
            ev.reverse()
            return ev
        for mem in classes:
            u = -1
            for x in mem:
                if not (mask >> x) & 1:
                    u = x
                    break
            if u < 0:
                continue
            new = fire_effect(trs[u], occ)
            if new is None:
                continue
            nst = (new, mask | (1 << u))
            if nst not in seen:
                seen.add(nst)
                parent[nst] = (st, ('F', u))
                stack.append(nst)
        for s, new in free_moves(occ, n):
            nst = (new, mask)
            if nst not in seen:
                seen.add(nst)
                parent[nst] = (st, ('P', s))
                stack.append(nst)
    return None


def fires(fam, n):
    return fires_path(fam, n) is not None


def merged_family(Sl):
    return [S for S in Sl if len(S) >= 2]


def serves_lemma(Sl, k):
    return fires(merged_family(Sl), k - 1)


# ---------------------------------------------------------------------------
# Certificado: construye omega siguiendo la idea del Lema R y lo controla por definicion.
# ---------------------------------------------------------------------------
def build_omega(Sl, k):
    n = k - 1
    merged = [u for u, S in enumerate(Sl) if len(S) >= 2]
    fam = [Sl[u] for u in merged]
    path = fires_path(fam, n)
    if path is None:
        return None
    h = [0] * (k + 2)
    events = []
    for e in path:
        if e[0] == 'F':
            u = merged[e[1]]
            for s in Sl[u]:
                h[s] += 1
            events.append(('F', u))
        else:
            h[e[1]] += 1
            events.append(('P', e[1]))
    # extension a F por la regla del Lema de la red
    F = [0] * (k + 2)
    for s in range(1, k + 1):
        F[s] = k - s
    guard = 0
    while any(h[s] < F[s] for s in range(1, k + 1)):
        guard += 1
        assert guard < 10000
        D = [s for s in range(1, k + 1) if h[s] < F[s]]
        mn = min(h[s] for s in D)
        s = min(x for x in D if h[x] == mn)
        h[s] += 1
        events.append(('P', s))
    priv = {}
    for u, S in enumerate(Sl):
        if len(S) == 1:
            priv.setdefault(S[0], []).append(u)
    order = []
    for e in events:
        if e[0] == 'F':
            order.append(e[1])
        else:
            lst = priv.get(e[1], [])
            if not lst:
                return ('ERROR_sin_privado', e)
            order.append(lst.pop())
    order.reverse()
    return order


def certify(Sl, k):
    """True si hay certificado omega y pasa (E1) por definicion."""
    om = build_omega(Sl, k)
    if om is None:
        return False
    if isinstance(om, tuple):
        return None
    return check_omega_def(Sl, k, om)


# ---------------------------------------------------------------------------
# Generadores
# ---------------------------------------------------------------------------
def random_pattern(k, rng, pnew=None):
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    rng.shuffle(pairs)
    if pnew is None:
        pnew = rng.choice([0.03, 0.08, 0.15, 0.3, 0.5, 0.8, 1.0])
    places = []
    used = []
    for (i, j) in pairs:
        cand = [t for t in range(len(places)) if i not in used[t] and j not in used[t]]
        if cand and rng.random() > pnew:
            t = rng.choice(cand)
            places[t].append((i, j))
            used[t].add(i)
            used[t].add(j)
        else:
            places.append([(i, j)])
            used.append({i, j})
    return places


def merged_graph_edges(places):
    return [pr for pl in places if len(pl) >= 2 for pr in pl]


def forest_pattern(k, rng):
    """Patron cuyos pares fusionados forman un bosque."""
    pts = list(range(k))
    rng.shuffle(pts)
    mode = rng.random()
    edges = []
    for i in range(1, k):
        v = pts[i]
        r = rng.random()
        if r < 0.12:
            continue
        if mode < 0.3:
            p = pts[rng.randrange(min(i, 2))]      # estrellas
        elif mode < 0.55:
            p = pts[i - 1]                          # camino
        else:
            p = pts[rng.randrange(i)]
        edges.append((min(v, p), max(v, p)))
    rng.shuffle(edges)
    places = []
    used = []
    for (i, j) in edges:
        cand = [t for t in range(len(places)) if i not in used[t] and j not in used[t]]
        if cand and rng.random() < 0.8:
            t = rng.choice(cand)
            places[t].append((i, j))
            used[t].add(i)
            used[t].add(j)
        else:
            places.append([(i, j)])
            used.append({i, j})
    have = set(pr for pl in places for pr in pl)
    for i in range(k):
        for j in range(i + 1, k):
            if (i, j) not in have:
                places.append([(i, j)])
    return places


def is_forest(k, edges):
    par = list(range(k))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for (i, j) in edges:
        a, b = find(i), find(j)
        if a == b:
            return False
        par[a] = b
    return True


def children_first_order(k, edges, rng, mode='random'):
    """Un sigma con cada punto antes que su padre en el bosque `edges`."""
    adj = {v: [] for v in range(k)}
    for (i, j) in edges:
        adj[i].append(j)
        adj[j].append(i)
    parent = {}
    seen = set()
    roots = []
    verts = list(range(k))
    rng.shuffle(verts)
    for r in verts:
        if r in seen:
            continue
        roots.append(r)
        seen.add(r)
        parent[r] = None
        q = [r]
        while q:
            x = q.pop(rng.randrange(len(q)))
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    parent[y] = x
                    q.append(y)
    nchild = {v: 0 for v in range(k)}
    for v, p in parent.items():
        if p is not None:
            nchild[p] += 1
    if mode == 'random':
        ready = [v for v in range(k) if nchild[v] == 0]
        order = []
        while ready:
            v = ready.pop(rng.randrange(len(ready)))
            order.append(v)
            p = parent[v]
            if p is not None:
                nchild[p] -= 1
                if nchild[p] == 0:
                    ready.append(p)
    else:  # posorden
        ch = {v: [] for v in range(k)}
        for v, p in parent.items():
            if p is not None:
                ch[p].append(v)
        order = []

        def post(x):
            for y in ch[x]:
                post(y)
            order.append(x)
        for r in roots:
            post(r)
    return order, parent


def hypothesis_U1(fam):
    fin = [q for S in fam for (p, q) in tramos(S)]
    return len(fin) == len(set(fin))


def lim_intervals(fam, n):
    iv = []
    for S in fam:
        tr = tramos(S)
        for idx, (p, q) in enumerate(tr):
            lim = tr[idx + 1][0] - 2 if idx + 1 < len(tr) else n
            iv.append((q, lim))
    return iv


def assign_distinct_greedy(iv):
    """Puntos enteros distintos, uno por intervalo, barrido por vencimiento. True/False."""
    import heapq
    if not iv:
        return True
    items = sorted(iv)
    hp = []
    i = 0
    x = items[0][0]
    cnt = 0
    while i < len(items) or hp:
        if not hp and i < len(items) and items[i][0] > x:
            x = items[i][0]
        while i < len(items) and items[i][0] <= x:
            heapq.heappush(hp, items[i][1])
            i += 1
        lim = heapq.heappop(hp)
        if lim < x:
            return False
        x += 1
    return True


def assign_distinct_hall(iv):
    """Condicion de Hall para intervalos: para toda ventana [x,y], los intervalos
    contenidos en ella son a lo sumo y-x+1."""
    if not iv:
        return True
    lo = min(a for a, b in iv)
    hi = max(b for a, b in iv)
    for x in range(lo, hi + 1):
        for y in range(x, hi + 1):
            c = sum(1 for (a, b) in iv if x <= a and b <= y)
            if c > y - x + 1:
                return False
    return True


def assign_distinct_matching(iv):
    """Emparejamiento maximo por caminos aumentantes (independiente de los otros dos)."""
    pts = {}
    for idx, (a, b) in enumerate(iv):
        if a > b:
            return False
    owner = {}

    def try_(i, vis):
        a, b = iv[i]
        for x in range(a, b + 1):
            if x in vis:
                continue
            vis.add(x)
            if x not in owner or try_(owner[x], vis):
                owner[x] = i
                return True
        return False
    for i in range(len(iv)):
        if not try_(i, set()):
            return False
    return True


def extend_family(fam, n, iv_assign):
    pass
