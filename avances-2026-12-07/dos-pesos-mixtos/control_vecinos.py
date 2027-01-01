"""Comprobá las cotas por recurrencia hasta el rango y corrango indicados."""

from math import comb


def colores(c, tope):
    """Contá monomios según su grado y su color."""
    q = c + 1
    tabla = [[0] * q for _ in range(tope + 1)]
    tabla[0][0] = 1
    for i in range(c):
        for grado in range(1, tope + 1):
            for s in range(q):
                tabla[grado][s] += tabla[grado - 1][(s - i) % q]
    return tabla


def controlar(c, r, anterior, actual):
    n = c + r
    q = c + 1
    p = comb(n - 2, r - 1)
    total = comb(n - 1, r)
    assert sum(anterior) == p and sum(actual) == total

    # Las dos cotas superiores de L crecen con rho o quedan constantes.
    a = comb(n, c - 1)
    b = comb(n, r - 1)
    tope = 0 if r == 1 else 1
    if r >= 3:
        tope = comb(n, r - 3) // comb(r - 1, 2)
    rho = min(tope, a // comb(q, 2), b)
    l_max = min(
        (a - comb(q, 2) * rho) // c,
        (b - rho) // r,
    ) + (c - 1) * rho

    assert rho <= (p + c) // q <= max(anterior)
    if r >= 2:
        assert l_max <= total // 2
    for t, cantidad in enumerate(actual):
        assert q * cantidad <= 2 * total
        dos = cantidad + actual[t - 1]
        if r >= 2:
            assert dos <= (total + 1) // 2
        assert l_max + dos <= total


def main():
    casos = 0
    residuos = 0
    for c in range(3, 65):
        tabla = colores(c, 64)
        for r in range(1, 65):
            controlar(c, r, tabla[r - 1], tabla[r])
            casos += 1
            residuos += c + 1
    print("Corrangos de 3 a 64. Rangos de 1 a 64.")
    print(f"{casos} pares de parámetros. {residuos} residuos. Sin discrepancias.")


if __name__ == "__main__":
    main()
