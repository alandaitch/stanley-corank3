"""Controles finitos de ARCO_DE_LIVIANOS.md. Python 3 sin módulos externos."""

from collections import Counter
from itertools import product
from math import comb, prod
from random import Random


def campo(q, polinomio):
    """Tabla en base polinómica y comprobación de todos los inversos."""
    def multiplicar(x, y):
        z = 0
        while x:
            if x & 1:
                z ^= y
            x >>= 1
            y <<= 1
            if y >= q:
                y ^= polinomio
        return z

    tabla = [[multiplicar(x, y) for y in range(q)] for x in range(q)]
    inv = [0] + [fila.index(1) for fila in tabla[1:]]
    assert all(set(fila) == set(range(q)) for fila in tabla[1:])
    return tabla, inv


def comprobar_arco(q, polinomio, k):
    tabla, inv = campo(q, polinomio)
    F = range(q)
    t = q // k
    cuadrado = [tabla[x][x] for x in F]
    imagen = {cuadrado[x] ^ x for x in F}
    assert len(imagen) == q // 2
    lam = min(set(F) - imagen)
    S = {(x, y) for x in F for y in F
         if (cuadrado[x] ^ tabla[x][y] ^ tabla[lam][cuadrado[y]]) < t}
    assert len(S) == 1 + (q + 1) * (t - 1)

    vacias = Counter()
    for a in range(q + 1):
        for b in F:
            if a == q:
                L = [(b, y) for y in F]
            else:
                L = [(x, tabla[a][x] ^ b) for x in F]
            n = sum(p in S for p in L)
            assert n in (0, t)
            if not n:
                vacias.update(L)
    assert all(vacias[x, y] == (0 if (x, y) in S else k) for x in F for y in F)

    # Carácter dado por el coeficiente constante en la base polinómica.
    cuarto = sum(sum(1 - 2 * ((x ^ tabla[c][inv[x]]) & 1)
                     for x in range(1, q)) ** 4 for c in F)
    # Se resta (q-2)^2 por el término añadido en b^(-1)=0.
    assert cuarto == q * ((q - 1)**2 + 2*q*(q - 2) - (q - 2)**2)
    assert cuarto < 3*q**3

    # Centros (0,0), (1,0). Se verifica la cuadrícula de los haces.
    assert (0, 0) in S and (1, 0) in S
    candidatos = []
    aristas = []
    for a in F:
        fila = set()
        for b in F:
            if b == a:
                continue
            y = inv[a ^ b]
            x = tabla[a][y]
            assert x == (1 ^ tabla[b][y])
            if (x, y) in S:
                aristas.append((a, b))
            else:
                fila.add(b)
        assert len(fila) == q - t
        candidatos.append(fila)
    assert len(aristas) == q * (t - 1)
    assert all(len(candidatos[a] & candidatos[a ^ 1]) >= q - 2*t for a in F)
    assert all(sum(b in fila for fila in candidatos) == q - t for b in F)
    print(f"q={q} k={k} t={t} |S|={len(S)} cuarto={cuarto} aristas={len(aristas)}")
    return candidatos


def comprobar_orientaciones(candidatos):
    # Cuadrícula del caso q=32. Los 12 pares marcados son artificiales.
    valores = (2, 5, 8)
    n = (3, 4, 5)
    marcas = [b for b, veces in zip(valores, n) for _ in range(veces)]
    visibles = set()
    ocultas = []
    for i, marca in enumerate(marcas):
        a = 2 * i
        b = min(candidatos[a] & candidatos[a+1])
        ocultas.append((a, b))
        visibles.update((a, j) for j in sorted(candidatos[a] - {b})[:marca])
    columnas = Counter(b for a, b in visibles) + Counter(b for a, b in ocultas)
    distribucion = Counter()
    for bits in product((0, 1), repeat=len(marcas)):
        H = visibles | {(a + e, b) for (a, b), e in zip(ocultas, bits)}
        assert all(b in candidatos[a] for a, b in H)
        assert Counter(b for a, b in H) == columnas
        cuentas = Counter(a for a, b in H)
        histograma = Counter(cuentas.values())
        distribucion[tuple(histograma[b] for b in valores)] += 1
    esperado = {x: prod(comb(ni, xi) for ni, xi in zip(n, x))
                for x in product(*(range(ni+1) for ni in n))}
    assert distribucion == esperado
    print(f"orientaciones={sum(distribucion.values())} histogramas={len(distribucion)}")


def comprobar_cotas():
    # Se comprueban desigualdades en el primer tamaño y en varios posteriores.
    # Para los términos exponenciales basta e^(-x) <= 2^(-x).
    for j in range(42, 55):
        r = 6*j + 4
        q, s, k = 2**r, 2**(r//2), 32
        t = q // k
        assert t % 7 == 4 and s*s == q
        raiz_sup = 2**((r + 3)//4)
        raiz_inf = 2**(r//4)
        assert raiz_inf**4 <= q <= raiz_sup**4
        assert 2*(q-2) - 4*k*k*raiz_sup**3 > q
        assert t//2 - 1 > 6*k
        assert t + 7*raiz_sup**3 + 7 < 3*t//2
        assert (s-1)*(q-t-1-2*raiz_sup*s) > s**3//2
        assert 190 <= raiz_inf//40 and 2*128*80 <= raiz_inf
        assert 1+2*r+2 < s and 4*r+6+2 < raiz_inf//512
        assert 4*2**640 < s**8
        assert q-18 > q+1-k
    print("umbrales j=42..54 verificados")


def comprobar_ventanas():
    # Casos sintéticos. Se introducen cortes extra en P y un hueco de edad
    # en U. Las posiciones de comienzo y fin del bloque no son extremales.
    aleatorio = Random(20261229)
    minimo = 10**6
    for q in (32, 64, 256):
        for _ in range(500):
            U = [0]
            edad = aleatorio.randrange(q-7)
            for i in range(q-7):
                U.append(U[-1] + (1 if i == edad else aleatorio.randrange(20, 50)))
            indices = [i for i in range(len(U)) if i != edad]
            objetivos = [U[i] + aleatorio.randrange(3) for i in indices]
            sobran = set(aleatorio.sample(range(len(objetivos) - 1), 7))
            edad_p = aleatorio.randrange(len(objetivos) - 1)
            parejas = [(a, b, c, d) for j, (a, b, c, d) in enumerate(zip(
                indices, indices[1:], objetivos, objetivos[1:]))
                if b == a+1 and j not in sobran and j != edad_p]
            assert len(parejas) >= q-18
            assert all(abs(U[b]-U[a] - (d-c)) <= 2 for a, b, c, d in parejas)
            minimo = min(minimo, len(parejas) - (q - 18))
    print(f"ventanas sintéticas=1500 excedente mínimo sobre q-18={minimo}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O para conservar las comprobaciones")
    for caso in ((32, 0x25, 8), (64, 0x43, 8), (128, 0x83, 8),
                 (256, 0x11B, 32), (512, 0x211, 32)):
        cuadricula = comprobar_arco(*caso)
        if caso[0] == 32:
            comprobar_orientaciones(cuadricula)
    comprobar_cotas()
    comprobar_ventanas()
    print("Controles finitos correctos. No se construyó el ejemplo asintótico.")
