"""Control independiente de la pérdida con unitarios. Ejecutar sin -O."""
import sys
from collections import Counter


def particiones(n, minimo=1):
    if n == 0:
        yield ()
    for a in range(minimo, n + 1):
        for p in particiones(n - a, a):
            yield (a,) + p


def ordenar(p, primero):
    r = list(p)
    r.remove(primero)
    pares = [a for a in r if a % 2 == 0]
    impares = [a for a in r if a % 2 != 0]
    if sum(p) % 2 == 0:
        return [primero] + (impares + pares if primero % 2 else pares + impares)
    lista = [primero] + pares
    while impares:
        lista.append(impares.pop(0 if sum(lista) % 2 else -1))
    return lista


def controlar(p, primero):
    g = ordenar(p, primero)
    assert g[0] == primero and sorted(g) == list(p)
    area = sum(a * b for i, a in enumerate(p) for b in p[:i])
    alto = sum(p)
    columnas = []
    for ancho in g:
        alto -= ancho
        columnas.extend([alto] * ancho)
    assert sum(columnas) == area
    cuadrados = sum(v // 2 for v in columnas[1::2])
    perdida = area - 4 * cuadrados
    q = area // 6 if len(p) >= 4 else 0
    assert cuadrados >= q
    if len(p) >= 4:
        assert 2 * perdida <= 2 * sum(p) + len(p) - 2
        assert area - 4 * q - perdida > -4
    return cuadrados == q


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    cuenta = Counter()
    for total in range(1, 31):
        for p in particiones(total):
            cuenta["particiones"] += 1
            for primero in sorted(set(p)):
                cuenta["prescripciones"] += 1
                if controlar(p, primero):
                    cuenta["igualdades"] += 1
    print("Masas totales de 1 a 30. Todo primer valor distinto.")
    for nombre in sorted(cuenta):
        print(nombre, cuenta[nombre])
