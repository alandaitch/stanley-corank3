"""Genere el ideal de los puntos livianos del exterior de dos rectas."""

from math import comb


def base(q):
    """Máximos como ternas de exponentes ordinarios x, y, z."""
    if q < 3:
        raise ValueError("Se pide q al menos tres.")
    d, m = q-1, q*(q-1)
    inferior = [None]
    for h in range(1, d):
        for r in range(d-1, 0, -1):
            inferior.append(r)
            if h == r:
                inferior.append(r)
        inferior.append(None)
    assert len(inferior) == d*d
    maximos = []
    for b in range(d):
        for i in range((d-b)*d):
            u = i+1
            corte = inferior[i] if b == 0 else d-1-(i % (d-1))
            for r in (corte, d):
                if r is None:
                    continue
                v = b*d+r
                if u+v < m:
                    maximos.append((u-1, m-u-v-1, v-1))
    return tuple(maximos)


def comprobar(q):
    d, m = q-1, q*(q-1)
    sitios = base(q)
    assert len(set(sitios)) == len(sitios)
    alturas = [[0]*(m+1) for _ in range(m+1)]
    for x, y, z in sitios:
        assert min(x, y, z) >= 0 and x+y+z == m-3
        assert x//d+z//d <= q-2
        assert y//d+z//d <= q-2
        assert x//q+y//q <= d-2
        alturas[x][y] = z+1
    # Cierre por divisores en el plano xy. Acumule intervalos de grados.
    dif = [0]*(m+1)
    for x in reversed(range(m)):
        for y in reversed(range(m)):
            h = max(alturas[x][y], alturas[x+1][y], alturas[x][y+1])
            alturas[x][y] = h
            if h:
                dif[x+y] += 1
                dif[x+y+h] -= 1
    serie = []
    s = 0
    for i in range(m-2):
        s += dif[i]
        serie.append(s)
        c = comb(i+2, 2)
        for l, veces in ((q, d), (d, q*q)):
            if i >= m-l:
                c -= veces*comb(i-(m-l)+2, 2)
        assert s == c
    assert serie[-1] == len(sitios)
    print('q', q, 'puntos', m, 'máximos', len(sitios), 'monomios', sum(serie))


if __name__ == '__main__':
    assert __debug__
    for q in range(3, 17):
        comprobar(q)
