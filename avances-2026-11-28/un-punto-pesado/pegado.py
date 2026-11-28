"""Pegado (15) con permutacion de ejes y busqueda exacta del orden de rayos."""
import itertools
from functools import lru_cache
from teoA import escalera

INF = 10 ** 9


def seccion(G, perm):
    """perm = (i, j, t): coordenadas (v_i, v_j) de los v con v_t = 0."""
    i, j, t = perm
    return {(v[i], v[j]) for v in G if v[t] == 0}


def intervalos(S, W):
    """Cada (x,y) de S exige un corte de los rayos en [y+1, W-x-1]."""
    out = {}
    for (x, y) in S:
        lo, hi = y + 1, W - x - 1
        if lo > hi:
            return None
        out[lo] = min(out.get(lo, INF), hi)
    return out


def orden_compatible(tams, W, req):
    """Busca un orden de los tamanios tams (suma W) cuyos cortes internos
    tocan todo intervalo [lo,hi] de req. Devuelve el orden o None."""
    need = [INF] * (W + 2)
    for c in range(W, -1, -1):
        need[c] = min(need[c + 1], req.get(c, INF))
    dist = sorted(set(tams), reverse=True)
    cnt = [tams.count(g) for g in dist]

    @lru_cache(maxsize=None)
    def busca(usados):
        c = sum(u * g for u, g in zip(usados, dist))
        if c == W:
            return ()
        for t, g in enumerate(dist):
            if usados[t] < cnt[t] and c + g <= need[c + 1]:
                nu = list(usados)
                nu[t] += 1
                r = busca(tuple(nu))
                if r is not None:
                    return (g,) + r
        return None

    r = busca(tuple([0] * len(dist)))
    busca.cache_clear()
    return list(r) if r is not None else None


PERMS = [(0, 1, 2), (1, 0, 2), (0, 2, 1), (2, 0, 1), (1, 2, 0), (2, 1, 0)]


def buscar_pegado(G, W, rayos_tam):
    for perm in PERMS:
        req = intervalos(seccion(G, perm), W)
        if req is None:
            continue
        o = orden_compatible(list(rayos_tam), W, req)
        if o is not None:
            return perm, o
    return None


def construir_N(G, W, perm, orden, a):
    i, j, t = perm
    E = escalera(orden)
    I = {(x, y, z) for (x, y) in E for z in range(a)}
    for v in G:
        I.add((v[i], v[j], v[t] + a))
    return I


def requisitos_rapidos(W, P):
    """Intervalos exigidos por cada una de las seis secciones, calculados
    desde las composiciones de los pisos P (sin construir Gamma_Q).
    Coincide con intervalos(seccion(G, perm), W) restringido a maximales."""
    from teoA import cortes
    out = {}
    c1 = cortes(P[0])
    out[(0, 1, 2)] = [(l, l + 1) for l in c1]
    out[(1, 0, 2)] = [(W - l - 1, W - l) for l in c1]
    mx = [max(cortes(c)) for c in P]
    mn = [min(cortes(c)) for c in P]
    out[(1, 2, 0)] = [(s, W - mx[s - 1]) for s in range(1, len(P) + 1)]
    out[(2, 1, 0)] = [(mx[s - 1], W - s) for s in range(1, len(P) + 1)]
    out[(0, 2, 1)] = [(s, s + mn[s - 1]) for s in range(1, len(P) + 1)]
    out[(2, 0, 1)] = [(W - s - mn[s - 1], W - s) for s in range(1, len(P) + 1)]
    res = {}
    for perm, lst in out.items():
        d = {}
        for lo, hi in lst:
            d[lo] = min(d.get(lo, INF), hi)
        res[perm] = d
    return res


def buscar_rapido(W, P, tams):
    for perm, req in requisitos_rapidos(W, P).items():
        o = orden_compatible(list(tams), W, req)
        if o is not None:
            return perm, o
    return None
