"""Verificación de transiciones y esquemas con enteros, sin bibliotecas externas."""
from functools import cache
from itertools import (accumulate, combinations, combinations_with_replacement,
                       permutations, product)


def cortes(g):
    return tuple(accumulate(g, initial=0))


def zonas(b, destino):
    """Enteros excluidos, midiendo desde el extremo que recibe el núcleo."""
    prohibidos = set()
    for p, h in zip(cortes(destino), destino):
        prohibidos.update(range(p + 1, p + h - b))
    return frozenset(prohibidos)


@cache
def ordenar(huecos, fuera):
    """Retirar el último hueco del multiconjunto."""
    if not huecos:
        return ()
    if sum(huecos) in fuera:
        return None
    for i, h in enumerate(huecos):
        if i and h == huecos[i - 1]:
            continue
        resto = ordenar(huecos[:i] + huecos[i + 1:], fuera)
        if resto is not None:
            return resto + (h,)
    return None


def palabras(n):
    for sep in product((0, 1), repeat=n - 1):
        c = [0] + [i for i, bit in enumerate(sep, 1) if bit] + [n]
        yield tuple(y - x for x, y in zip(c, c[1:]))


def directas(m, b, destino, exterior, interno, reflejar):
    """Permutar y verificar por inclusión directa, con ambas orientaciones."""
    d = cortes(destino[::-1] if reflejar else destino)
    desplazamiento = sum(exterior)
    z, t = interno
    z += desplazamiento
    t += desplazamiento
    if reflejar:
        z, t = m - t, m - z
    if not any(z <= y <= t + b for y in d):
        return False
    for orden in permutations(exterior):
        prev = cortes(orden)
        if reflejar:
            prev = (m - x for x in prev)
        if all(any(x <= y <= x + b for y in d) for x in prev):
            return True
    return False


@cache
def reservas(g, fuera):
    # Las posiciones prohibidas dan las zonas como componentes de enteros.
    posiciones = []
    for x in sorted(fuera):
        if posiciones and posiciones[-1][1] == x:
            posiciones[-1][1] += 1
        else:
            posiciones.append([x - 1, x + 1])
    if not posiciones:
        return True
    vale = False
    for orden in set(permutations(g)):
        for indices in combinations(range(len(g)), len(posiciones)):
            r = tuple(orden[i] for i in indices)
            libres = tuple(v for i, v in enumerate(orden) if i not in indices)
            a = cortes(libres)
            t = tuple(x - u for (x, _), u in zip(posiciones, cortes(r)))
            assert all(x < y for x, y in zip(t, t[1:]))
            presupuestos = tuple(h - (y - x) for h, (x, y) in zip(r, posiciones))
            pasa = all(max(v for v in a if v <= u) >= u - b
                       for u, b in zip(t, presupuestos))
            margen = min(presupuestos)
            if margen >= 0 and max(libres, default=0) <= margen + 1:
                if sum(libres) >= t[-1] - margen:
                    assert pasa
            vale |= pasa
    return vale


def general():
    consultas = posibles = robustos = 0
    for b, m in product(range(1, 5), range(1, 8)):
        for dest in palabras(m + b):
            fuera = zonas(b, dest)
            for k in range(5):
                for g in combinations_with_replacement(range(1, b + 2), k):
                    z = sum(g)
                    if z > m:
                        continue
                    orden = ordenar(g, fuera)
                    if orden is not None:
                        assert not fuera.intersection(cortes(orden))
                    # (0,0) no impone nada extra al extremo de unión.
                    estados = [(0, 0)] + list(combinations_with_replacement(
                        range(1, m - z), 2))
                    todas = True
                    for p, q in estados:
                        vale = orden is not None and any(
                            x not in fuera for x in range(z + p, z + q + 1))
                        for reflejar in (False, True):
                            assert vale == directas(m, b, dest, g, (p, q), reflejar)
                        consultas += 1
                        posibles += vale
                        todas &= vale
                    # Robustez frente a toda lista formal en la parte que sale.
                    assert todas == (orden is not None and z > max(fuera, default=-1))
                    assert todas == reservas(g, fuera)
                    robustos += todas
    print("Consultas en ambos sentidos", consultas, "compatibles", posibles,
          "robustos por exterior y destino", robustos)


