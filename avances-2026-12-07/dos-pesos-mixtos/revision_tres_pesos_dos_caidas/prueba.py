"""Comprobación independiente de TRES_PESOS_DOS_CAIDAS.md. Python 3."""

from collections import Counter
from itertools import product
from math import comb


def techo(n, d):
    return (n+d-1)//d


def sombra(S):
    return S | {(x-1, y) for x, y in S if x} | {(x, y-1) for x, y in S if y}


def patron():
    S, P = {0, 1, 6, 7, 10}, {0, 1, 7}
    A = {(x+y) % 16 for x in S for y in P}
    assert len(A) == 10 and len({(x+y) % 16 for x in A for y in P}) == 16
    H = {(x, y) for x, y in product(range(8), repeat=2)
         if (8-x-7*y) % 16 in (3, 4, 5, 9, 12, 15)}
    R = set(product(range(10), repeat=2))
    M = H | {(x+1, y) for x, y in H} | {(x, y+1) for x, y in H}
    marcas = R-M
    assert sombra(sombra(marcas)) == R
    assert len(R-sombra(marcas)) == 24 and len(sombra(marcas)-marcas) == 23
    assert all({(x+1, y), (x, y+1)} <= M for x, y in R-sombra(marcas))
    return marcas


def datos(u, b, t, a):
    # Una recta A con a unitarios. Todas las otras rectas son pares.
    # Cálculo agrupado por incidencias, sin enumerar las parejas.
    m = u+b+t
    n = u+2*b+3*t
    assert u >= a >= 2 and t >= 3
    rectas = Counter({2: comb(u, 2)-comb(a, 2), 3: u*b, 4: u*t+comb(b, 2),
                       5: b*t, 6: comb(t, 2)})
    rectas[a] += 1
    puntos = {1: a*(m-a)+(u-a)*(m-2), 2: b*(m-2), 3: t*(m-2)}
    dif = [1] + [0]*(n-3)
    for w, l in rectas.items():
        if w >= 3:
            dif[n-w] -= l
    dif[n-3] += puntos[3]
    for _ in range(3):
        for i in range(1, len(dif)):
            dif[i] += dif[i-1]
    T, J, D = dif[-1], dif[-2]-dif[-1], dif[-3]-dif[-2]
    delta = dif[-3]-dif[-4]
    assert T == 1-m+sum(rectas.values())+a-2
    assert J == 2*T-puntos[1]
    assert J-2*D == delta+rectas[3]-puntos[3]
    assert delta == n-4-sum(max(0, w-4)*l for w, l in rectas.items())
    tau = comb(t-1, 2)
    assert D-J == tau-(a >= 3)-u*b-comb(b, 2)
    return n-4, dif, rectas, T, J, D, puntos[1]


PATRON = patron()


