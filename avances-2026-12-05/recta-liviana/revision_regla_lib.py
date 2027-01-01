# Biblioteca propia de la revision de regla_INFORME.md (5 de diciembre de 2026).
# Escrita desde las definiciones (RF 6.11, 6.12; H4R 2). No usa ningun programa del autor.
#
# Modelo. Los puntos de R se nombran 1..k por su posicion en sigma. El par (s,t), s<t, es la recta r_s r_t.
# Un LUGAR es un punto de L (anfitrion, con peso) o un lugar virtual (peso 0, un solo par).
# Un punto libre de L es un lugar sin pares.
# Instancia: dict con
#   k      : numero de puntos de R
#   a      : lista de pesos, a[1..k] (a[0] sin uso)
#   pp     : dict par -> id de lugar
#   w      : lista de pesos de lugares 0..P-1 (virtual = 0), mas los libres al final
#   P      : cantidad de lugares con pares (anfitriones y virtuales)
#   n      : cantidad total de lugares (P + libres)
# omega: permutacion de range(n).
import bisect
import random
from collections import defaultdict


def nueva(k, a, grupos, pesos_grupo, libres):
    """grupos: lista de listas de pares. pesos_grupo: peso de cada grupo (0 = virtual).
    libres: pesos de los puntos libres."""
    pp = {}
    for i, g in enumerate(grupos):
        for p in g:
            pp[p] = i
    w = list(pesos_grupo) + list(libres)
    return dict(k=k, a=[0] + list(a), pp=pp, w=w, P=len(grupos), n=len(w))


def fichas(inst, s):
    """Etapa s: dict lugar -> peso de la ficha t>s que esta en el lugar de (s,t)."""
    pp, a, k = inst['pp'], inst['a'], inst['k']
    return {pp[(s, t)]: a[t] for t in range(s + 1, k + 1)}


def composicion(inst, omega, s):
    f = fichas(inst, s)
    w = inst['w']
    out = []
    for u in omega:
        m = w[u] + f.get(u, 0)
        if m > 0:
            out.append(m)
    return out


def composiciones(inst, omega):
    return [None] + [composicion(inst, omega, s) for s in range(1, inst['k'] + 1)]


def cortes(comp):
    c = []
    x = 0
    for m in comp[:-1]:
        x += m
        c.append(x)
    return c


def lema4_transicion(pi, pi2, delta):
    """Lema 4 directo: todo corte propio l' de pi2 tiene un corte propio l de pi con l' <= l <= l'+delta."""
    assert sum(pi) - sum(pi2) == delta, (sum(pi), sum(pi2), delta)
    C = cortes(pi)
    for l2 in cortes(pi2):
        i = bisect.bisect_left(C, l2)
        if i >= len(C) or C[i] > l2 + delta:
            return False
    return True


def lema4_nucleos(pi, pi2, delta):
    """Mismo criterio por el Lema de nucleos (RF 6.11), con enteros."""
    C2 = set(cortes(pi2))
    x = 0
    for m in pi:
        if m >= delta + 2:
            for z in range(x + 1, x + m - delta):
                if z in C2:
                    return False
        x += m
    return True


def lema4(inst, omega, nucleos=False):
    comps = composiciones(inst, omega)
    f = lema4_nucleos if nucleos else lema4_transicion
    a = inst['a']
    for s in range(1, inst['k']):
        if not f(comps[s], comps[s + 1], a[s + 1]):
            return False
    return True


def fallas4(inst, omega):
    """Cantidad de cortes propios de la etapa s+1 sin pareja, sumados."""
    comps = composiciones(inst, omega)
    a = inst['a']
    tot = 0
    for s in range(1, inst['k']):
        C = cortes(comps[s])
        d = a[s + 1]
        for l2 in cortes(comps[s + 1]):
            i = bisect.bisect_left(C, l2)
            if i >= len(C) or C[i] > l2 + d:
                tot += 1
    return tot


def cond_F(inst, omega):
    """(F) por su definicion: 0 <= D_s(P) <= a(r_{s+1}) para todo s<k y todo segmento inicial P de omega."""
    k, a = inst['k'], inst['a']
    for s in range(1, k):
        f1 = fichas(inst, s)
        f2 = fichas(inst, s + 1) if s + 1 < k else {}
        D = 0
        for u in omega:
            D += f1.get(u, 0) - f2.get(u, 0)
            if D < 0 or D > a[s + 1]:
                return False
    return True


