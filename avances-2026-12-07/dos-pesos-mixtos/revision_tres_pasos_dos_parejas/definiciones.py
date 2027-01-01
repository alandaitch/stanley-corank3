# Uso: módulo común de la revisión. No lee nada del autor.
#   python3 -B definiciones.py      corre las autopruebas del módulo.
# Contiene las definiciones literales del §1 de TRES_PASOS_DOS_PAREJAS.md:
# orden de Gale, servir, transición, disposiciones y listas universales.
# Solo usa la biblioteca estándar.

from itertools import permutations, combinations


# ---------- orden de Gale y servidores, con conjuntos (forma literal) ----------

def gale(X, Y):
    """X ⪯ Y: para todo umbral t, X tiene a lo sumo tantas letras >= t como Y."""
    X = set(X)
    Y = set(Y)
    tope = max(X | Y, default=0) + 1
    for t in range(0, tope + 1):
        if len([x for x in X if x >= t]) > len([y for y in Y if y >= t]):
            return False
    return True


def sirve(V, P, g):
    """El prefijo nuevo V sirve al prefijo viejo P; g es la letra nueva."""
    V = frozenset(V)
    P = frozenset(P)
    if len(V) == len(P) and gale(P, V):
        return True
    if len(V) == len(P) + 1 and gale(V, P | {g}):
        return True
    return False


def prefijos(disp):
    """Prefijos de una disposición (lista de bloques), del vacío al total."""
    out = [frozenset()]
    acc = set()
    for b in disp:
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


def servidores(P, E, g):
    """Lista de prefijos de E que sirven a P."""
    return [V for V in prefijos(E) if sirve(V, P, g)]


# ---------- las mismas definiciones con máscaras de bits (forma rápida) ----------

def bits(x):
    return bin(x).count("1")


def gale_b(X, Y, tope=20):
    for t in range(0, tope + 1):
        if bits(X >> t) > bits(Y >> t):
            return False
    return True


def sirve_b(V, P, g):
    nv = bits(V)
    np_ = bits(P)
    if nv == np_ and gale_b(P, V):
        return True
    if nv == np_ + 1 and gale_b(V, P | (1 << g)):
        return True
    return False


def mascara(S):
    m = 0
    for x in S:
        m |= 1 << x
    return m


def prefijos_b(disp):
    out = [0]
    acc = 0
    for b in disp:
        for x in b:
            acc |= 1 << x
        out.append(acc)
    return out


def transicion_b(D, E, g):
    pe = prefijos_b(E)
    for P in prefijos_b(D):
        ok = False
        for V in pe:
            if sirve_b(V, P, g):
                ok = True
                break
        if not ok:
            return False
    return True


def transicion_r(D, E, g):
    """La misma transición, más rápida: solo mira los prefijos de E con |P| o |P|+1 letras.
    Es válida porque un servidor de P tiene |P| o |P|+1 letras, y los prefijos de E
    tienen tamaños distintos."""
    por_tam = {}
    for V in prefijos_b(E):
        por_tam[bits(V)] = V
    gb = 1 << g
    tope = g + 1
    for P in prefijos_b(D):
        n = bits(P)
        V = por_tam.get(n)
        if V is not None and gale_b(P, V, tope):
            continue
        V = por_tam.get(n + 1)
        if V is not None and gale_b(V, P | gb, tope):
            continue
        return False
    return True


# ---------- palabras, emparejamientos y disposiciones ----------

def emparejamientos(n, kmin=0, kmax=99):
    """Emparejamientos parciales de 0..n-1 con kmin..kmax parejas.
    Cada uno es una tupla ordenada de parejas (x, y) con x < y."""
    out = []

    def rec(libres, actual):
        if kmin <= len(actual) <= kmax:
            out.append(tuple(actual))
        if len(actual) == kmax:
            return
        # la pareja siguiente empieza en una letra mayor que el inicio de la última
        ini = actual[-1][0] if actual else -1
        for i, x in enumerate(libres):
            if x <= ini:
                continue
            for y in libres[i + 1:]:
                resto = [w for w in libres if w != x and w != y]
                rec(resto, actual + [(x, y)])

    rec(list(range(n)), [])
    return sorted(set(out))


