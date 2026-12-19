"""Pila real (geometrica) anidada para todo peso de una region, por busqueda en profundidad (diseno R).

Pila real: orden de borrado de N - L_0 y un orden de clases en cada piso (RESULTADO.md raiz, seccion 2).
Anidamiento para todo peso a con a_h >= lo_h (h pesado) y peso 1 en el resto:
  cada corte (L', U') de un piso tiene un corte (L, U) del piso anterior con 0 <= a(L) - a(L') <= a_q
  para todo a de la region (q: punto borrado en el piso nuevo). Es el Lema 4 con formas lineales.
Si la busqueda halla la pila, el Teorema 1 de la raiz da la conjetura para todo a de la region.
Uso: funcion pila_real(G, H, lo) -> (L0, pisos) o None."""
import itertools
from tres import forma_masa, no_neg, resta

LIMITE_NODOS = 200000


def no_neg_region(f, region):
    """f(a) >= 0 en la region. region = ('caja', lo): a_h >= lo_h.
    region = ('cono', sigma): a_sigma0 >= a_sigma1 >= a_sigma2 >= 1 (sigma: indices de H)."""
    if region[0] == 'caja':
        return no_neg(f, region[1])
    s = region[1]
    c = [f[1 + i] for i in s]
    return c[0] >= 0 and c[0] + c[1] >= 0 and c[0] + c[1] + c[2] >= 0 and f[0] + sum(c) >= 0


def _forma(S, H):
    return forma_masa(S, H)


def ordenes_validos(clases, viejos, tau, H, lo, limite=2000):
    """Ordenes de clases cuyos prefijos (salvo el total) tienen testigo en viejos (formas de cortes del piso
    anterior). Devuelve una lista de ordenes (a lo sumo limite)."""
    out = []
    r = len(clases)
    formas = [_forma(c, H) for c in clases]

    region = lo if isinstance(lo, tuple) and lo and isinstance(lo[0], str) else ('caja', lo)

    def testigo(f):
        for l in viejos:
            d = resta(l, f)
            if no_neg_region(d, region) and no_neg_region(resta(tau, d), region):
                return True
        return False

    def dfs(orden, usado, pref):
        if len(out) >= limite:
            return
        if len(orden) == r - 1:
            ult = [i for i in range(r) if not usado[i]][0]
            out.append(orden + [ult])
            return
        for i in range(r):
            if usado[i]:
                continue
            f = formas[i] if pref is None else tuple(x + y for x, y in zip(pref, formas[i]))
            if not testigo(f):
                continue
            usado[i] = True
            dfs(orden + [i], usado, f)
            usado[i] = False

    dfs([], [False] * r, None)
    return [[clases[i] for i in o] for o in out]


def clases_desde(G, S, q):
    g = {}
    for p in S:
        if p != q:
            g.setdefault(G.recta(q, p), []).append(p)
    return [tuple(sorted(v)) for v in g.values()]


def cortes_formas(orden, H):
    out, acc = [], None
    for c in orden[:-1]:
        f = _forma(c, H)
        acc = f if acc is None else tuple(x + y for x, y in zip(acc, f))
        out.append(acc)
    return out


def pila_real(G, H, lo=(1, 1, 1), rectas=None, limite=LIMITE_NODOS, primeros=1, lim_ordenes=50):
    """Busca una pila real anidada para todo peso de la region. Devuelve (L0, pisos) con pisos = lista de
    (q, clases ordenadas), o None."""
    nodos = [0]
    malos = set()
    for L0 in (rectas or sorted(G.L, key=len, reverse=True)):
        if len(L0) == G.m:
            continue
        L0s = set(L0)

        def dfs(S, viejos, pisos):
            nodos[0] += 1
            if nodos[0] > limite:
                return None
            resto = [p for p in S if p not in L0s]
            if not resto:
                return pisos
            clave = (L0, frozenset(S), frozenset(viejos) if viejos is not None else None)
            if clave in malos:
                return None
            # pesados al final: primero unitarios (heuristica de orden de prueba)
            cand = sorted(resto, key=lambda p: (p in H, p))
            for q in cand:
                cl = clases_desde(G, S, q)
                if len(cl) < 2:
                    continue
                tau = _forma([q], H)
                if viejos is None:
                    base = sorted(cl, key=lambda c: (any(h in c for h in H), c))
                    ords = [base]
                    if primeros > 1:
                        for perm in itertools.islice(itertools.permutations(base), 1, primeros):
                            ords.append(list(perm))
                else:
                    ords = ordenes_validos(cl, viejos, tau, H, lo, limite=lim_ordenes)
                for o in ords:
                    r = dfs(S - {q}, cortes_formas(o, H), pisos + [(q, o)])
                    if r is not None:
                        return r
                    if nodos[0] > limite:
                        return None
            malos.add(clave)
            return None

        r = dfs(set(range(G.m)), None, [])
        if r is not None:
            return L0, r
        if nodos[0] > limite:
            return None
    return None


def capas_pila_real(pisos, a):
    return [([sum(a[p] for p in c) for c in cl], a[q]) for q, cl in pisos]
