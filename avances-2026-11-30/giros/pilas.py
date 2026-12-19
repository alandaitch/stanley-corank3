"""Pilas, anidamiento exacto (Lema 4) y giros locales.

Convenciones.
- Un conjunto de puntos es una mascara de bits.
- Una etapa es (j, pi): j es el punto borrado y pi la tupla ordenada de clases (mascaras).
- Un tipo de pila es una tupla de etapas. Los conjuntos Q_s salen de los borrados.
- Un peso es una lista de enteros. Un peso lexicografico (a, v) se codifica como
  a_p * B + v_p con B = sum |v_p| + 1. Toda comparacion del Lema 4 usa formas con
  coeficientes en {-1, 0, 1}; con ese B el orden entero coincide con el lexicografico.
"""
import itertools
import os
import pickle
import random
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))


def bits(mask):
    out = []
    i = 0
    while mask:
        if mask & 1:
            out.append(i)
        mask >>= 1
        i += 1
    return out


# ---------------------------------------------------------------- geometrias
class Geometria:
    def __init__(self, nombre, m, rectas):
        self.nombre = nombre
        self.m = m
        L = [tuple(sorted(H)) for H in rectas if len(H) >= 2]
        cub = set()
        for H in L:
            for u, v in itertools.combinations(H, 2):
                assert (u, v) not in cub, "dos rectas comparten un par"
                cub.add((u, v))
        for u in range(m):
            for v in range(u + 1, m):
                if (u, v) not in cub:
                    L.append((u, v))
        self.rectas = L
        self.rmask = [sum(1 << p for p in H) for H in L]
        self.recta_de = [[-1] * m for _ in range(m)]
        for idx, H in enumerate(L):
            for u in H:
                for v in H:
                    if u != v:
                        self.recta_de[u][v] = idx
        self.por = [[idx for idx, H in enumerate(L) if p in H] for p in range(m)]
        self.total = (1 << m) - 1
        self._col = {}
        self._cls = {}

    def colineal(self, Q):
        r = self._col.get(Q)
        if r is None:
            pts = bits(Q)
            if len(pts) <= 2:
                r = True
            else:
                r = (Q & ~self.rmask[self.recta_de[pts[0]][pts[1]]]) == 0
            self._col[Q] = r
        return r

    def recta_final(self, Q):
        """Indice de la recta que contiene al conjunto colineal Q (|Q| >= 2)."""
        pts = bits(Q)
        return self.recta_de[pts[0]][pts[1]]

    def clases(self, Q, j):
        """Clases en j dentro de Q (sin j), como tupla de mascaras en orden fijo."""
        key = (Q, j)
        r = self._cls.get(key)
        if r is None:
            r = tuple(c for c in (self.rmask[idx] & Q & ~(1 << j) for idx in self.por[j]) if c)
            self._cls[key] = r
        return r


def fano():
    return Geometria("Fano", 7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)])


def ag23():
    H = []
    for dx, dy in [(1, 0), (0, 1), (1, 1), (1, 2)]:
        vistos = set()
        for x0 in range(3):
            for y0 in range(3):
                R = tuple(sorted(((x0 + k * dx) % 3) * 3 + (y0 + k * dy) % 3 for k in range(3)))
                if R not in vistos:
                    vistos.add(R)
                    H.append(R)
    return Geometria("AG(2,3)", 9, H)


def pg23_puntos():
    return [x for x in itertools.product(range(3), repeat=3) if next((c for c in x if c), 0) == 1]


def pg23_menos(quitar=(0, 4, 7), nombre=None):
    """Restriccion de PG(2,3) (numeracion lexicografica del repositorio) sin los puntos dados.

    Por defecto quita el triangulo {0, 4, 7}: es el espacio de diez puntos de
    continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md (contraejemplo a la Conjetura B).
    """
    P = pg23_puntos()
    quedan = [i for i in range(13) if i not in quitar]
    idx = {p: k for k, p in enumerate(quedan)}
    rectas = set()
    for f in P:
        R = tuple(sorted(idx[i] for i in quedan if sum(h * k for h, k in zip(f, P[i])) % 3 == 0))
        if len(R) >= 2:
            rectas.add(R)
    nom = nombre or "PG(2,3)-%s" % (list(quitar),)
    return Geometria(nom, len(quedan), sorted(rectas))


def catalogo(m):
    c = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    return c[m]


