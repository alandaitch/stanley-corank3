"""Segundo metodo para la pila virtual con espesores (PVE), sin programacion entera.

Recorre composiciones piso por piso con las ventanas del Lema 4 de RESULTADO.md
(cada corte nuevo l' necesita un corte anterior l con l' <= l <= l' + tau_nuevo)
y poda con el numerador: cada parte w en un piso de espesor tau aporta
-y^(n-tau-w) + y^(n-w); cada piso aporta (e-1)(y^(n-tau) - y^n) y 1 - y^C en total.
Al final compara el numerador hasta grado n-3 con el de la geometria.
"""
from functools import lru_cache


def numerador_objetivo(h):
    """Coeficientes de (1-y)^3 H(y) en grados 0..d."""
    d = len(h) - 1
    num = list(h) + [0, 0, 0]
    for _ in range(3):
        num = [num[0]] + [num[i] - num[i - 1] for i in range(1, len(num))]
    return num[:d + 1]


def buscar_directo(h, taus):
    d = len(h) - 1
    n = d + 3
    obj = numerador_objetivo(h)
    C = sum(taus)
    k = len(taus)
    cs = []
    c = 0
    for t in taus:
        c += t
        cs.append(c)
    # aporte fijo: 1 - y^C, y por piso (e-1)(y^(n-tau) - y^n) depende de e.
    base = [0] * (d + 1)
    base[0] += 1
    if C <= d:
        base[C] -= 1
    # resto requerido por las partes y los e de cada piso
    falta0 = tuple(obj[i] - base[i] for i in range(d + 1))

    def aporte(comp, tau):
        v = [0] * (d + 1)
        for w in comp:
            if n - tau - w <= d:
                v[n - tau - w] -= 1
            if n - w <= d:
                v[n - w] += 1
        e = len(comp)
        if n - tau <= d:
            v[n - tau] += e - 1
        return v

    def comps(W, prev, tau):
        # composiciones de W con >= 2 partes, cortes en ventanas
        out = []
        cur = []

        def rec(s):
            for w in range(1, W - s + 1):
                s2 = s + w
                if s2 == W:
                    if cur:
                        out.append(tuple(cur + [w]))
                    continue
                if prev is not None and not any(s2 <= l <= s2 + tau for l in prev):
                    continue
                cur.append(w)
                rec(s2)
                cur.pop()
        rec(0)
        return out

    @lru_cache(maxsize=None)
    def dfs(s, prev, falta):
        if s == k:
            return () if all(x == 0 for x in falta) else None
        tau = taus[s]
        W = n - cs[s]
        for comp in comps(W, prev, tau):
            v = aporte(comp, tau)
            nf = tuple(falta[i] - v[i] for i in range(d + 1))
            cuts = []
            acc = 0
            for w in comp[:-1]:
                acc += w
                cuts.append(acc)
            r = dfs(s + 1, tuple(cuts), nf)
            if r is not None:
                return (comp,) + r
        return None

    return dfs(0, None, falta0)


def ideal_pve(n, taus, comps):
    pts = set()
    c = 0
    for t, comp in zip(taus, comps):
        W = sum(comp)
        assert W == n - c - t
        acc = 0
        for w in comp[:-1]:
            acc += w
            for z in range(c, c + t):
                for u in range(W - acc):
                    for v in range(acc):
                        pts.add((u, v, z))
        c += t
    return pts


def particiones(W, maxp=None):
    """Particiones de W con al menos dos partes (tuplas no crecientes)."""
    if maxp is None:
        maxp = W - 1
    out = []

    def rec(r, mx, cur):
        if r == 0:
            if len(cur) >= 2:
                out.append(tuple(cur))
            return
        for p in range(min(r, mx), 0, -1):
            cur.append(p)
            rec(r - p, p, cur)
            cur.pop()
    rec(W, maxp, [])
    return out


def buscar_directo2(h, taus, limite_multis=200000, partes=None):
    """Fase 1: multiconjuntos de partes por piso con el numerador exacto.
    Fase 2: ordenes de las partes con ventanas anidadas.
    Devuelve (composiciones) o None. Exhaustivo si partes es None;
    con partes (lista de multiconjuntos candidatos por piso) busca solo entre ellos."""
    d = len(h) - 1
    n = d + 3
    obj = numerador_objetivo(h)
    k = len(taus)
    cs = []
    c = 0
    for t in taus:
        c += t
        cs.append(c)
    C = cs[-1]
    falta = [obj[i] for i in range(d + 1)]
    falta[0] -= 1
    if C <= d:
        falta[C] += 1

    def aporte(part, tau):
        v = [0] * (d + 1)
        for w in part:
            if n - tau - w <= d:
                v[n - tau - w] -= 1
            if n - w <= d:
                v[n - w] += 1
        if n - tau <= d:
            v[n - tau] += len(part) - 1
        return v

    parts = partes if partes is not None else [particiones(n - cs[s]) for s in range(k)]
    aps = [[aporte(p, taus[s]) for p in parts[s]] for s in range(k)]
    sols = []

    def rec(s, f, elegido):
        if len(sols) >= limite_multis:
            return
        if s == k:
            if all(x == 0 for x in f):
                sols.append(list(elegido))
            return
        # despues del piso s, los exponentes <= c_s ya son finales
        for p, v in zip(parts[s], aps[s]):
            nf = [f[i] - v[i] for i in range(d + 1)]
            if any(nf[i] for i in range(0, min(cs[s], d) + 1)):
                continue
            elegido.append(p)
            rec(s + 1, nf, elegido)
            elegido.pop()

    rec(0, falta, [])

    def ordenar(multis):
        def comps(ws, prev, tau):
            cnt = {}
            for w in ws:
                cnt[w] = cnt.get(w, 0) + 1
            keys = sorted(cnt)
            m = len(ws)
            cur = []

            def r(sm):
                if len(cur) == m:
                    yield tuple(cur)
                    return
                for kk in keys:
                    if cnt[kk]:
                        s2 = sm + kk
                        if len(cur) < m - 1 and prev is not None and not any(
                                s2 <= l <= s2 + tau for l in prev):
                            continue
                        cnt[kk] -= 1
                        cur.append(kk)
                        yield from r(s2)
                        cur.pop()
                        cnt[kk] += 1
            yield from r(0)

        memo = {}

        def dfs(s, prev):
            if s == k:
                return ()
            key = (s, prev)
            if key in memo:
                return memo[key]
            res = None
            for comp in comps(multis[s], prev, taus[s]):
                cuts = []
                acc = 0
                for w in comp[:-1]:
                    acc += w
                    cuts.append(acc)
                r = dfs(s + 1, tuple(cuts))
                if r is not None:
                    res = (comp,) + r
                    break
            memo[key] = res
            return res
        return dfs(0, None)

    for ms in sols:
        r = ordenar(ms)
        if r is not None:
            return r, len(sols)
    return None, len(sols)
