"""Controles de GMIX. Python 3 con aserciones y sin dependencias."""
from collections import Counter, defaultdict


def escalera(q, s):
    return {(j * s, (q - j) * s) for j in range(1, q)}


def cabe(x, y, q, s):
    return x + y + (-y) % s <= q * s


def nuevo_rayo(q, d, c, nucleo):
    """Sitios frescos de las filas de DMREX1, sin ajuste de último índice."""
    assert d >= ((q + 1) // 2 - 1) * c
    sitios = {(x, y, z + q * c) for x, y, z in nucleo}
    for t in range(q):
        for j in range(1, q + 1):
            izq = j <= q // 2
            k = j if izq else q + 1 - j
            x = k * d
            if t + k > q:
                x += (t + k - q) * c - d
            y = q * d + t * c - x
            sitios.add((x, y, (q - t) * c) if izq else (y, x, (q - t) * c))
    assert len(sitios) == len(nucleo) + q * q - 1
    return sitios


def giro(q, d, c, p, nucleo):
    s = d + c
    u = q - p
    l = max((z for x, y, z in nucleo), default=0)
    assert d >= c and (q + 1) // 2 <= p < q and p * c <= s
    assert l + u * c <= d or (q >= 4 and d <= u * c and l + u * c <= s)
    assert all(cabe(x, y, q, d) for x, y, z in nucleo)
    sitios = nuevo_rayo(q, d, c, nucleo)
    corte = p * c
    fijos = {(x, y, z) for x, y, z in sitios if z <= corte}
    moviles = {(x, z - corte, y + corte) for x, y, z in sitios if z > corte}
    borde = {(x, y) for x, y, z in fijos if z == corte}
    for r in (sitios, moviles):
        for x, y, z in r:
            if z > corte:
                assert any(x <= a and y <= b for a, b in borde)
    nuevos = fijos | moviles
    assert len(nuevos) == len(sitios)
    assert all(cabe(x, y, q, s) and cabe(y, z, q, s) for x, y, z in nuevos)
    return nuevos


def comprobar_serie(q, pesos, sitios, a=(), c=0):
    """Numerador del polinomio por secciones de cajas y por rectas."""
    s = sum(pesos)
    n = q * s + sum(a) + c
    assert all(min(p) > 0 and sum(p) == n for p in sitios)
    por_z = defaultdict(list)
    for x, y, z in sitios:
        por_z[z].append((x, y))
    cortes = sorted(por_z, reverse=True) + [0]
    frente = []
    num = Counter()
    for z, bajo in zip(cortes, cortes[1:]):
        orden = sorted(frente + por_z[z], reverse=True)
        frente = []
        alt = 0
        perfil = Counter({0: 1})
        for x, y in orden:
            if y > alt:
                perfil[x + alt] -= 1
                perfil[x + y] += 1
                frente.append((x, y))
                alt = y
        perfil[alt] -= 1
        for k, v in perfil.items():
            num[bajo + k] += v
            num[z + k] -= v
    real = Counter({0: 1})
    for b in pesos:
        real[n - q * b - c] -= 1
        real[n - b] += q * q
    if a:
        assert len(a) == q
        real[n - sum(a) - c] -= 1
        for w in a:
            real[n - s - w] -= q
            real[n - w] += q
        if c:
            real[n - c] += len(pesos)
    else:
        assert c == 0
        real[n - s] -= q * q
    real[n] -= sum(real.values())
    assert real == num, (q, pesos, a, c, real - num, num - real)


def contacto(q, pesos, sitios, a, c):
    """GMIX2. Se toma a[0] máximo y se contrae el punto de peso a[-1]."""
    s = sum(pesos)
    assert a[0] == max(a)
    g = sum(a[:-1]) + c
    masa = q * s + g
    y = 0
    cortes = []
    for b in pesos:
        y += q * b
        cortes.append(y)
    if c:
        for j in range(1, q):
            assert min(v for v in cortes if v >= j * s) <= j * s + a[0]
    marcas = {(g + x, y) for x, y in escalera(q, s)}
    marcas.update((g + x, y) for x, y, z in sitios)
    if c:
        marcas.update((c, y) for y in cortes)
    x = c
    for w in a[:-1]:
        x += w
        marcas.update((x, j * s) for j in range(1, q + 1))
    assert x == g
    assert all(u + v <= masa for u, v in marcas)
    nuevos = {(u, v, masa - u - v + a[-1]) for u, v in marcas}
    comprobar_serie(q, pesos, nuevos, a, c)
    return len(nuevos)


def ensayos():
    cuenta = Counter()
    for q in range(2, 14):
        for p in range((q + 1) // 2, q):
            u = q - p
            for c in {1, 3, q, 2 * q + 1}:
                inicio = max(1, p - 1) * c
                for d in sorted({inicio, inicio + 1, inicio + c, inicio + c + q,
                                 u * c, u * c - 1, u * c - c + q, u * c - c + q - 1}):
                    if d < inicio:
                        continue
                    for e in (0, 1):
                        h = q * e + u * c
                        if h <= d:
                            caso = 'I'
                        elif q >= 4 and d <= u * c and h <= d + c:
                            caso = 'II'
                        else:
                            continue
                        if e:
                            assert d > 1
                            nucleo = nuevo_rayo(q, d - 1, 1, set())
                            pesos = [d - 1, 1, c]
                        else:
                            nucleo = set()
                            pesos = [d, c]
                        nuevos = giro(q, d, c, p, nucleo)
                        comprobar_serie(q, pesos, nuevos)
                        cuenta[caso, e] += 1
                        cuenta['sitios', 0] += len(nuevos)
                        if len(pesos) <= q and p == (q + 1) // 2:
                            for o in (0, 7):
                                a = [q * max(pesos) if o else q + 1] + list(range(1, q))
                                cuenta['sitios A', 0] += contacto(q, pesos, nuevos, a, o)
                                cuenta['A', o] += 1
    for k in sorted(cuenta):
        print(k, cuenta[k])
    base = giro(5, 27, 10, 3, nuevo_rayo(5, 26, 1, set()))
    comprobar_serie(5, [26, 1, 10], base)
    print('Ejemplo 5, 26, 10, 1. Sitios de la base', len(base))
    for m in (93, 100):
        for o in (0, 1, 21, 300):
            n = contacto(5, [26, 10, 1], base, [m, 16, 17, 18, 19], o)
            print('Máximo', m, 'cruce', o, 'sitios', n)


if __name__ == '__main__':
    ensayos()
