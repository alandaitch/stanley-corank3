"""Dos cuartetos binarios. Control con aserciones para Python 3.10+."""

from itertools import accumulate, combinations, permutations, product
from collections import Counter
from random import Random


def masa(w, bloque):
    return sum(w[v] for v in bloque)


def cortes(w, fila):
    return list(accumulate(masa(w, bloque) for bloque in fila))[:-1]


def emparejar(grupo, h):
    return [(v, v ^ h) for v in sorted(grupo) if v < (v ^ h)]


def lista_cuatro(w, L, R, p):
    a, b, c, d = sorted(R, key=lambda v: (w[v], v))
    h0 = p ^ d
    izq = [x ^ h0 for x in [a, b, c, d]]
    assert set(izq) == L and izq[-1] == p
    beta = w[izq[2]] - w[izq[1]]
    salto = w[d] - w[a]
    assert min(w[izq[1]], w[izq[2]]) >= w[c] or max(w[izq[1]], w[izq[2]]) <= w[b]
    I = []
    for j, r in enumerate((a, b, c, d)):
        h = izq[0] ^ r
        fila = [(x, x ^ h) for x in izq]
        if (j == 1 and -salto <= beta < 0) or (j == 2 and 0 <= beta <= salto):
            fila[1], fila[2] = fila[2], fila[1]
        I.append((h, fila))
    return I


def lista_tres(w, L, R, K, q):
    # En cada cuarteto la dirección extrema reúne las dos letras mayores.
    def extremo(C):
        a, b = sorted(C, key=lambda x: (w[x], x), reverse=True)[:2]
        return a ^ b
    prim, ult = (L, R) if q in L else (R, L)
    h1 = extremo(prim)
    h3 = extremo(ult)
    if h1 == h3:
        a, _, c, _ = sorted(ult, key=lambda x: (w[x], x), reverse=True)
        h3 = a ^ c
    h2, = K-{h1, h3}
    hs = [h1, h2, h3]
    partes = []
    for C, signo in [(ult, 1), (prim, -1)]:
        campos = []
        for h in hs:
            campo = sorted(emparejar(C, h), key=lambda e: (masa(w, e), int(q in e)))
            campos.append(campo)
        # En prim las dos primeras desviaciones van negativas.
        # En ult las dos últimas van positivas.
        campos[2].reverse()
        if signo > 0:
            campos[1].reverse()
        partes.append(campos)
    J = [(h, list(reversed(u+v))) for h, u, v in zip(hs, *partes)]
    return J


def preparar(w, A):
    p, q, r, s = sorted(A, key=lambda x: (w[x], x), reverse=True)[:4]
    if p ^ q ^ r ^ s == 0:
        L = {p, q, r, s}
        R = A-L
    else:
        R = {q, r, s, q ^ r ^ s}
        L = A-R
    K = {p ^ x for x in L-{p}}
    I = lista_cuatro(w, L, R, p)
    J = lista_tres(w, L, R, K, q)
    assert {h for h, _ in I+J} == set(range(1, 8))
    assert p in I[0][1][-1] and q in J[0][1][0]
    for h, fila in I+J:
        assert {v for par in fila for v in par} == A
        assert len(fila) == 4 and all(x ^ y == h for x, y in fila)
    return I, J


def pasar(w, I, J, cota=None):
    for grupo, signo in [(I, 1), (J, -1)]:
        for (h, vieja), (_, nueva) in zip(grupo, grupo[1:]):
            for a, b in zip(cortes(w, vieja), cortes(w, nueva)):
                assert 0 <= signo*(b-a) <= w[h]
                if cota is not None:
                    assert signo*(b-a) <= cota


def uniforme(w, A, M, N):
    """Dos proyecciones prescritas, usando el lema de Cuatro sin componentes."""
    p, q = sorted(A, key=lambda x: (w[x], x), reverse=True)[:2]
    assert p in M[-1] and q in N[0]
    orden = [v for par in N for v in sorted(par, key=lambda u: u != q) if v != p]
    assert orden[0] == q
    palabra = []
    antes = True
    for par in M:
        if q in par:
            palabra.extend(v for v in par if v != q)
            antes = False
        else:
            palabra.extend(sorted(par, key=lambda u: (w[u], int(u == p)), reverse=antes))
    assert palabra[-1] == p
    D = masa(w, A)
    G = []
    x = 0
    for v in orden[:-1]:
        x += w[v]
        if v != q:
            palabra.remove(v)
        for z in list(accumulate(w[u] for u in palabra))[:-1]:
            G.append((x, D-x-z, z))
    for x, y, z in G:
        assert any(z <= c <= D-y for c in cortes(w, M))
        assert any(x <= c <= D-z for c in cortes(w, N))
    assert len(G) == (len(A)-1)*(len(A)-2)//2
    return G


