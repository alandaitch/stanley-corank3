"""Dos cotas para HI con aritmética entera. Ningún humano revisó este texto."""
from math import comb, factorial, isqrt, prod, gcd
import signal


def por_pares(n, q):
    assert n % 2 == 0 and q > 2*n
    inferior = (q - 2*n) ** comb(n, 2)
    superior = factorial(n) * factorial(q)
    for m in range(n - 1, 0, -2):
        superior *= comb(q + 2*m - 2, 2*m - 1) * factorial(m) * factorial(m - 1)
    assert inferior > superior
    print("Pares de filas", n, q, "cociente entero", inferior // superior)


def norma_cuadrada(v):
    return sum(x*x for x in v)


def volumen(k, q):
    """Gram-Schmidt sobre enteros. Cada vector se reduce por su contenido."""
    # Cada columna del triángulo de Pascal es la suma previa de la anterior.
    columna = [1] * (q+k-1)
    ortogonales = []
    numerador, denominador = 1, 1
    for _ in range(k):
        v = columna[:]
        escala = 1
        for base in ortogonales:
            d = norma_cuadrada(base)
            t = sum(x*y for x, y in zip(v, base))
            v = [d*x - t*y for x, y in zip(v, base)]
            escala *= d
            divisor = gcd(escala, *v)
            v = [x // divisor for x in v]
            escala //= divisor
        assert any(v) and all(sum(x*y for x, y in zip(v, w)) == 0 for w in ortogonales)
        ortogonales.append(v)
        numerador *= norma_cuadrada(v)
        denominador *= escala**2
        suma = 0
        for i, x in enumerate(columna):
            columna[i] = suma
            suma += x
    volumen2, resto = divmod(numerador, denominador)
    assert resto == 0
    return volumen2


def por_triangulos(n, q):
    assert n % 2 == 0 and q > 2*(n-2)
    # Se cuenta en forma explícita cada pareja del calendario de rondas.
    pares = set()
    inferior = 1
    vistos = [0]*n
    for r in range(n-1):
        ronda = [(n-1, r)] + [((r+j) % (n-1), (r-j) % (n-1)) for j in range(1, n//2)]
        assert sorted(i for par in ronda for i in par) == list(range(n))
        for i, j in ronda:
            pares.add(tuple(sorted((i, j))))
            inferior *= q - vistos[i] - vistos[j]
            vistos[i] += 1
            vistos[j] += 1
    assert len(pares) == comb(n, 2)
    gram = volumen(n - 1, q)
    asignaciones = prod(i**(n-i) for i in range(1, n))
    cota2 = (factorial(n)*factorial(q)*asignaciones)**2 * comb(q+n-2, n-1) * gram
    assert inferior**2 > cota2
    print("Triángulos", n, q, "bits", gram.bit_length(), "cociente entero", isqrt(inferior**2 // cota2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    signal.alarm(45)
    por_pares(400, 4000)
    por_triangulos(54, 186)
