"""Control de VERTICES_DE_INCIDENCIA.md. Python 3.10 o posterior."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

EJES = range(3)
N = 43
PESOS = (4, 4, 4, 4, 4, 4, 4, 4, 1, 6, 4)
TERNAS = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6)]
P = [
    (8, 11, 24), (8, 23, 12), (8, 31, 4), (10, 27, 6),
    (12, 11, 20), (14, 13, 16), (14, 23, 6), (16, 19, 8),
    (18, 11, 14), (18, 15, 10), (18, 21, 4), (20, 17, 6),
    (24, 15, 4), (10, 19, 14), (14, 17, 12), (12, 21, 10)
]
P.extend((4+4*i, 7, 32-4*i) for i in range(1, 8))
P.extend((4+4*i, 6, 33-4*i) for i in range(1, 9))
P.extend((4, y, 39-y) for y in (4, 8, 12, 16, 20, 26, 30, 31, 35))
V = [
    (0, 0), (0, 2), (0, 0), (1, 0), (0, 0), (-1, 1), (1, 0), (0, 0),
    (-1, 0), (-1, 0), (1, -1), (0, -1), (0, 0), (-1, 2), (-1, 1), (0, 1)
]+[(0, 0)]*24
H = len(P)
IND = range(H)
X = (N, *(x for p in P for x in p[:2]))
U = (0, *(x for u in V for x in u))


def unidad(i):
    return tuple(int(j == i) for j in range(len(X)))


def resta(x, *ys):
    return tuple(a-sum(t) for a, *t in zip(x, *ys))


def producto(f, x):
    return sum(a*b for a, b in zip(f, x))


def valor(f):
    return producto(f, X), producto(f, U)


def formas():
    # Índices de sitios, con -1 para el cero.
    n = unidad(0)
    e = [unidad(i) for i in range(1, 2*H+1)]
    F = [(x, y, resta(n, x, y)) for x, y in zip(e[::2], e[1::2])]
    F.append((unidad(-1),)*3)
    T = [(161*x+p, 161*y+p, 161*z-2*p) for p, (x, y, z) in enumerate(P)]
    assert all(len(set(v)) == H for v in zip(*T))
    T.append((0, 0, 0))

    def clave(b):
        return tuple(T[b[i]][i] for i in EJES)

    def masa(b):
        return resta(n, *(F[b[i]][i] for i in EJES))

    # Cada multigrado negativo tiene dos incidencias.
    # Bajar por separado las dos coordenadas transversales.
    B = set()
    C = {}
    for p in IND:
        for i in EJES:
            j, k = (i+1) % 3, (i+2) % 3
            r = max((s for s in IND if T[s][j] > T[p][j] and T[s][k] > T[p][k]),
                    key=lambda s: T[s][i], default=-1)
            c = [p]*3
            c[i] = r
            C[p, i] = tuple(c)
            for u, v in ((j, k), (k, j)):
                b = c.copy()
                b[u] = max((s for s in IND if T[s][i] > T[r][i] and T[s][v] > T[p][v]),
                           key=lambda s: T[s][u], default=-1)
                B.add(tuple(b))

    assert len(B) == 2*H+1
    for b in B:
        w = clave(b)
        assert not any(all(t[i] > w[i] for i in EJES) for t in T)
        for i in EJES:
            assert b[i] == -1 or all(T[b[i]][l] > w[l] for l in EJES if l != i)
    M = {b: masa(b) for b in sorted(B, key=clave)}
    D = {q: masa(c) for q, c in C.items()}
    I = [(b, q) for q, c in C.items() for b in M
         if all(x <= y for x, y in zip(clave(b), clave(c)))]
    assert Counter(q for b, q in I) == Counter({q: 2 for q in C})
    return M, D, I


def rango_modular(filas, primo=101):
    base = {}
    for fila in filas:
        f = list(fila)
        for i in range(len(f)):
            if f[i] % primo == 0:
                continue
            if i in base:
                f = [(a-f[i]*b) % primo for a, b in zip(f, base[i])]
            else:
                inv = pow(f[i], -1, primo)
                base[i] = [(a*inv) % primo for a in f]
                break
    return len(base)


def matroide():
    largas = [p for l in TERNAS for p in combinations(l, 2)]
    assert len(set(largas)) == 15
    rectas = TERNAS + [p for p in combinations(range(11), 2) if p not in largas]
    positivas = Counter(sum(PESOS[i] for i in l) for l in rectas)
    negativas = Counter()
    for i, x in enumerate(PESOS):
        negativas[x] += sum(i in l for l in rectas)-1
    assert H == 1-len(rectas)+sum(negativas.values())
    return positivas, negativas


def serie(positivas, negativas):
    # Comprobación independiente por capas enteras del ideal.
    mono = set()
    for a, b, c in P:
        mono.update((i, j, k) for i in range(a) for j in range(b) for k in range(c))
    g = Counter({N: 1})
    for d, cantidad in Counter(map(sum, mono)).items():
        for i, signo in enumerate((-1, 3, -3, 1)):
            g[N-d-i] += signo*cantidad
    g.subtract(positivas)
    g.update(negativas)
    assert g == Counter({0: H})
    print("Monomios", len(mono), "maximales", H)


def parejas(M, D, positivas, negativas):
    izquierda, derecha = defaultdict(list), defaultdict(list)
    for b, f in M.items():
        izquierda[valor(f)].append(b)
    for q, f in D.items():
        derecha[valor(f)].append(q)
    A, B, C = [], [], []
    print("Valor, pendiente, entradas, duraciones")
    for v, u in sorted(set(izquierda) | set(derecha)):
        m = izquierda[v, u]
        d = derecha[v, u]
        print(v, u, len(m), len(d))
        C.extend(zip(m, d))
        A.extend(m[len(d):])
        B.extend(d[len(m):])
    assert Counter(valor(M[b])[0] for b in A) == positivas
    assert Counter(valor(D[q])[0] for q in B) == negativas
    assert len(C) == 36 and len(A) == 45 and len(B) == 84
    filas = [M[b] for b in A]+[D[q] for q in B]+[resta(M[b], D[q]) for b, q in C]
    assert all(producto(f, U) == 0 for f in filas)
    assert all(valor(resta(M[b], D[q])) == (0, 0) for b, q in C)
    r = rango_modular(f[1:] for f in filas)
    assert r == 79
    print("Parejas", len(C), "ecuaciones", len(filas), "rango módulo 101", r)

    # Obstrucción puntual a variar el peso 8.
    # Los índices de b identifican los sitios que proporcionan sus coordenadas.
    b = (32, 16, 33)
    lista = [(16, 0)]+[(i, 2) for i in range(16, 23)]
    lista += [(31, 0), (31, 1), (31, 2), (32, 2)]
    assert b in A and valor(M[b]) == (5, 0)
    assert all(q in B and valor(D[q]) == (4, 0) for q in lista)
    assert resta(unidad(0), *(D[q] for q in lista)) == tuple(-x for x in M[b])
    print("Identidad con una entrada de masa cinco y doce duraciones de masa cuatro")


def incidencias(M, D, I):
    gaps = {(b, q): valor(resta(M[b], D[q])) for b, q in I}
    assert all(a >= 0 for a, h in gaps.values())
    izq = max(Fraction(-a, h) for a, h in gaps.values() if h > 0)
    der = min(Fraction(-a, h) for a, h in gaps.values() if h < 0)
    assert (izq, der) == (Fraction(-1, 2), Fraction(1, 2))
    criticas = [(q, b, g) for (b, q), g in gaps.items() if g in ((1, 2), (1, -2))]
    print("Incidencias", len(I), "intervalo", izq, der)
    print("Críticas", criticas)
    print("Mínimos y frecuencias por pendiente")
    for t in sorted(set(h for a, h in gaps.values())):
        grupo = [a for a, h in gaps.values() if t == h]
        print(t, min(grupo), len(grupo))


if __name__ == "__main__":
    assert H == len(V) == len(set(P)) == 40 and sum(PESOS) == N
    assert all(min(p) > 0 and sum(p) == N for p in P)
    pos, neg = matroide()
    serie(pos, neg)
    masas, duraciones, aristas = formas()
    parejas(masas, duraciones, pos, neg)
    incidencias(masas, duraciones, aristas)