def dos_ejes(w, A, I, J):
    D = masa(w, A)
    G = uniforme(w, A, I[0][1], J[0][1])
    anteriores = []
    for h, lista in I:
        fila = lista+([tuple(anteriores)] if anteriores else [])
        T = D+masa(w, anteriores)
        cs = cortes(w, fila)
        assert all(any(z <= c <= T-y for c in cs) for x, y, z in G)
        G = [(x+w[h], y, z) for x, y, z in G]+[(w[h], T-c, c) for c in cs]
        anteriores.append(h)
    for h, lista in J:
        fila = [tuple(anteriores)]+lista
        T = D+masa(w, anteriores)
        cs = cortes(w, fila)
        assert all(any(x <= c <= T-z for c in cs) for x, y, z in G)
        G = [(x, y+w[h], z) for x, y, z in G]+[(c, w[h], T-c) for c in cs]
        anteriores.append(h)
    U = [h for h, _ in I[::-1]+J]
    s = list(accumulate(w[h] for h in U))
    assert {(x, y) for x, y, z in G if z == D} == {(v, s[-1]-v) for v in s[:-1]}
    assert all(z <= D for _, _, z in G)
    return G


def fano(w):
    H = set(range(1, 8))
    p, q = sorted(H, key=lambda v: (w[v], v), reverse=True)[:2]
    e = p ^ q
    A = H-{p, q, e}
    a, b = sorted(A, key=lambda v: (w[v], v), reverse=True)[:2]
    M = sorted(emparejar(A, q), key=lambda par: a in par)
    V = sorted(emparejar(A, e), key=lambda par: a not in par)
    N = sorted(emparejar(A, p), key=lambda par: b not in par)
    I, J = [(q, M), (e, V)], [(p, N)]
    pasar(w, I, J)
    G = dos_ejes(w, A, I, J)
    assert all(y >= w[p] for x, y, z in G)
    return [(x, z, y) for x, y, z in G]


def comparar(w, G):
    """Numerador por secciones en x e incidencias de todas las ternas."""
    n = sum(w)
    assert all(min(p) > 0 and sum(p) == n for p in G)
    assert len(set(G)) == len(G)
    num = Counter()
    alturas = sorted({x for x, _, _ in G}, reverse=True)+[0]
    for x, prox in zip(alturas, alturas[1:]):
        maximo = 0
        for y, z in sorted(((y, z) for u, y, z in G if u >= x), reverse=True):
            if z > maximo:
                for u, signo in [(prox, 1), (x, -1)]:
                    num[u+maximo] += signo
                    num[u+y+maximo] -= signo
                    num[u+z] -= signo
                    num[u+y+z] += signo
                maximo = z
    m = len(w)-1
    esperado = Counter({0: 1})
    for i, j in combinations(range(1, m+1), 2):
        k = i ^ j
        if k > j:
            esperado[n-w[i]-w[j]-w[k]] -= 1
    for peso in w[1:]:
        esperado[n-peso] += (m-3)//2
    esperado[n] = -sum(esperado.values())
    assert num == esperado


def construir(w):
    A = set(range(8, 16))
    D = masa(w, A)
    I, J = preparar(w, A)
    pasar(w, I, J, max(w[8:])-min(w[8:]))
    G = dos_ejes(w, A, I, J)
    K = fano(w)
    comparar(w[:8], K)
    assert all(any(u >= x and v >= y and t == D for u, v, t in G) for x, y, z in K)
    total = G+[(x, y, z+D) for x, y, z in K]
    comparar(w, total)
    return len(total)


def ejemplos():
    rng = Random(127)
    A = set(range(8, 16))
    for caso, datos in [
            ("ocho pesos ordenados", permutations(range(1, 9))),
            ("dos valores", product([1, 7], repeat=8))]:
        cnt = 0
        for x in datos:
            d = max(x)-min(x)
            w = [0]+[max(d, 1)]*7+list(x)
            I, J = preparar(w, A)
            pasar(w, I, J, d)
            cnt += 1
        print(caso, "filas de siete centros", cnt, "ventanas", 15*cnt)
    n = 0
    for k in range(400):
        exterior = [rng.randint(1, 1000) for _ in range(8)]
        if k == 0:
            exterior = [37]*8
        d = max(1, max(exterior)-min(exterior))
        w = [0]+[rng.randint(d, 4*d) for _ in range(7)]+exterior
        I, J = preparar(w, A)
        for h in (I[-1][0], J[-1][0]):
            w[h] = rng.randint(1, d)
        n += construir(w)
    print("400 ideales con centros finales libres", n, "maximales")


if __name__ == "__main__":
    ejemplos()