# ---------------------------------------------------------------- pesos
def tabla(w):
    """W[mask] = suma de w sobre mask."""
    m = len(w)
    W = [0] * (1 << m)
    for mask in range(1, 1 << m):
        low = mask & -mask
        W[mask] = W[mask ^ low] + w[low.bit_length() - 1]
    return W


def peso_lex(A, V):
    B = sum(abs(x) for x in V) + 1
    return [A[p] * B + V[p] for p in range(len(A))]


def punto_segmento(a0, v, t):
    """Vector entero proporcional a a0 + t v (t Fraction)."""
    t = Fraction(t)
    return [t.denominator * a0[p] + t.numerator * v[p] for p in range(len(a0))]


# ---------------------------------------------------------------- tipos de pila
def conjuntos(G, T):
    Q = G.total
    out = [Q]
    for j, _ in T:
        Q &= ~(1 << j)
        out.append(Q)
    return out


def es_pila(G, T):
    """Chequeo estructural: clases correctas, rango 3 en cada etapa, final colineal."""
    Q = G.total
    for s, (j, pi) in enumerate(T):
        if G.colineal(Q) or not (Q >> j & 1):
            return False
        if sorted(pi) != sorted(G.clases(Q, j)):
            return False
        Q &= ~(1 << j)
        if s < len(T) - 1 and G.colineal(Q):
            return False
    return G.colineal(Q)


def cortes(pi, W):
    out = []
    acc = 0
    for c in pi[:-1]:
        acc |= c
        out.append(W[acc])
    return out


def par_anidado(prev, cur, wj):
    for lp in cur:
        hi = lp + wj
        for l in prev:
            if lp <= l <= hi:
                break
        else:
            return False
    return True


def anidada(T, w, W=None):
    if W is None:
        W = tabla(w)
    prev = None
    for j, pi in T:
        cur = cortes(pi, W)
        if prev is not None and not par_anidado(prev, cur, w[j]):
            return False
        prev = cur
    return True


def primera_falla(T, w, W=None):
    """Devuelve (s, mascara L') del primer corte sin testigo, o None."""
    if W is None:
        W = tabla(w)
    prev = None
    for s, (j, pi) in enumerate(T):
        cur = cortes(pi, W)
        if prev is not None:
            acc = 0
            for i, lp in enumerate(cur):
                acc |= pi[i]
                if not any(lp <= l <= lp + w[j] for l in prev):
                    return (s, acc)
        prev = cur
    return None


def formas(G, T):
    """Formas lineales (vectores de coeficientes) de todas las desigualdades atomicas del tipo."""
    out = []
    m = G.m
    prevmasks = None
    for s, (j, pi) in enumerate(T):
        masks = []
        acc = 0
        for c in pi[:-1]:
            acc |= c
            masks.append(acc)
        if prevmasks is not None:
            for Lp in masks:
                for L in prevmasks:
                    f = [((L >> p) & 1) - ((Lp >> p) & 1) for p in range(m)]
                    g = [((Lp >> p) & 1) + (1 if p == j else 0) - ((L >> p) & 1) for p in range(m)]
                    out.append(tuple(f))
                    out.append(tuple(g))
        prevmasks = masks
    return out


def sigue(T, a0, v, t):
    """T es anidada en a0 + (t + eps) v para todo eps > 0 chico."""
    A = punto_segmento(a0, v, t)
    return anidada(T, peso_lex(A, v))


def vale(T, a0, v, t):
    return anidada(T, punto_segmento(a0, v, t))


def salida(G, T, a0, v, t0, t1=Fraction(1)):
    """Primer t en [t0, t1) donde T deja de valer hacia adelante; None si vale en [t0, t1].

    Supone T valida en t0. Usa los ceros de todas las formas del tipo.
    """
    raices = set()
    for c in set(formas(G, T)):
        ca = sum(x * y for x, y in zip(c, a0))
        cv = sum(x * y for x, y in zip(c, v))
        if cv != 0:
            t = Fraction(-ca, cv)
            if t0 < t < t1:
                raices.add(t)
    for tau in [Fraction(t0)] + sorted(raices):
        if not sigue(T, a0, v, tau):
            return tau
    return None