def presupuestos():
    n = positivos = 0
    for b in range(2, 8):
        for h in range(b + 2, 2 * b + 2):
            for r in range(h - b, b + 2):
                libre = r - (h - b)
                t = h - r
                for bits in range(1, 1 << (b + 2)):
                    f = [j for j in range(b + 2) if (bits >> j) & 1]
                    for siguiente in range(b):
                        n += 1
                        # Unión entera desde el origen del presupuesto.
                        cubre = set()
                        for u in f:
                            cubre.update(range(u, u + siguiente + 1))
                        techo = next((e - 1 for e in range(libre + 1)
                                      if t + e not in cubre), libre)
                        for e in range(libre + 1):
                            # Ventanas individuales de cada candidato a relleno.
                            exito = any(0 <= e + h - r - u <= siguiente for u in f)
                            if e <= techo:
                                assert exito
                            if e == techo + 1:
                                assert not exito
                        positivos += techo >= 0
    print("Presupuestos", n, "admisibles desde cero", positivos)
    # Ejemplo con dos zonas, presupuestos respectivos 0 y 1.
    assert zonas(4, (7, 6)) == {1, 2, 8}
    assert not zonas(4, (7, 6)).intersection(cortes((3, 3, 3)))


def rangos():
    n = 0
    for c in range(1, 31):
        techo = (3 * c + 1) // 2
        for b in range(techo, 2 * c - 1):
            for r, h, z in product({techo, b}, {b + 2, 2 * c}, {(c + 1) // 2, c + 1}):
                assert h - b + c <= r <= b and 0 < h - r <= z
                for e in range(c + 1):
                    assert e + h - b <= r
                    assert any(0 <= e + h - r - u <= c for u in (0, z))
                    n += 1
    print("Estados de los extremos del corolario de Q", n)
    consultados = 0
    for c, m in product(range(1, 10), range(9)):
        for tupla in combinations_with_replacement(range(1, c + 1), m):
            grupos = []
            suma = 0
            for x in tupla:
                if 2 * x >= c:
                    grupos.append(x)
                else:
                    suma += x
                    if 2 * suma >= c:
                        grupos.append(suma)
                        suma = 0
            assert all(c <= 2 * g <= 2 * c for g in grupos)
            assert len(grupos) >= sum(tupla) // c
            consultados += 1
    print("Agrupaciones de sueltas", consultados)


def geometria(a, parejas):
    assert len(a) <= 12 and tuple(sorted(a)) == a
    ternas = [set(g) | {i} for i, fila in parejas.items() for g in fila]
    assert all(len(t) == 3 for t in ternas)
    assert all(len(t & u) <= 1 for t, u in combinations(ternas, 2))
    interno = {}
    exterior = {}
    rayos = {}
    for i in range(1, len(a)):
        sueltas = set(range(i))
        masas = []
        for t in ternas:
            if i in t and max(t) == i:
                sueltas -= t
                masas.append(sum(a[j] for j in t if j < i))
        masas.extend(a[j] for j in sorted(sueltas))
        rayos[i] = sorted(masas)
        interno[i] = tuple(h for h in masas if h > a[i - 1] + 1)
        exterior[i] = tuple(sorted(h for h in masas if h <= a[i - 1] + 1))
    for i in range(1, len(a) - 1):
        bloqueadas = zonas(a[i], interno[i + 1])
        orden = ordenar(exterior[i], bloqueadas)
        assert orden is not None
        exterior[i] = orden
        assert not bloqueadas.intersection(cortes(orden + interno[i][::-1]))
    for inicio in (0, 1):
        anterior = ()
        for i in range(1, len(a)):
            f = interno[i] + exterior[i][::-1]
            if i % 2 == inicio:
                f = f[::-1]
            assert sorted(f) == rayos[i]
            nueva = cortes(f)
            assert nueva[-1] == sum(a[:i])
            for x in anterior[1:-1]:
                assert any(x <= y <= x + a[i - 1] for y in nueva[1:-1])
            anterior = nueva
    return [(i, interno[i]) for i in interno if interno[i]]


def ejemplos():
    base = {8: [(0, 1), (2, 3)], 9: [(4, 5), (6, 7)]}
    for extra in ({10: [(1, 2)], 11: [(0, 4), (3, 6)]},
                  {10: [(1, 4)], 11: [(0, 2), (5, 6)]}):
        print("Ocho viejos", geometria(tuple(range(13, 25)), base | extra))
    q = (10, 20, 20, 20, 20) + tuple(range(30, 37))
    print("Cinco viejos", geometria(q, {
        5: [(0, 1)], 7: [(0, 2)], 8: [(1, 2), (3, 4)],
        9: [(1, 3), (2, 4)], 10: [(1, 4), (2, 3)], 11: [(0, 4)]}))


if __name__ == "__main__":
    assert __debug__
    ejemplos()
    general()
    presupuestos()
    rangos()
