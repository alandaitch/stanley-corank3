"""Control independiente del argumento de los tres soportes, Python 3.10+."""
from itertools import product
from platform import python_version


def grupos(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask


def familias(k, q):
    # Matriz ortogonal sobre F_q para q primo y k <= q+1.
    def punto(i, t):
        return 1 << (q*i+t)
    r = [sum(punto(i, t) for t in range(q)) for i in range(k)]
    trans = [sum(punto(i, (x+i*y) % q if i < q else y)
                 for i in range(k)) for x, y in product(range(q), repeat=2)]
    for i, j in product(range(k), repeat=2):
        if i < j:
            pairs = {(t & r[i], t & r[j]) for t in trans}
            assert len(pairs) == q*q
            assert all(x.bit_count() == y.bit_count() == 1 for x, y in pairs)
    return r, trans


def control(k, q, h):
    rayos, trans = familias(k, q)
    a, b = sum(rayos[:h]), sum(rayos[h:])
    todo = a | b
    rectas = rayos + trans

    def admite(r, s, t):
        # Busca ternas sin recta tricolor.
        return r and s and t and all(not (l & r and l & s and l & t)
                                     for l in rectas)

    def salidas(primero, segundo, borrado, activo):
        # La caja hija tiene una parte fuera del segundo lado
        # y otra fuera de W, que en este soporte solo puede estar en activo.
        soporte = todo ^ borrado
        assert soporte & primero and soporte & segundo
        return sum(bool(admite(x, y, soporte ^ x ^ y))
                   for x in grupos(primero & soporte) for y in grupos(activo))

    candidatas = revisadas = posibles = 0
    for u in grupos(a):
        # Para cada u no vacío, las parejas con el primer punto de u
        # obligan a v a ser unión de los rastros de las transversales
        # por ese punto. Aun así, se consideran todas las v en el caso q=3.
        if q == 3:
            opciones = grupos(b)
        else:
            t = [l & b for l in trans if l & (u & -u)]
            assert sum(t) == b and len(t) == q
            opciones = (sum(x for i, x in enumerate(t) if 1 << i & m)
                        for m in range(1, 1 << q))
        for v in opciones:
            revisadas += 1
            w = todo ^ u ^ v
            if not admite(u, v, w):
                continue
            candidatas += 1
            assert len({((u | v) & r).bit_count() for r in rayos}) == 1
            posibles += salidas(a, b, u, v)
            posibles += salidas(b, a, v, u)
    print(k, q, h, revisadas, candidatas, posibles)
    assert candidatas and not posibles


if __name__ == '__main__':
    assert __debug__
    print('Python', python_version())
    print('rayos orden rayos_A examinadas admisibles hijas_que_evitan_W_y_el_lado')
    control(4, 3, 2)
    control(4, 5, 2)
    control(5, 5, 2)