# ---------------------------------------------------------------- busqueda
def buscar(G, w, rng=None, limite=None):
    """Busca un tipo anidado para el peso w (enteros; sirve tambien para pesos lex).

    rng: random.Random para elegir al azar. Devuelve tupla de etapas o None.
    """
    W = tabla(w)
    muertos = set()
    nodos = [0]

    def rec(Q, prev):
        key = (Q, prev)
        if key in muertos:
            return None
        nodos[0] += 1
        if limite is not None and nodos[0] > limite:
            raise TimeoutError
        cand = bits(Q)
        if rng is not None:
            rng.shuffle(cand)
        for j in cand:
            cls = G.clases(Q, j)
            if len(cls) < 2:
                continue
            Q2 = Q & ~(1 << j)
            fin = G.colineal(Q2)
            ords = list(itertools.permutations(cls))
            if rng is not None:
                rng.shuffle(ords)
            vistos = set()
            for pi in ords:
                cur = tuple(cortes(pi, W))
                if prev is not None and not par_anidado(prev, cur, w[j]):
                    continue
                if fin:
                    return ((j, pi),)
                if cur in vistos:
                    continue
                vistos.add(cur)
                r = rec(Q2, cur)
                if r is not None:
                    return ((j, pi),) + r
        muertos.add(key)
        return None

    return rec(G.total, None)


def todas(G, w):
    """Lista de todos los tipos anidados para el peso w (solo geometrias chicas)."""
    W = tabla(w)
    memo = {}

    def rec(Q, prev):
        key = (Q, prev)
        if key in memo:
            return memo[key]
        res = []
        for j in bits(Q):
            cls = G.clases(Q, j)
            if len(cls) < 2:
                continue
            Q2 = Q & ~(1 << j)
            fin = G.colineal(Q2)
            for pi in itertools.permutations(cls):
                cur = tuple(cortes(pi, W))
                if prev is not None and not par_anidado(prev, cur, w[j]):
                    continue
                if fin:
                    res.append(((j, pi),))
                else:
                    for r in rec(Q2, cur):
                        res.append(((j, pi),) + r)
        memo[key] = res
        return res

    return rec(G.total, None)


def todos_los_tipos(G):
    """Todos los tipos de pila (sin pesos). Solo para geometrias chicas."""
    def rec(Q):
        for j in bits(Q):
            cls = G.clases(Q, j)
            if len(cls) < 2:
                continue
            Q2 = Q & ~(1 << j)
            for pi in itertools.permutations(cls):
                if G.colineal(Q2):
                    yield ((j, pi),)
                else:
                    for r in rec(Q2):
                        yield ((j, pi),) + r
    return rec(G.total)


def colas(G, Q):
    """Todas las colas estructurales desde el conjunto Q (de rango 3)."""
    for j in bits(Q):
        cls = G.clases(Q, j)
        if len(cls) < 2:
            continue
        Q2 = Q & ~(1 << j)
        for pi in itertools.permutations(cls):
            if G.colineal(Q2):
                yield ((j, pi),)
            else:
                for r in colas(G, Q2):
                    yield ((j, pi),) + r


# ---------------------------------------------------------------- giros
def giros_G1t(G, T):
    """G1t: transponer dos clases vecinas de una etapa."""
    for s, (j, pi) in enumerate(T):
        for i in range(len(pi) - 1):
            npi = pi[:i] + (pi[i + 1], pi[i]) + pi[i + 2:]
            yield ("G1t", s), T[:s] + ((j, npi),) + T[s + 1:]


def giros_G1e(G, T):
    """G1e: llevar una clase a una punta de su etapa."""
    for s, (j, pi) in enumerate(T):
        d = len(pi)
        for i in range(d):
            c = pi[i]
            resto = pi[:i] + pi[i + 1:]
            if i != 0:
                yield ("G1e", s), T[:s] + ((j, (c,) + resto),) + T[s + 1:]
            if i != d - 1:
                yield ("G1e", s), T[:s] + ((j, resto + (c,)),) + T[s + 1:]


def giros_G1x(G, T):
    """G1x: reordenar libremente una etapa."""
    for s, (j, pi) in enumerate(T):
        for npi in itertools.permutations(pi):
            if npi != pi:
                yield ("G1x", s), T[:s] + ((j, npi),) + T[s + 1:]


