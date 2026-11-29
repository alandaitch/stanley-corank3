# Base común: D' con traza, pisos con reglas de orden, colas y geometrías de prueba.
# Rutas relativas a esta carpeta. No depende de otros módulos de avances.
import bisect, itertools, pickle, random, os

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "..")


def lineas(m, trip):
    """Completa las rectas de dos puntos de un espacio lineal dado por sus rectas largas."""
    L = [frozenset(x) for x in trip]
    cub = set()
    for x in L:
        for a, b in itertools.combinations(sorted(x), 2):
            cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub:
            L.append(frozenset((a, b)))
    return L


def catalogo(mmin, mmax):
    """Itera (m, rectas) sobre el catálogo de espacios lineales no colineales."""
    cat = pickle.load(open(os.path.join(RAIZ, "catalog3_10.pkl"), "rb"))
    for m in range(mmin, mmax + 1):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(y) == m for y in L):
                continue
            yield m, L


_PG = {}


def pg_lines(q):
    """Puntos y rectas de PG(2,q), q primo."""
    if q in _PG:
        return _PG[q]
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for u in pts:
        lines.append([idx[p] for p in pts if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0])
    _PG[q] = (pts, lines)
    return _PG[q]


def subespacio(q, sub):
    """Espacio lineal inducido por un subconjunto de puntos de PG(2,q). Devuelve (m, rectas) o None."""
    pts, lines = pg_lines(q)
    S = set(sub)
    idx = {p: i for i, p in enumerate(sub)}
    L = []
    for ln in lines:
        M = [idx[p] for p in ln if p in S]
        if len(M) >= 2:
            L.append(frozenset(M))
    if any(len(y) == len(sub) for y in L):
        return None
    return len(sub), L


# "literal": D' del informe. "recorte": variante del autor (quita niveles altos con necesidad cero).
# Se elige con la variable de entorno VARIANTE.
VARIANTE = os.environ.get("VARIANTE", "literal")


def dprima(n, K, sec, traza=None, variante=None):
    """D' del informe, sección 2. sec: tamaños de rectas secundarias (las menores que 3 no influyen).
    Devuelve la lista de cadenas o None. Si traza es una lista, agrega un dict por ronda.
    variante "recorte": antes de cada ronda baja p mientras el nivel p tiene necesidad cero."""
    if variante is None:
        variante = VARIANTE
    k = n - K
    ms = [m - 1 for m in sec if m >= 3]
    if not ms:
        return []
    J = max(ms) - 1
    if J > min(K - 2, k - 1):
        return None
    need = [0] + [sum(max(0, m - i) for m in ms) for i in range(1, J + 1)]
    free = sorted([k]*K + list(range(1, k)))
    chains = []
    p = J
    while p >= 1:
        if all(need[i] == 0 for i in range(1, p + 1)):
            break
        if variante == "recorte":
            while need[p] == 0:
                p -= 1
        if len(free) < p + 1:
            return None
        f = free[::-1]
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and need[q + 1] >= u[q + 1]:
            q += 1
        chain = []
        info = {"p": p, "fp": fp, "u": u[:], "q": q, "f": f[:p + 1], "libres": len(free), "reg": [], "sal": []}
        if q > 0:
            for i in range(1, q + 1):
                need[i] -= u[i]
                chain.append(u[i])
            info["reg"] = [(i, u[i], f[i]) for i in range(0, q + 1)]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            if need[i] > 0:
                lab = need[i]
                need[i] = 0
                if chain and not chain[-1] > lab and not (chain[-1] == lab == k):
                    return None
                chain.append(lab)
                for _ in range(2 if i == 1 else 1):
                    j = bisect.bisect_left(free, lab)
                    if j == len(free):
                        return None
                    info["sal"].append((i, lab, free[j]))
                    free.pop(j)
        info["cadena"] = chain[:]
        if traza is not None:
            traza.append(info)
        if chain:
            chains.append(chain)
        p = q
    if any(need[1:]):
        return None
    if traza is not None:
        traza.append({"final_libres": free[:]})
    return chains


def pisos(n, K, chains, orden=False, quitar="medio"):
    """Sección 4 del informe con las reglas de orden. Devuelve lista de (composición, r, U) por piso.
    orden=True: ladrillos por primera etiqueta decreciente (estable).
    quitar="medio": en paso sin perdedores quita la primera unidad del medio; si no hay, la última de la cola."""
    k = n - K
    idx = list(range(len(chains)))
    if orden:
        idx.sort(key=lambda i: -chains[i][0])
    comp = [['b', i, 1 + len(chains[i])] for i in idx]
    resto = (n - 1) - sum(c[2] for c in comp)
    if resto < 0:
        return None
    comp += [['u', None, 1] for _ in range(resto)]

    def cola(c):
        r = 0
        for y in reversed(c):
            if y[0] == 'u':
                r += 1
            else:
                break
        return r
    out = [([y[2] for y in comp], cola(comp), sum(1 for y in comp if y[0] == 'u'))]
    for s in range(1, k):
        perd = [i for i, c in enumerate(comp) if c[0] == 'b' and s in chains[c[1]]]
        if perd:
            ult = perd[-1]
            nuevo = []
            ps = set(perd)
            for i, c in enumerate(comp):
                if i in ps:
                    t = c[2] - 1
                    nuevo.append(['u', None, 1] if t == 1 else ['b', c[1], t])
                    if i != ult:
                        nuevo.append(['u', None, 1])
                else:
                    nuevo.append(c)
        else:
            r = cola(comp)
            medio = [i for i, c in enumerate(comp[:len(comp) - r]) if c[0] == 'u']
            j = medio[0] if (medio and quitar == "medio") else len(comp) - 1
            if comp[j][0] != 'u':
                return None
            nuevo = comp[:j] + comp[j + 1:]
        comp = nuevo
        if sum(y[2] for y in comp) != n - 1 - s or len(comp) < 2:
            return None
        out.append(([y[2] for y in comp], cola(comp), sum(1 for y in comp if y[0] == 'u')))
    return out


def datos(m, L, L0):
    """Parámetros de un espacio con recta principal L0."""
    K = len(L0)
    x = m - K
    sec = [len(y) for y in L if y != L0 and len(y) >= 3]
    b = len(L) - 1
    bext = sum(1 for y in L if not (y & L0))
    return K, x, sec, b, bext


def objetivo(x, u0, bext):
    B = sum(min(u0, i) for i in range(x))
    C = u0 * (x // 2)
    return min(B, C, bext), B, C


def azar(rng, qs=(5, 7), nmin=8, nmax=30):
    q = rng.choice(qs)
    P, lines = pg_lines(q)
    sub = rng.sample(range(len(P)), rng.randint(nmin, min(len(P), nmax)))
    return q, sub, subespacio(q, sub)