# ---------------- Teorema TP ----------------

def antes(p, q):
    """p ⊏ q (p va antes que q): t_q <= t_p y g_q <= g_p, p != q."""
    return p != q and q[1] <= p[1] and (q[1] - q[0]) <= (p[1] - p[0])


def lugares_pares(inst):
    g = defaultdict(list)
    for p, u in inst['pp'].items():
        g[u].append(p)
    return g


def tp1(inst):
    for u, ps in lugares_pares(inst).items():
        for i in range(len(ps)):
            for j in range(len(ps)):
                if i != j and antes(ps[i], ps[j]):
                    return False
    return True


def grafo_prec(inst):
    g = lugares_pares(inst)
    suc = defaultdict(set)
    for u, ps in g.items():
        for v, qs in g.items():
            if u != v and any(antes(p, q) for p in ps for q in qs):
                suc[u].add(v)
    return g, suc


def tp2(inst):
    g, suc = grafo_prec(inst)
    return topologico(list(g.keys()), suc, None) is not None


def topologico(nodos, suc, rng):
    indeg = {u: 0 for u in nodos}
    for u in nodos:
        for v in suc.get(u, ()):
            indeg[v] += 1
    disp = [u for u in nodos if indeg[u] == 0]
    out = []
    while disp:
        i = rng.randrange(len(disp)) if rng else 0
        u = disp.pop(i)
        out.append(u)
        for v in suc.get(u, ()):
            indeg[v] -= 1
            if indeg[v] == 0:
                disp.append(v)
    return out if len(out) == len(nodos) else None


def omega_tp(inst, rng):
    """Orden topologico al azar de ≺, con los libres en posiciones al azar."""
    g, suc = grafo_prec(inst)
    orden = topologico(list(g.keys()), suc, rng)
    if orden is None:
        return None
    for u in range(inst['P'], inst['n']):
        orden.insert(rng.randrange(len(orden) + 1), u)
    return orden


# ---------------- Lema de bordes ----------------

def bordes_criterio(inst, omega):
    """Criterio del Lema de bordes (5.2): True si la pila es anidada segun el lema.
    Para cada s, clase X con exceso e>0 y cada borde q' se mira el caso izquierda y derecha."""
    k, a, w = inst['k'], inst['a'], inst['w']
    n = len(omega)
    for s in range(1, k):
        d = a[s + 1]
        f1 = fichas(inst, s)
        f2 = fichas(inst, s + 1) if s + 1 < k else {}
        # f_s(q_j), f_{s+1}(q_j) para el borde j (antes del lugar omega[j]); j=0..n
        fs = [0] * (n + 1)
        fs2 = [0] * (n + 1)
        for j, u in enumerate(omega):
            fs[j + 1] = fs[j] + w[u] + f1.get(u, 0)
            fs2[j + 1] = fs2[j] + w[u] + f2.get(u, 0)
        for j, u in enumerate(omega):
            aX = w[u] + f1.get(u, 0)
            e = aX - d
            if e <= 0:
                continue
            for jq in range(n + 1):
                D = fs[jq] - fs2[jq]  # B_s - B_{s+1} = f_s - f_{s+1}
                if jq <= j:
                    m = fs[j] - fs[jq]
                    if m < -D < m + e:
                        return False
                else:
                    m = fs[jq] - fs[j + 1]
                    if m < D - d < m + e:
                        return False
    return True


# ---------------- generadores ----------------

def grupos_azar(k, rng, p_fusion, p_host):
    pares = [(s, t) for s in range(1, k + 1) for t in range(s + 1, k + 1)]
    rng.shuffle(pares)
    grupos = []
    for p in pares:
        if grupos and rng.random() < p_fusion:
            cand = [g for g in grupos
                    if all(p[0] not in q and p[1] not in q for q in g)]
            if cand:
                rng.choice(cand).append(p)
                continue
        grupos.append([p])
    pesos_host = []
    for g in grupos:
        host = len(g) > 1 or rng.random() < p_host
        pesos_host.append(host)
    return grupos, pesos_host
