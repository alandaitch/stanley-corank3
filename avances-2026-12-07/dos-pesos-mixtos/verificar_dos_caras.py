"""Dos proyecciones compatibles para bolsas de cuatro a siete puntos.
Se admiten a lo sumo seis ternas por bolsa.

Los enteros que representan conjuntos usan un bit por punto, con pesos
no decrecientes al aumentar el índice. Solo se usa la biblioteca estándar.
"""
from functools import cache
from itertools import combinations, permutations


def sistemas(n):
    ternas = [sum(1 << j for j in t) for t in combinations(range(n), 3)]

    def recorrer(elegidas, opciones):
        yield elegidas
        if len(elegidas) == 6:
            return
        for i, t in enumerate(opciones):
            resto = [u for u in opciones[i+1:] if (u & t).bit_count() <= 1]
            yield from recorrer(elegidas + (t,), resto)

    yield from recorrer((), ternas)


def verificar(n):
    total = (1 << n) - 1

    @cache
    def domina(a, b):
        """Masa(a) <= masa(b) para cualquier elección ordenada de pesos."""
        return all((a >> i).bit_count() <= (b >> i).bit_count()
                   for i in range(n))

    @cache
    def palabras(anteriores, parejas):
        usadas = sum(parejas)
        sueltas = tuple(1 << i for i in range(n)
                        if (anteriores ^ usadas) & (1 << i))
        bloques = parejas + sueltas
        return tuple(tuple(sum(p[:j]) for j in range(len(p)+1))
                     for p in permutations(bloques))

    @cache
    def sirve(vieja, nueva, centro):
        return all(any(domina(a, b) and domina(b, a | centro) for b in nueva)
                   for a in vieja)

    def dos_caras(ternas, inicio, salida):
        @cache
        def buscar(puestos, centro, vieja):
            if puestos == total:
                return True
            for i in range(n):
                nuevo = 1 << i
                if puestos & nuevo:
                    continue
                todos = puestos | nuevo
                if todos == total and not (nuevo & salida):
                    continue
                parejas = tuple(t ^ nuevo for t in ternas
                                if t & nuevo and (t | todos) == todos)
                for fila in palabras(puestos, parejas):
                    if todos == total and (fila[-2] & salida):
                        continue
                    if vieja and not sirve(vieja, fila, centro):
                        continue
                    if buscar(todos, nuevo, fila):
                        return True
            return False

        # Los dos primeros puntos tienen filas vacía y de un solo bloque.
        return buscar(inicio, 0, ())

    pares = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    cuenta = casos = inversos = 0
    for ternas in sistemas(n):
        cuenta += 1
        for a, b in combinations(pares, 2):
            if a & b:
                continue
            casos += 1
            if not dos_caras(ternas, a, b):
                inversos += 1
                if not dos_caras(ternas, b, a):
                    raise AssertionError((n, ternas, a, b))
    print(n, "puntos,", cuenta, "sistemas,", casos,
          "casos,", inversos, "en el segundo orden.")


if __name__ == "__main__":
    for tamano in (4, 5, 6, 7):
        verificar(tamano)
