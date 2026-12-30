"""Pruebas independientes de PARCHES_CON_DOBLES. Python 3.10+, sin -O."""

from random import Random


def dilata(v, w):
    """Avanzar un paso en el toro de ancho w, empaquetado por filas."""
    mask = (1 << w) - 1
    return tuple(u | (u >> 1) | ((u & 1) << (w-1)) | v[(i+1) % len(v)]
                 for i, u in enumerate(v) if not u & ~mask)


def toro(v, w):
    assert any(v)
    h, n = [], 0
    while n < len(v)*w:
        c = sum(u.bit_count() for u in v)
        assert c > n
        h.append(c - n)
        n = c
        v = dilata(v, w)
    return h


def monotono(v):
    assert all((j+2)*a >= (j+1)*b for j, (a, b) in enumerate(zip(v, v[1:])))


def monotonia():
    casos = 0
    for m in range(1, 1 << 16):
        p = tuple((m >> j) & 15 for j in range(0, 16, 4))
        monotono(toro(p, 4))
        casos += 1
    print("Toros de cuatro por cuatro", casos)


def resta(b, v, u):
    assert len(v) <= b+1 and len(u) <= b+1
    return [a-c for a, c in zip(v + [0]*(b+1-len(v)), u + [0]*(b+1-len(u)))]


def cambios(i, mixto):
    salto = 4*i-3 if mixto else 2*i-1
    diagonales = {0, 2*i-2} if mixto else {0}
    lado = 4*salto
    m = [sum(1 << x for x in range(lado) if (x-y) % salto in diagonales)
         for y in range(lado)]
    u = toro(m, lado)
    m[0] ^= 1
    v = toro(m, lado)
    assert u[1] == 2*u[0] and v[1] == 2*v[0]
    assert len(v) == i+1
    esperado = [-1, -2, -1] + [0]*(i-2)
    esperado[i] += 4
    if mixto:
        esperado[i-1] += 1
        esperado[i] -= 1
    assert resta(i, v, u) == esperado
    return esperado


def generadores():
    aleatorio = Random(613)
    comun = cambios(2, False)
    operaciones = 0
    for b in range(3, 26):
        a, c = cambios(b, False), cambios(b, True)
        assert resta(b, c, a) == [0]*(b-1) + [1, -1]
        for _ in range(60):
            v = [aleatorio.randint(-10**6, 10**6) for _ in range(b+1)]
            v[1] = 2*v[0]
            v[2] -= sum(v)
            limite = 10*(b+1)**2*max(map(abs, v))
            n = abs(v[0])
            v[:3] = [x+v[0]*y for x, y in zip(v[:3], comun)]
            for i in reversed(range(3, b+1)):
                n += 2*abs(v[i])
                v[i-1] += v[i]
                v[i] = 0
            assert not any(v) and n <= limite
            operaciones += 1
    print("Saltos uniformes 2 a 25. Alternados 3 a 25.")
    print("Vectores enteros corregidos", operaciones)


def rectangulo(a, c, b):
    return [max(0, min(a, c, i+1, a+c-1-i)) for i in range(b+2)]