def giros_G2(G, T, libre=False):
    """G2: intercambiar los borrados de las etapas s y s+1.

    Orden inducido: la etapa nueva s es pi_{s+1} con j_s agregado a su clase
    (o como clase nueva en cualquier posicion); la etapa nueva s+1 es pi_s sin j_{s+1}.
    Con libre=True, las dos etapas nuevas se reordenan libremente (G2x).
    """
    Qs = conjuntos(G, T)
    for s in range(len(T) - 1):
        j, pi = T[s]
        j2, pi2 = T[s + 1]
        Q = Qs[s]
        Qn = Q & ~(1 << j2)
        if G.colineal(Qn):
            continue
        etiqueta = ("G2x" if libre else "G2", s)
        if libre:
            for sg in itertools.permutations(G.clases(Q, j2)):
                for tu in itertools.permutations(G.clases(Qn, j)):
                    yield etiqueta, T[:s] + ((j2, sg), (j, tu)) + T[s + 2:]
            continue
        tau = tuple(c & ~(1 << j2) for c in pi if c & ~(1 << j2))
        Lm = G.rmask[G.recta_de[j2][j]]
        idx = [i for i, c in enumerate(pi2) if c & Lm]
        if idx:
            i = idx[0]
            sg = pi2[:i] + (pi2[i] | (1 << j),) + pi2[i + 1:]
            yield etiqueta, T[:s] + ((j2, sg), (j, tau)) + T[s + 2:]
        else:
            for pos in range(len(pi2) + 1):
                sg = pi2[:pos] + ((1 << j),) + pi2[pos:]
                yield etiqueta, T[:s] + ((j2, sg), (j, tau)) + T[s + 2:]


def giros_G3(G, T, r=2):
    """G3: rehacer las ultimas r etapas con otra recta final (cualquier cola estructural)."""
    k = len(T)
    r = min(r, k)
    Qs = conjuntos(G, T)
    vieja = G.recta_final(Qs[k])
    pref = T[:k - r]
    for cola in colas(G, Qs[k - r]):
        Qf = Qs[k - r]
        for j, _ in cola:
            Qf &= ~(1 << j)
        if G.recta_final(Qf) != vieja:
            yield ("G3", k - r), pref + cola


GIROS = {
    "G1t": giros_G1t,
    "G1e": giros_G1e,
    "G1x": giros_G1x,
    "G2": lambda G, T: giros_G2(G, T, False),
    "G2x": lambda G, T: giros_G2(G, T, True),
    "G3": giros_G3,
}


def vecinos(G, T, clases_giro):
    vistos = set()
    for nombre in clases_giro:
        for et, T2 in GIROS[nombre](G, T):
            if T2 != T and T2 not in vistos:
                vistos.add(T2)
                yield et, T2


# ---------------------------------------------------------------- control independiente
def escalera(ws):
    W = sum(ws)
    celdas = set()
    l = 0
    for i in range(len(ws) - 1):
        l += ws[i]
        for x in range(W - l):
            for y in range(l):
                celdas.add((x, y))
    return celdas


def anidada_por_celdas(T, a):
    """Control independiente: E_{s+1} contenida en E_s con celdas explicitas."""
    prev = None
    for j, pi in T:
        ws = [sum(a[p] for p in bits(c)) for c in pi]
        E = escalera(ws)
        if prev is not None and not E <= prev:
            return False
        prev = E
    return True


# ---------------------------------------------------------------- ventanas
def pares_fallidos(T, w, W=None):
    """Indices s tales que la pareja de etapas (s, s+1) no esta anidada."""
    if W is None:
        W = tabla(w)
    out = []
    prev = None
    for s, (j, pi) in enumerate(T):
        cur = cortes(pi, W)
        if prev is not None and not par_anidado(prev, cur, w[j]):
            out.append(s - 1)
        prev = cur
    return out


def rellenar(G, Q, prev, D, w, W, destino=None, jdest=None, cola=False):
    """Busca etapas que borren exactamente D desde Q (o cualquier cola si cola=True).

    prev: cortes de la etapa anterior (None si no hay). destino/jdest: cortes y punto
    de la etapa siguiente que se conserva. Devuelve la tupla de etapas o None.
    """
    if not cola and not D:
        if destino is None or prev is None or par_anidado(prev, destino, w[jdest]):
            return ()
        return None
    cand = bits(Q) if cola else [j for j in D if Q >> j & 1]
    for j in cand:
        cls = G.clases(Q, j)
        if len(cls) < 2:
            continue
        Q2 = Q & ~(1 << j)
        fin = G.colineal(Q2)
        if not cola and fin and len(D) > 1:
            continue
        vistos = set()
        for pi in itertools.permutations(cls):
            cur = tuple(cortes(pi, W))
            if prev is not None and not par_anidado(prev, cur, w[j]):
                continue
            if cur in vistos:
                continue
            vistos.add(cur)
            if cola:
                if fin:
                    return ((j, pi),)
                r = rellenar(G, Q2, cur, None, w, W, cola=True)
            else:
                r = rellenar(G, Q2, cur, D - {j}, w, W, destino, jdest)
            if r is not None:
                return ((j, pi),) + r
    return None


