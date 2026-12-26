"""Tres bloques. Búsqueda por palabras y verificación de listas de recortes."""

from functools import cache

PESOS = (1, 46, 185, 77, 125, 32, 3, 43, 190)
ORDENES = {
    "ABC": (0, 5, 24, 4, 28, 14, 19, 9, 8, 32, 33, 18, 1, 21, 25, 20, 15, 29),
    "ACB": (0, 5, 24, 4, 28, 18, 14, 8, 32, 33, 9, 1, 22, 15, 19, 25, 29, 23),
    "BAC": (0, 5, 4, 32, 24, 28, 8, 15, 14, 33, 25, 18, 1, 9, 19, 29, 20, 21),
}


def invertir(codigo):
    ij, h = divmod(codigo, 4)
    i, j = divmod(ij, 3)
    k = (-i-j) % 3
    return 4*(3*k+j) + (h+2) % 4


def ternas():
    return [(i, 3+j, 6+(-i-j) % 3) for i in range(3) for j in range(3)]


def piezas():
    for i, j, k in ternas():
        a, b, c = 1 << i, 1 << j, 1 << k
        # Cada estado local 0,1,2,3 significa intacta, izquierda,
        # derecha o completa. Se indican el estado de entrada y el de salida.
        yield a, b, 0, 1
        yield a+b, c, 1, 3
        yield b, c, 0, 2
        yield a, b+c, 2, 3


def masas(w):
    return [sum(a for i, a in enumerate(w) if X & (1 << i)) for X in range(1 << len(w))]


def palabra(bloques):
    return tuple(e for B in bloques for e in (-B, B))


def maximos(W, m):
    # Las letras positivas son horizontales y las negativas verticales.
    s = m[-1]
    cimas = []
    for i, r in enumerate(W[:-1]):
        s += m[r] if r > 0 else -m[-r]
        if r > 0 and W[i+1] < 0:
            cimas.append((s, i))
    if not cimas:
        assert W == (1-len(m), len(m)-1)
        return 0, ()
    tope = max(cimas)[0]
    return tope, tuple(i for s, i in cimas if s == tope)


def cruzar(W, i, P, Q):
    assert P & W[i] == P and Q & (-W[i+1]) == Q
    z = W[:i] + (W[i]-P, -Q, P, W[i+1]+Q) + W[i+2:]
    out = []
    for r in z:
        if r and out and r*out[-1] > 0:
            assert not abs(out[-1]) & abs(r)
            out[-1] += r
        elif r:
            out.append(r)
    return tuple(out)


def agotar(m):
    lista = tuple(piezas())
    estados = arcos = exitos = 0

    @cache
    def visitar(W, fases):
        nonlocal estados, arcos, exitos
        estados += 1
        _, giros = maximos(W, m)
        if not giros:
            assert fases == (3,)*9
            exitos += 1
        for i in giros:
            for c, (P, Q, origen, destino) in enumerate(lista):
                j = c//4
                if fases[j] != origen or P & ~W[i] or Q & ~(-W[i+1]):
                    continue
                arcos += 1
                visitar(cruzar(W, i, P, Q), fases[:j]+(destino,)+fases[j+1:])

    visitar(palabra((7, 56, 448)), (0,)*9)
    return estados, arcos, exitos


def numerico(m, orden, reverso):
    # En un estado universal de tres bloques quedan dos esquinas iniciales.
    esquinas = [(m[7], m[56+448]), (m[7+56], m[448])]
    lista = tuple(piezas())
    for j in range(9):
        assert sorted(c % 4 for c in orden if c//4 == j) in ([0, 1], [2, 3])
    assert len(orden) == 18
    for c in orden:
        P, Q, _, _ = lista[c]
        etiqueta = max(x+y for x, y in esquinas)
        opciones = []
        for i, (x, y) in enumerate(esquinas):
            if x+y != etiqueta:
                continue
            l = esquinas[i-1][0] if i else 0
            d = esquinas[i+1][1] if i+1 < len(esquinas) else 0
            u, v = x-m[P], y-m[Q]
            if u >= l and v >= d:
                nuevos = [(u, y)] if u > l else []
                if v > d:
                    nuevos.append((x, v))
                opciones.append(esquinas[:i]+nuevos+esquinas[i+1:])
        # Permita empate. En el caso reflejado elija la última esquina posible.
        esquinas = opciones[-1 if reverso else 0]
    assert not esquinas


def nuevo_centro():
    orden = (4, 8, 3, 6, 5, 7, 1, 2, 9)
    m = masas([(PESOS+(70,))[i] for i in orden])
    lineas = ternas() + [(0, 1, 2, 9), (3, 4, 5, 9), (6, 7, 8, 9)]
    bloques = [sum(1 << orden.index(j) for j in L if j) for L in lineas if 0 in L]
    assert sorted(bloques) == [3, 12, 48, 448]
    W = palabra(sorted(bloques))
    grupos = [[1 << k for k in sorted(orden.index(j) for j in L)]
              for L in lineas if 0 not in L]
    historial = []
    for p, q in ((0, 2), (3, 5), (4, 6), (2, 5), (5, 6), (3, 4),
                 (2, 6), (3, 8), (0, 3), (0, 5), (0, 4), (0, 8),
                 (0, 7), (1, 2), (2, 7), (1, 3), (1, 4), (1, 7)):
        (G,) = [G for G in grupos if sum(G) & (1 << p) and sum(G) & (1 << q)]
        (r,) = [j for j in range(len(G)-1) if G[j] & (1 << p) and G[j+1] & (1 << q)]
        P, Q = G[r:r+2]
        valor, indices = maximos(W, m)
        historial.append(valor)
        (i,) = [i for i in indices if P & W[i] == P and Q & (-W[i+1]) == Q]
        W = cruzar(W, i, P, Q)
        G[r:r+2] = [P+Q]
    assert all(len(G) == 1 for G in grupos)
    assert not maximos(W, m)[1]
    print("centro 0, etiquetas", *historial)


if __name__ == '__main__':
    assert __debug__
    print("orden estados transiciones éxitos_con_letras lista_numérica")
    for w in (PESOS, tuple(1024*(8*772*a+1)-2**i for i, a in enumerate(PESOS))):
        print("masa", sum(w))
        for base, pasos in ORDENES.items():
            for orden, lista in ((base, pasos), (base[::-1], tuple(map(invertir, pasos)))):
                m = masas([w[3*("ABC".index(c))+i] for c in orden for i in range(3)])
                estados, arcos, exitos = agotar(m)
                assert not exitos
                numerico(m, lista, orden != base)
                print(orden, estados, arcos, exitos, "sí")
    nuevo_centro()
