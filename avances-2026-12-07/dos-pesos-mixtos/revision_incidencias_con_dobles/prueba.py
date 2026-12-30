"""Control independiente de INCIDENCIAS_CON_DOBLES. Usar sin -O."""

from collections import Counter
from functools import cache
from itertools import product


def lineas(restante, minimo=2, anterior=()):
    if len(anterior) >= 2:
        yield anterior
    for w in range(minimo, restante + 1):
        yield from lineas(restante-w, w, anterior + (w,))


def diferencias():
    n = 0
    for pesos in lineas(24):
        w = sum(pesos)
        q = [0]*(w+2)
        resto = w
        for a in pesos[:-1]:
            resto -= a
            u, v = sorted((a, resto))
            h = [0]*(w+2)
            for i in range(a):
                for j in range(resto):
                    h[i+j] += 1
                    q[i+j] += 1
            for j in range(2, w+1):
                d = (j+1)*h[j-1] - j*h[j]
                assert d >= 0 and (d > 0) == (u <= j < u+v)
        assert q[1] == 2*q[0]
        for j in range(w+1):
            e = sum(a >= j+2 for a in pesos)
            if j >= 1:
                assert q[j] >= e
            assert q[j] == max(0, w-1-j) - sum(max(0, a-1-j) for a in pesos)
            assert q[j]-q[j+1] == int(w >= j+2)-e
            if j >= 1:
                assert q[j-1] >= 2*q[j] - 3*q[j+1]
        n += 1
    print("Listas de pesos de masa hasta 24", n)


def edades(marcas, x0, x1, y0, y1):
    """Calcular hacia atrás desde el borde superior derecho."""
    v = {}
    infinito = (x1-x0+1)*(y1-y0+1)
    for x in reversed(range(x0, x1+1)):
        for y in reversed(range(y0, y1+1)):
            if (x, y) in marcas:
                v[x, y] = 0
            else:
                v[x, y] = 1 + min(v.get((x+1, y), infinito),
                                  v.get((x, y+1), infinito))
            assert v[x, y] < infinito
    assert marcas <= v.keys()
    for x, y in marcas:
        assert (x+1, y) not in marcas and (x, y+1) not in marcas
        assert (x+1, y-1) not in marcas
    return v


def isla(l, b, salto=None):
    """Pegar un triángulo o una diagonal en un cuadrado con fondo par."""
    r = l + 10
    n = 2*((r+2*b+10)//2)
    intervalo = range(-n, n+1)
    plano = list(product(intervalo, repeat=2))
    marcas = {(x, y) for x, y in plano if x % 2 == y % 2 == 0
              and max(abs(x), abs(y)) > r+2}
    if salto is None:
        marcas.update((x, l-x) for x in range(0, l+1, 2))
        for y in range(1, l-1, 2):
            marcas.add((-1, y))
            marcas.add((y, -1))
        def protegido(x, y):
            return min(x, y) >= 0 and x+y < l
    else:
        s = sum(salto)
        inicios = {0, salto[0] % s}
        marcas.update((x, y) for x, y in plano if max(abs(x), abs(y)) <= r
                      and (x-y) % s in inicios)
        def protegido(x, y):
            return False

    # Calcular el conjunto cubierto sin usar el algoritmo de edades.
    pasos = [(i, j) for i in range(b+1) for j in range(b+1-i)]
    tapado = {(x-i, y-j) for x, y in marcas for i, j in pasos}
    for x, y in plano:
        if (x, y) in tapado or protegido(x, y):
            continue
        assert not protegido(x+1, y+1)
        assert (x+1, y+1) not in marcas
        marcas.add((x+1, y+1))
        tapado.update((x+1-i, y+1-j) for i, j in pasos)
    v = edades(marcas, -n, n, -n, n)
    for (x, y), d in v.items():
        if max(abs(x), abs(y)) > n-4:
            assert d == x % 2 + y % 2
        if protegido(x, y):
            assert d == l-x-y
        else:
            assert d <= b
    h = Counter(v.values())
    if salto is None:
        assert max(h) == l
        for j in range(4, l+1):
            assert h[j] == l+1-j
        return None
    marcas.remove((0, 0))
    z = Counter(edades(marcas, -n, n, -n, n).values())
    assert max(z) <= b
    z.subtract(h)
    return z


def islas():
    for l in range(4, 42):
        isla(l, 3)
    for i in range(3, 11):
        base = isla(2*i+2, i, (2*i-1,))
        mixto = isla(2*i+2, i, (2*i-2, 2*i-1))
        mixto.subtract(base)
        assert mixto == Counter({i-1: 1, i: -1})
        assert base == Counter({0:-1, 1:-2, 2:-1, i:4})
    print("Triángulos de 4 a 41. Islas diagonales de 3 a 10.")


DIBUJOS = {
    (5, 5): "14/3/2/14/-",
    (5, 7): "14/3/1/4/2/14/-",
    (5, 8): "14/3/2/14/3/2/14/-",
    (5, 9): "14/3/2/14/3/1/4/13/-",
    (7, 7): "136/5/14/36/2/146/-",
    (7, 8): "136/5/14/36/15/4/136/-",
    (7, 9): "136/5/13/6/25/14/6/135/-",
    (8, 9): "147/36/2/147/36/1/47/136/-",
}
AUMENTO = "147/36/25/147/36/25/147/-"


def descifrar(dibujo):
    return {(int(i), j) for j, fila in enumerate(reversed(dibujo.split("/")))
            for i in fila if i != "-"}


def mover(t, dx, dy):
    return {(x+dx, y+dy) for x, y in t}


@cache
def rect(a, b):
    if a > b:
        return {(y, x) for x, y in rect(b, a)}
    if a % 2 == b % 2 == 0:
        return set(product(range(1, a, 2), range(1, b, 2)))
    if a == b == 3:
        return {(1, 1), (2, 2)}
    if a % 3 == b % 3 == 0:
        return set().union(*(mover(rect(3, 3), i, j) for i in range(0, a, 3)
                             for j in range(0, b, 3)))
    if (a, b) in DIBUJOS:
        return descifrar(DIBUJOS[a, b])
    if b >= 10:
        return rect(a, 5) | mover(rect(a, b-5), 0, 5)
    if a == 6 or b == 6:
        if a == 6:
            c = 3 if b % 2 else 2
            return rect(6, c) | mover(rect(6, b-c), 0, c)
        if a == 5:
            return rect(2, 6) | mover(rect(3, 6), 2, 0)
    raise ValueError((a, b))


def validar(ancho, alto, marcas):
    assert min(min(x, y) for x, y in marcas) >= 1
    d = edades(marcas, 0, ancho-1, 0, alto-1)
    assert max(d.values()) == 2
    assert list(d.values()).count(1) == 2*len(marcas)


def bloques():
    casos = 0
    for a, b in product(range(5, 36), repeat=2):
        validar(a, b, rect(a, b))
        casos += 1
    abajo = set().union(*(mover(rect(3, 3), i, j)
                          for i, j in product([0, 3], repeat=2)))
    arriba = descifrar(AUMENTO)
    validar(6, 6, abajo)
    validar(8, 8, arriba)
    assert len(abajo) == len(rect(6, 6))-1 and len(arriba) == len(rect(8, 8))+1
    for n, opcion in [(6, abajo), (8, arriba)]:
        total = n + 12
        m = {(x, y) for x, y in rect(total, total)
             if not (6 <= x < 6+n and 6 <= y < 6+n)}
        validar(total, total, m | mover(opcion, 6, 6))
    print("Rectángulos de edad dos", casos, "y ambos cambios unitarios.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    diferencias()
    islas()
    bloques()