def ventana_minima(G, T, w, rmax=None):
    """Menor r tal que cambiar r etapas consecutivas de T da un tipo anidado en w.

    Una ventana interior conserva el conjunto de puntos borrados en ella.
    Una ventana final (cola) puede terminar en cualquier recta y tener otra longitud.
    Devuelve (r, s, nuevo_tipo) o (None, None, None).
    """
    W = tabla(w)
    k = len(T)
    malos = pares_fallidos(T, w, W)
    if not malos:
        return 0, None, T
    Qs = conjuntos(G, T)
    rmax = k if rmax is None else rmax
    for r in range(1, rmax + 1):
        for s in range(0, k - r + 1):
            # la ventana [s, s+r) toca las parejas s-1 .. s+r-1
            if any(p < s - 1 or p > s + r - 1 for p in malos):
                continue
            prev = cortes(T[s - 1][1], W) if s > 0 else None
            if s + r >= k:
                X = rellenar(G, Qs[s], prev, None, w, W, cola=True)
            else:
                D = frozenset(j for j, _ in T[s:s + r])
                jn, pin = T[s + r]
                X = rellenar(G, Qs[s], prev, D, w, W, tuple(cortes(pin, W)), jn)
            if X is not None:
                return r, s, T[:s] + X + T[s + r:] if s + r < k else T[:s] + X
    return None, None, None


def relaciones(A):
    """Cantidad de relaciones c.A = 0 con c en {-1,0,1}^m, c != 0, contadas salvo signo."""
    m = len(A)
    W = tabla(A)
    grupos = {}
    for S in range(1 << m):
        grupos.setdefault(W[S], []).append(S)
    rel = set()
    for L in grupos.values():
        if len(L) < 2:
            continue
        for S1, S2 in itertools.combinations(L, 2):
            X, Y = S1 & ~S2, S2 & ~S1
            if X or Y:
                rel.add((min(X, Y), max(X, Y)))
    return len(rel)


def cola_desde(G, T, w, s):
    """Conserva las etapas 0..s-1 de T y busca cualquier cola anidada desde Q_s."""
    W = tabla(w)
    Qs = conjuntos(G, T)
    prev = tuple(cortes(T[s - 1][1], W)) if s > 0 else None
    X = rellenar(G, Qs[s], prev, None, w, W, cola=True)
    return None if X is None else T[:s] + X


def secuencias(G, Q, D):
    """Todas las sucesiones de etapas que borran exactamente D desde Q (estructurales)."""
    if not D:
        yield ()
        return
    for j in sorted(D):
        if not (Q >> j & 1):
            continue
        cls = G.clases(Q, j)
        if len(cls) < 2:
            continue
        Q2 = Q & ~(1 << j)
        if len(D) > 1 and G.colineal(Q2):
            continue
        for pi in itertools.permutations(cls):
            for r in secuencias(G, Q2, D - {j}):
                yield ((j, pi),) + r


def vecinos_ventana(G, T, r):
    """Tipos que difieren de T en una ventana de a lo sumo r etapas consecutivas.

    Ventana interior: mismas etapas afuera y los mismos puntos borrados adentro.
    Ventana final: cualquier cola estructural.
    """
    k = len(T)
    Qs = conjuntos(G, T)
    vistos = set()
    for s in range(k):
        for rr in range(1, r + 1):
            if s + rr > k:
                break
            if s + rr == k:
                gen = (T[:s] + X for X in colas(G, Qs[s]))
            else:
                D = frozenset(j for j, _ in T[s:s + rr])
                gen = (T[:s] + X + T[s + rr:] for X in secuencias(G, Qs[s], D))
            for U in gen:
                if U != T and U not in vistos:
                    vistos.add(U)
                    yield U