def umbral():
    interior = cara = 0
    for b in range(3, 81):
        ciclo = [1] + [2]*b
        for d in range(2, b+1):
            bajo = rectangulo(2, d, b)
            for a in range(2, 1 + (b+2)//2):
                c = b+2-a
                alto = rectangulo(a, c, b)
                monotono(alto)
                q = [x+y for x, y in zip(bajo, alto)]
                if a <= d+2:
                    caidas = [x-y for x, y in zip(alto, alto[1:])]
                    assert all(v >= 0 for v in caidas[d+1:])
                    assert min(caidas[-2:]) > 0
                    interior += 1
                else:
                    j = d+1
                    assert (j+2)*q[j] == (j+1)*q[j+1]
                    assert (j+2)*ciclo[j] > (j+1)*ciclo[j+1]
                    cara += 1
    print("Criterio de sumas parciales", interior, "caras", cara)


def finito(tabla, marcas):
    v = list(marcas)
    d = [0]*len(v)
    h = []
    while any(v):
        h.append(sum(z.bit_count() for z in v))
        d = [x | y for x, y in zip(v, d)]
        v = [((x >> 1) | y) & s & ~z for x, y, s, z in
             zip(v, v[1:] + [0], tabla, d)]
    assert d == tabla
    return h


def dilatar_borde(tabla, sitios, r):
    u = sitios[:]
    for _ in range(r):
        w = [x | (x << 1) | (x >> 1) for x in u]
        u = [(a | b | c) & m for a, b, c, m in zip([0]+w, w, w[1:]+[0], tabla)]
    return u


def pegado(b):
    """Usar distancias de Chebyshev por dilataciones binarias."""
    anchos = [1080]*320 + [1020]*40
    tabla = [(1 << a)-1 for a in anchos]
    # Dejar dos defectos y un hueco con edades altas lejos del borde.
    base = [(m//3)*2 if y % 2 else 0 for y, m in enumerate(tabla)]
    base[191] |= 1 << 40
    base[210] |= 1
    for y in range(230, 244):
        base[y] &= ~(((1 << 14)-1) << 700)
    p = finito(tabla, base)
    assert 2*p[0] > p[1] and len(p) > b+2
    # Cubrir explícitamente las vecindades de todos los defectos preexistentes.
    cortes = sum(1 << x for x in [359, 360, 719, 720])
    s = []
    for y, m in enumerate(tabla):
        z = (m ^ (m >> 1)) | 1 | cortes
        if y in (0, 319, 320, 359):
            z = m
        if 188 <= y <= 194:
            z |= 255 << 37
        if 227 <= y <= 246:
            z |= ((1 << 20)-1) << 697
        s.append(z)
    l = 10*(b+2)
    cerca = dilatar_borde(tabla, s, l)
    fuera = dilatar_borde(tabla, cerca, 2)
    m = []
    for y, ancho in enumerate(anchos):
        z = sum(1 << x for x in range(ancho)
                if (x < 360 and x % 2 == 0 and y % 3 == 0)
                or (360 <= x < 720 and x % 2 == 0 and y % (b-1) == 0)
                or (720 <= x and (x-y) % (2*b-1) == 0))
        m.append((base[y] & cerca[y]) | (z & ~fuera[y]))
    cubierto = m[:]
    for _ in range(b):
        cubierto = [(x | (x >> 1) | y) & t for x, y, t in
                    zip(cubierto, cubierto[1:]+[0], tabla)]
    reparadas = 0
    for y, t in enumerate(tabla):
        u = t & ~cubierto[y] & ~s[y]
        while u:
            x = (u & -u).bit_length()-1
            u &= u-1
            if any((m[y+j] >> x) & ((1 << (b-j+1))-1) for j in range(b+1)):
                continue
            m[y+1] |= 1 << (x+1)
            reparadas += 1
    q = finito(tabla, m)
    assert 2*p[0]-p[1] == 2*q[0]-q[1] and p[b+1:] == q[b+1:]
    assert p != q and reparadas > 0
    origen = (160//(b-1))*(b-1)
    x = 160 + 750//(2*b-1)*(2*b-1)
    excluir = dilatar_borde(tabla, s, l+3+3*(b+2))
    for i, j in ((204, 151), (510, origen), (x, 160)):
        assert not ((excluir[j] >> i) & 1)
    m[151] |= 1 << 204
    a = finito(tabla, m)
    assert a[0]-q[0] == a[1]-q[1] == 1 and a[b+1:] == q[b+1:]
    m[origen] ^= 1 << 510
    h = finito(tabla, m)
    assert h[b+1] == a[b+1]+1 and h[b+2:] == a[b+2:]
    assert 2*h[0]-h[1] == 2*a[0]-a[1]
    m[160] ^= 1 << x
    t = finito(tabla, m)
    assert t[b+1:] == h[b+1:]
    assert resta(b, t[:b+1], h[:b+1]) == cambios(b, False)
    print("Pegado", b, "área", sum(p), "reparaciones", reparadas,
          "déficit", 2*p[0]-p[1], "edades altas", sum(p[b+1:]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    monotonia()
    generadores()
    umbral()
    for n in range(3, 8):
        pegado(n)
    print("Sin discrepancias.")