def tablero(datos_entrada, rama):
    u, b, t, a = datos_entrada
    W, h, rectas, T, J, D, F = datos(*datos_entrada)
    assert h[-4] <= h[-3] >= h[-2]
    pendientes = sorted([w-4 for w in rectas.elements() if w > 4])
    k = W-pendientes.pop()
    altura = [W-i for i in range(k)]
    inicio = 0
    for c in pendientes:
        altura[inicio:inicio+c] = [W-inicio-c]*c
        inicio += c
    B = {(x, y) for x in range(k) for y in range(altura[x])}
    assert len(B) == T+D+J and sombra(B) == B
    S, usado = set(), set()

    def pieza(x, y, ancho, alto, marcas):
        R = {(x+i, y+j) for i in range(ancho) for j in range(alto)}
        P = {(x+i, y+j) for i, j in marcas}
        assert P <= R <= B and not (R & usado)
        S.update(P)
        usado.update(R)

    if rama == "colores":
        assert J >= 2*D and F >= 4*W
        origenes = sorted((y, x) for x, y in B if x % 2 and y % 2)
        assert len(origenes) >= D
        for y, x in origenes[:D]:
            pieza(x-1, y-1, 2, 2, [(1, 1)])
        C = B-usado
        ofertas = []
        for i in range(3):
            rojo = {(x, y) for x, y in C if (x+2*y) % 3 == i}
            ofertas.append(rojo | (C-sombra(rojo)))
        T0 = min(ofertas, key=len)
        assert len(T0) <= T-D <= len(C)
        S |= T0 | set(sorted(C-T0)[:T-D-len(T0)])
        usado |= C
    elif rama == "interior":
        L = techo(4*D, k)
        p, x = max(0, D-J+L), max(0, J-D-L)
        y = D-24*p-x
        assert k >= 20 and y >= 0 and T-D >= 29*p+4*L+23*W
        fila = 0
        while y:
            ancho = sum(hh >= fila+3 for hh in altura)
            l = min(y, ancho-1)
            assert l >= 1
            pieza(0, fila, l+1, 3, [(i, 2) for i in range(l+1)] + [(l, 1)])
            fila += 3
            y -= l
        assert fila//3 <= L
        lado = 10 if p else 2
        plazas = sorted((j, i) for i, j in B if j >= fila
                         and (j-fila+1) % lado == 0 and (i+1) % lado == 0)
        assert len(plazas) >= p+x
        for j, i in plazas[:p+x]:
            pieza(i-lado+1, j-lado+1, lado, lado, PATRON if p else [(1, 1)])
        faltan = L-fila//3
        for i, hh in enumerate(altura):
            for j in range(hh-2, fila-1, -2):
                if faltan and not {(i, j), (i, j+1)} & usado:
                    pieza(i, j, 1, 2, [(0, 1)])
                    faltan -= 1
        assert not faltan
    else:
        assert rama == "borde"
        p = max(D-J, 0)
        q, l = D-24*p, J-D+p
        assert min(q, l) >= 0 and k >= 10
        assert T-J >= 130*p+15*k+comb(k+1, 2)
        fila = 0
        while p:
            n = min(p, k//10)
            for i in range(n):
                pieza(10*i, fila, 10, 10, PATRON)
            p -= n
            fila += 10
        while q:
            n = min(k, q)
            pieza(k-n, fila, n, 3, [(i, 2) for i in range(n)])
            q -= n
            fila += 3
        while l:
            n = min(k, l)
            pieza(0, fila, n, 2, [(i, 1) for i in range(n)])
            l -= n
            fila += 2
        assert fila <= W-k
    S |= B-usado
    assert len(S) == T and len(sombra(S)) == T+J and sombra(sombra(S)) == B
    # A partir del grado r-2, B es inferior y cada sombra borra la última diagonal.
    diagonales = Counter(x+y for x, y in B)
    temporal = 0
    for i in range(W):
        temporal += diagonales[i]
        assert temporal == h[i]
    print("tablero", datos_entrada, rama, "n", W+4, "T,D,J", T, D, J)


def umbrales():
    # Para la mejora a u>=5000. Solo se valida el primer tamaño.
    u = 5000
    menor = 10**12
    for d in range(640, 2*u+3):
        diferencia24 = 4*u*(d-18)-(d-5)**2 - 24*(67*u+230*d+215)
        assert diferencia24 > 0
        menor = min(menor, diferencia24)
    assert menor == 880*u-3941185
    assert 2*u+2 > 640 and 4*u*u-12700*u-16209 > 0
    assert 24*317*132 + 96*66*132 + 24*66*317 < 66*317*132
    menor = 10**12
    for d in range(8, 640):
        for v in range(max(1, techo(d-6, 2)), d+1):
            k = 3*d-2*v
            margen = v*(u-v-1)-d*d-130*(v+4)-15*k-comb(k+1, 2)
            assert margen > 0
            menor = min(menor, margen)
    print("u=5000 margen mínimo de cabida para d<640", menor)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Pieza modular, marcas", len(PATRON))
    umbrales()
    for parametros, rama in [((260, 4, 3, 2), "colores"),
                              ((260, 1, 3, 2), "interior"),
                              ((260, 0, 3, 2), "interior"),
                              ((600, 0, 4, 592), "borde"),
                              ((600, 0, 3, 592), "borde")]:
        tablero(parametros, rama)
