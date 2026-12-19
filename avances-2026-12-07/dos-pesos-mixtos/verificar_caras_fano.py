"""Dos caras para el plano de Fano. Solo biblioteca estándar."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations


def planos():
    ternas = [sum(1 << j for j in t) for t in combinations(range(7), 3)]

    def recorrer(elegidas, opciones):
        if len(elegidas) == 7:
            yield elegidas
            return
        for i, t in enumerate(opciones):
            resto = [u for u in opciones[i+1:] if (u & t).bit_count() <= 1]
            yield from recorrer(elegidas + (t,), resto)

    yield from recorrer((), ternas)


def verificar(n, sistemas):
    total = (1 << n) - 1

    @cache
    def domina(a, b):
        return all((a >> i).bit_count() <= (b >> i).bit_count()
                   for i in range(n))

    @cache
    def palabras(anteriores, parejas):
        libres = anteriores ^ sum(parejas)
        sueltas = tuple(1 << i for i in range(n) if libres & (1 << i))
        return tuple(tuple(sum(p[:j]) for j in range(len(p)+1))
                     for p in permutations(parejas + sueltas))

    @cache
    def sirve(vieja, nueva, centro):
        return all(any(domina(a, b) and domina(b, a | centro) for b in nueva)
                   for a in vieja)

    @cache
    def terminal(vieja, centro, par):
        # Solo importan los cortes propios. Se incluye también el cero.
        return any(sirve(vieja[:-1], w, centro)
                   for w in palabras(total ^ par, ()))

    @cache
    def opciones(par, corte, techo):
        """Un bit por posible orden del complemento del par."""
        bits = 0
        for i, w in enumerate(palabras(total ^ par, ())):
            if any(domina(corte, a) and domina(a, techo) for a in w):
                bits |= (1 << i)
        return bits

    def busca(ternas, inicio, salida, espesor_vertical):
        @cache
        def extender(puestos, centro, vieja, posibles_x, posibles_z):
            if puestos == total:
                return True
            for i in range(n):
                nuevo = 1 << i
                if puestos & nuevo:
                    continue
                todos = puestos | nuevo
                parejas = tuple(t ^ nuevo for t in ternas
                                if t & nuevo and (t | todos) == todos)
                for fila in palabras(puestos, parejas):
                    if vieja and not sirve(vieja, fila, centro):
                        continue
                    px, pz = posibles_x, posibles_z
                    if espesor_vertical:
                        if len(fila) > 2:
                            px &= opciones(inicio, fila[-2], puestos)
                            pz &= opciones(salida, puestos ^ fila[1], puestos)
                            if not px or not pz:
                                continue
                    elif todos == total and not terminal(fila, nuevo, salida):
                        continue
                    if extender(todos, nuevo, fila, px, pz):
                        return True
            return False

        # -1 tiene todos los bits encendidos para efectuar intersecciones.
        return extender(0 if espesor_vertical else inicio, 0, (), -1, -1)

    pares = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    cuenta = 0
    casos = Counter()
    for ternas in sistemas:
        cuenta += 1
        for a, b in combinations(pares, 2):
            if a & b:
                continue
            if busca(ternas, a, b, False):
                casos["primer sentido"] += 1
            elif busca(ternas, b, a, False):
                casos["segundo sentido"] += 1
            elif busca(ternas, a, b, True):
                casos["espesor vertical"] += 1
            else:
                raise AssertionError((n, ternas, a, b))
    print(n, "puntos,", cuenta, "sistemas,", casos.total(), "casos.", casos)


if __name__ == "__main__":
    verificar(7, planos())