def bloques(n, parejas):
    """Bloques de la palabra de letras 0..n-1 con esas parejas."""
    en = set()
    for p in parejas:
        en |= set(p)
    return [tuple(p) for p in parejas] + [(x,) for x in range(n) if x not in en]


def disposiciones(n, parejas):
    return [list(p) for p in permutations(bloques(n, parejas))]


def es_disposicion(disp, n, parejas):
    """disp es un orden total de los bloques de la palabra (n, parejas)."""
    a = sorted(tuple(sorted(b)) for b in disp)
    b = sorted(tuple(sorted(b)) for b in bloques(n, parejas))
    return a == b


def lista_universal(c, j):
    """U_j: letras 0..c-4 en orden creciente, con la letra c-3 en el lugar j."""
    l = list(range(c - 3))
    l.insert(j, c - 3)
    return [(x,) for x in l]


def cubiertas(parejas):
    s = set()
    for p in parejas:
        s |= set(p)
    return s


def genericas(c, p1, p2):
    """Letras z <= c-4 sueltas en W_{c-1} y en W_c."""
    cub = cubiertas(p1) | cubiertas(p2)
    return [z for z in range(0, c - 3) if z not in cub]


def irreducible(c, p1, p2):
    return not genericas(c, p1, p2)


def compatible(c, p1, p2):
    """Las ternas {x,y,c-1} de W_{c-1} y {x,y,c} de W_c comparten a lo sumo un punto."""
    for (a, b) in p1:
        t1 = {a, b, c - 1}
        for (x, y) in p2:
            if len(t1 & {x, y, c}) > 1:
                return False
    return True


# ---------- búsqueda de un paso, con poda (usa la forma con bits) ----------

def continuaciones(D, n_nueva, parejas_nueva, una=True):
    """Disposiciones E de la palabra nueva (n_nueva letras) con D -> E.
    La letra nueva es g = n_nueva - 1. Con una=True devuelve la primera o None."""
    g = n_nueva - 1
    bl = bloques(n_nueva, parejas_nueva)
    mb = [mascara(b) for b in bl]
    pd = prefijos_b(D)
    por_tam = {bits(p): p for p in pd}
    res = []

    def rec(usados, V, orden, ultimo_tam_servido):
        # invariante: todo prefijo de D con tamaño < |V| ya tiene servidor
        e = bits(V)
        if len(orden) == len(bl):
            res.append([bl[i] for i in orden])
            return True
        for i in range(len(bl)):
            if usados >> i & 1:
                continue
            V2 = V | mb[i]
            e2 = bits(V2)
            ok = True
            # prefijos de D de tamaño e .. e2-1 deben quedar servidos ahora
            for s in range(e, e2):
                if s in por_tam:
                    P = por_tam[s]
                    if not (sirve_b(V, P, g) or sirve_b(V2, P, g)):
                        ok = False
                        break
            if not ok:
                continue
            if rec(usados | 1 << i, V2, orden + [i], 0) and una:
                return True
        return False

    rec(0, 0, [], 0)
    if una:
        return res[0] if res else None
    return res


def iter_continuaciones(D, n_nueva, parejas_nueva):
    """Generador de las disposiciones E de la palabra nueva con D -> E. Misma poda que arriba."""
    g = n_nueva - 1
    bl = bloques(n_nueva, parejas_nueva)
    mb = [mascara(b) for b in bl]
    por_tam = {bits(p): p for p in prefijos_b(D)}

    def rec(usados, V, orden):
        e = bits(V)
        if len(orden) == len(bl):
            yield [bl[i] for i in orden]
            return
        for i in range(len(bl)):
            if usados >> i & 1:
                continue
            V2 = V | mb[i]
            e2 = bits(V2)
            ok = True
            for s_ in range(e, e2):
                if s_ in por_tam:
                    P = por_tam[s_]
                    if not (sirve_b(V, P, g) or sirve_b(V2, P, g)):
                        ok = False
                        break
            if ok:
                yield from rec(usados | 1 << i, V2, orden + [i])

    yield from rec(0, 0, [])


def viva(D, n_nueva, parejas_nueva):
    return continuaciones(D, n_nueva, parejas_nueva, una=True) is not None


# ---------- autopruebas ----------

