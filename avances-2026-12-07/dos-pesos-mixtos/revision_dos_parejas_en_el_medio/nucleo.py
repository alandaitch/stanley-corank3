# nucleo.py
# Definiciones literales del revisor. Escritas desde el texto de las notas.
# No usa codigo del autor de la nota revisada.
#
# Una disposicion es una lista de bloques. Un bloque es una tupla de letras.
# Una palabra es un par (m, parejas): letras 0..m-1 y lista de parejas.

from itertools import permutations


def gale(X, Y):
    """X <= Y: para todo umbral, X tiene a lo sumo tantas letras sobre el umbral como Y."""
    umbrales = set(X) | set(Y)
    for t in umbrales:
        if sum(1 for a in X if a >= t) > sum(1 for b in Y if b >= t):
            return False
    return len(X) <= len(Y)


def sirve(V, P, g):
    """V sirve a P con letra nueva g."""
    if len(V) == len(P) and gale(P, V):
        return True
    if len(V) == len(P) + 1 and gale(V, set(P) | {g}):
        return True
    return False


def prefijos(D):
    """Prefijos de una disposicion, con el vacio y el total."""
    out = [frozenset()]
    acc = set()
    for b in D:
        acc |= set(b)
        out.append(frozenset(acc))
    return out


def transicion(D, E, g):
    """D -> E: cada prefijo de D tiene un servidor entre los prefijos de E."""
    pe = prefijos(E)
    for P in prefijos(D):
        if not any(sirve(V, P, g) for V in pe):
            return False
    return True


def bloques(m, parejas):
    """Bloques de la palabra: parejas y letras sueltas."""
    en = set()
    for a, b in parejas:
        en.add(a)
        en.add(b)
    bl = [tuple(sorted(p)) for p in parejas]
    bl += [(z,) for z in range(m) if z not in en]
    return bl


def disposiciones(m, parejas):
    """Todas las disposiciones de la palabra."""
    for perm in permutations(bloques(m, parejas)):
        yield list(perm)


def continuaciones_literal(D, m_nueva, parejas_nuevas):
    """Todas las continuaciones de D, por fuerza bruta. La letra nueva es m_nueva-1."""
    g = m_nueva - 1
    return [E for E in disposiciones(m_nueva, parejas_nuevas) if transicion(D, E, g)]


def viva_literal(D, m_nueva, parejas_nuevas):
    g = m_nueva - 1
    for E in disposiciones(m_nueva, parejas_nuevas):
        if transicion(D, E, g):
            return True
    return False


def emparejamientos(letras, kmin=0, kmax=99):
    """Emparejamientos parciales de una lista de letras, con kmin a kmax parejas."""
    letras = list(letras)

    def rec(i, usado, cur):
        while i < len(letras) and letras[i] in usado:
            i += 1
        if i == len(letras):
            if len(cur) >= kmin:
                yield list(cur)
            return
        a = letras[i]
        yield from rec(i + 1, usado | {a}, cur)
        if len(cur) < kmax:
            for j in range(i + 1, len(letras)):
                b = letras[j]
                if b in usado:
                    continue
                cur.append((a, b))
                yield from rec(i + 1, usado | {a, b}, cur)
                cur.pop()

    yield from rec(0, frozenset(), [])


# ---------- busqueda rapida con mascaras (segunda escritura, en Python) ----------

def _mask(letras):
    r = 0
    for z in letras:
        r |= 1 << z
    return r


def gale_m(X, Y):
    x = X
    while x:
        t = (x & -x).bit_length() - 1
        if bin(X >> t).count("1") > bin(Y >> t).count("1"):
            return False
        x &= x - 1
    return True


def _paso(pref, V, V2, g):
    s = bin(V).count("1")
    s2 = bin(V2).count("1")
    P = pref.get(s)
    if P is not None:
        ok = gale_m(P, V)
        if not ok and s2 == s + 1:
            ok = gale_m(V2, P | (1 << g))
        if not ok:
            return False
    if s2 == s + 2:
        P1 = pref.get(s + 1)
        if P1 is not None and not gale_m(V2, P1 | (1 << g)):
            return False
    return True


def continuaciones(D, m_nueva, parejas_nuevas, solo_una=False):
    """Continuaciones de D por busqueda con poda. Devuelve listas de bloques."""
    g = m_nueva - 1
    pref = {}
    acc = 0
    pref[0] = 0
    for b in D:
        acc |= _mask(b)
        pref[bin(acc).count("1")] = acc
    bl = bloques(m_nueva, parejas_nuevas)
    bm = [_mask(b) for b in bl]
    nb = len(bl)
    total = (1 << nb) - 1
    memo = {}

    def fin(S, V):
        if S == total:
            return True
        r = memo.get(S)
        if r is not None:
            return r
        r = False
        for i in range(nb):
            if S >> i & 1:
                continue
            V2 = V | bm[i]
            if _paso(pref, V, V2, g) and fin(S | (1 << i), V2):
                r = True
                break
        memo[S] = r
        return r

    out = []

    def rec(S, V, cur):
        if S == total:
            out.append(list(cur))
            return solo_una
        for i in range(nb):
            if S >> i & 1:
                continue
            V2 = V | bm[i]
            if not _paso(pref, V, V2, g):
                continue
            if not fin(S | (1 << i), V2):
                continue
            cur.append(bl[i])
            if rec(S | (1 << i), V2, cur):
                return True
            cur.pop()
        return False

    if fin(0, 0):
        rec(0, 0, [])
    return out


def viva(D, m_nueva, parejas_nuevas):
    return len(continuaciones(D, m_nueva, parejas_nuevas, solo_una=True)) > 0


def texto(D):
    return " ".join("[%s]" % " ".join(map(str, b)) if len(b) == 2 else str(b[0]) for b in D)


def leer(s):
    """Lee una disposicion escrita como '[0 4] 2 3 [1 5]'."""
    out = []
    i = 0
    s = s.strip()
    while i < len(s):
        if s[i] == " ":
            i += 1
        elif s[i] == "[":
            j = s.index("]", i)
            out.append(tuple(sorted(int(t) for t in s[i + 1:j].split())))
            i = j + 1
        else:
            j = i
            while j < len(s) and s[j] not in " [":
                j += 1
            out.append((int(s[i:j]),))
            i = j
    return out