def _autoprueba():
    import random
    rnd = random.Random(12345)
    # 1. gale con conjuntos contra gale con bits, exhaustivo en 7 letras
    n = 7
    cuenta = 0
    for X in range(1 << n):
        sx = [i for i in range(n) if X >> i & 1]
        for Y in range(1 << n):
            sy = [i for i in range(n) if Y >> i & 1]
            assert gale(sx, sy) == gale_b(X, Y)
            cuenta += 1
    print("gale conjuntos = gale bits en", cuenta, "pares de subconjuntos de 7 letras")
    # 2. con igual cantidad de letras, gale es la comparación letra a letra
    for X in range(1 << n):
        sx = sorted(i for i in range(n) if X >> i & 1)
        for Y in range(1 << n):
            sy = sorted(i for i in range(n) if Y >> i & 1)
            if len(sx) == len(sy):
                assert gale(sx, sy) == all(a <= b for a, b in zip(sx, sy))
    print("con igual tamaño, gale = comparación ordenada letra a letra")
    # 3. sirve con conjuntos contra sirve con bits, al azar
    for _ in range(20000):
        m = rnd.randint(1, 10)
        P = [x for x in range(m) if rnd.random() < 0.5]
        V = [x for x in range(m + 1) if rnd.random() < 0.5]
        assert sirve(V, P, m) == sirve_b(mascara(V), mascara(P), m)
    print("sirve conjuntos = sirve bits en 20000 pares al azar")
    # 4. cuentas de emparejamientos
    for nn, esperado in [(2, 2), (3, 4), (4, 10), (5, 26), (6, 76), (7, 232), (8, 764)]:
        assert len(emparejamientos(nn)) == esperado, (nn, len(emparejamientos(nn)))
    print("cuentas de emparejamientos parciales: 2, 4, 10, 26, 76, 232, 764")
    # 5. la búsqueda con poda contra la fuerza bruta de un paso
    total = 0
    for m in range(1, 5):
        for mu in emparejamientos(m):
            for nu in emparejamientos(m + 1):
                for D in disposiciones(m, mu):
                    bruta = any(transicion(D, E, m) for E in disposiciones(m + 1, nu))
                    assert bruta == viva(D, m + 1, nu)
                    E = continuaciones(D, m + 1, nu)
                    if E is not None:
                        assert transicion(D, E, m)
                    todas = continuaciones(D, m + 1, nu, una=False)
                    lit = [E2 for E2 in disposiciones(m + 1, nu) if transicion(D, E2, m)]
                    assert sorted(map(tuple, todas)) == sorted(map(tuple, lit))
                    total += 1
                    assert sorted(map(tuple, iter_continuaciones(D, m + 1, nu))) == sorted(map(tuple, lit))
    print("búsqueda con poda = fuerza bruta en", total, "pares (disposición, palabra nueva), hasta 4 letras viejas")
    # 5b. la transición rápida contra la literal
    cuenta = 0
    for m in range(1, 5):
        for mu in emparejamientos(m):
            for nu in emparejamientos(m + 1):
                for D in disposiciones(m, mu):
                    for E in disposiciones(m + 1, nu):
                        assert transicion(D, E, m) == transicion_b(D, E, m) == transicion_r(D, E, m)
                        cuenta += 1
    for _ in range(3000):
        m = rnd.randint(5, 9)
        mu = rnd.choice(emparejamientos(m))
        nu = rnd.choice(emparejamientos(m + 1))
        D = bloques(m, mu)
        E = bloques(m + 1, nu)
        rnd.shuffle(D)
        if rnd.random() < 0.7:
            E = continuaciones(D, m + 1, nu) or E
        else:
            rnd.shuffle(E)
        assert transicion(D, E, m) == transicion_b(D, E, m) == transicion_r(D, E, m)
        cuenta += 1
    print("transición literal = transición con bits = transición rápida en", cuenta, "pares")
    # 6. ejemplos de la nota
    assert lista_universal(6, 0) == [(3,), (0,), (1,), (2,)]
    assert lista_universal(6, 1) == [(0,), (3,), (1,), (2,)]
    print("autopruebas: sin fallas")


if __name__ == "__main__":
    _autoprueba()
