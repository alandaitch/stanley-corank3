"""Control de Contacto y rectángulos para tres caídas. Python 3.10+."""
from collections import Counter
from itertools import combinations, product, accumulate
from math import comb


def pares(n):
    return n * (n - 1) // 2


def hist(rect):
    return tuple(Counter(rect.values())[i] for i in range(4))


def matriz(filas):
    t = filas.split()
    return {(x, y): int(a) for y, row in enumerate(t[::-1])
            for x, a in enumerate(row)}


def edades(pieza, proteger=False):
    dist = {}
    for x, y in sorted(pieza, reverse=True):
        d = pieza[x, y]
        extra = 0 if proteger else 10**6
        dist[x, y] = 0 if not d else 1 + min(
            dist.get((x+1, y), extra), dist.get((x, y+1), extra))
    assert pieza == dist


def verificar_piezas():
    for (c, m, s, n), t in piezas.items():
        edades(t)
        edades(t, True)
        assert hist(t) == (c+m+s, 2*c+m-n, c, n)
    print("Piezas autónomas", len(piezas))


piezas = {k: matriz(s) for k, s in [
    ((4, 0, 0, 1), "1010 2121 0210 1321"),
    ((4, 0, 0, 2), "1010 2121 3210 0321"),
    ((6, 0, 0, 3), "1010 2121 3210 0321 1210 0321"),
    ((6, 0, 0, 4), "0010 1121 2210 3321 3210 0321"),
    ((7, -2, 0, 2), "1010 2121 3210 1021 2110 3221"),
    ((7, -2, 0, 3), "1010 2121 3210 0321 1210 2321"),
    ((2, 0, 1, 1), "100 210 321"),
    ((1, 0, 0, 0), "10 21"),
    ((0, 1, 0, 0), "10"),
    ((0, 0, 1, 0), "0")]}
TODOS = Counter()


def escalera(g):
    r = sum(g)
    z = 0
    t = set()
    for a in g:
        r -= a
        t.update(product(range(z, z+a), range(r)))
        z += a
    return t


def control(rayos, pesos, largas, foto, valor):
    """Los puntos exteriores se rotulan por enteros. El centro tiene rótulo -1."""
    rayos = [r for r in rayos if r]
    pesos = {-1: valor, **pesos}
    assert set(pesos) == {-1}.union(*map(set, rayos))
    rectas = [(-1, *r) for r in rayos] + largas
    faltan = set(combinations(sorted(pesos), 2))
    for l in rectas:
        for par in combinations(sorted(l), 2):
            faltan.remove(par)
    rectas += list(faltan)
    n = sum(pesos.values())
    # Vector por numerador de incidencias.
    inc = Counter()
    f = Counter({0: 1})
    for l in rectas:
        inc.update(l)
        f[n-sum(pesos[i] for i in l)] -= 1
    for i, a in pesos.items():
        f[n-a] += inc[i]-1
    h = [sum(v * comb(j+2-i, 2) for i, v in f.items() if i <= j)
         for j in range(n-2)]
    assert set(foto) == escalera([sum(pesos[i] for i in r) for r in rayos])
    edades(foto)
    # Alturas de las cajas de todas las marcas, de derecha a izquierda.
    cajas = {}
    hilb = [0]*(n-1)
    for x, y in sorted(foto, reverse=True):
        altura = n-2-x-y
        a = max(cajas.get((x+1, y), 0), cajas.get((x, y+1), 0),
                altura if foto[x, y] == 0 else 0)
        assert a == altura-foto[x, y] and a > 0
        cajas[x, y] = a
        hilb[x+y] += 1
        hilb[x+y+a] -= 1
    assert list(accumulate(hilb)) == h+[0]
    TODOS["ideales"] += 1
    TODOS["coeficientes"] += len(h)


def llegada(q, d, u, cortas):
    s = 2*d+u
    c = cortas[0] if s % 4 == 1 else 0
    altos = ([c] if c else []) + [4]*q + cortas[int(bool(c)):]
    vetos = {c+4*i+1 for i in range(q) if c+4*i+1 <= s}
    assert len(vetos) <= d and s not in vetos
    for i in range(1+c%2, s, 2):
        if len(vetos) < d:
            vetos.add(i)
    cortes = [j for j in range(1, s+1) if j not in vetos]
    partes = [j-i for i, j in zip([0]+cortes, cortes)]
    assert sorted(partes) == [1]*u+[2]*d
    assert all(any(j <= i <= j+2 for i in accumulate(altos)) for j in cortes)
    return altos, partes


def contactos():
    n = 0
    for d in range(1, 31):
        for q, u in product(range(d+1), range(20)):
            for c in (1, 2, 3):
                k = max(0, 2*d+u-4*q)
                llegada(q, d, u, [c]+[1]*k)
                n += 1
    print("Contactos con dos rayos finales", n)
    # Rayos [pesado], [d dobles], [d dobles y u unitarios].
    for a, d, u in product((3, 4), range(1, 7), range(6)):
        x, y, z = [0], list(range(1, d+1)), list(range(d+1, 2*d+u+1))
        pesos = {0: a, **{i: 2 if i <= 2*d else 1 for i in y+z}}
        largas = [(0, i, i+d) for i in y]
        cortes, resto = llegada(d, d, u, [1]*u)
        foto = {}
        for i, (ancho, partes) in enumerate([(a, cortes)]+[(2, resto)]*d):
            altura = 0
            inicio = a+2*(i-1) if i else 0
            for k in partes:
                for p, j in product(range(ancho), range(k)):
                    foto[inicio+p, altura+j] = ancho+k-2-p-j
                altura += k
        control([x, y, z], pesos, largas, foto, 5+a)


def empacar(g, c, m, s, n):
    tablero = escalera(g)
    k = sum(a % 2 for a in g)
    assert sum(g)-max(g) >= 82
    cuadros, dom, solos = set(), [], []
    for i, j in sorted(tablero):
        if i % 2 or j % 2:
            continue
        if (i+1, j+1) in tablero:
            cuadros.add((i, j))
    # El emparejamiento de CR usa también dominós verticales fuera de
    # la parte común de la pareja de columnas.
    dom, solos = [], []
    for x in range(0, sum(g), 2):
        a = sum(1 for i, j in tablero if i == x)
        b = sum(1 for i, j in tablero if i == x+1)
        if b % 2:
            dom.append(((x, b-1), (x+1, b-1)))
        dom += [((x, j), (x, j+1)) for j in range(b, a-1, 2)]
        if (a-b) % 2:
            solos.append((x, a-1))
    assert len(solos) == k//2
    q = len(cuadros)
    assert 4*q+2*len(dom)+len(solos) == 4*c+2*m+s == len(tablero)
    x = max(0, c-q)
    assert 2*x <= n and 2*n <= c
    despl = sorted((i, j) for i, j in cuadros
                   if i % 4 == j % 6 == 0 and (i+2, j+4) in cuadros)
    assert len(despl) >= x and 4*len(despl) >= n+x
    material = [(7, -2, 0, 3 if n >= 2*x+i+1 else 2) for i in range(x)]
    r = max(0, n-3*x)
    material += [(6, 0, 0, 4)]*(r//4)
    r %= 4
    if r:
        if r == 1 and c <= 3:
            material.append((2, 0, 1, 1))
        else:
            material.append((4 if r < 3 else 6, 0, 0, r))
    im = {}
    for pieza in material:
        i, j = despl.pop()
        c -= pieza[0]
        m -= pieza[1]
        s -= pieza[2]
        im.update({(i+a, j+b): v for (a, b), v in piezas[pieza].items()})
        for dx, dy in product([0, 2], range(0, 4 if pieza[0] <= 4 else 6, 2)):
            cuadros.remove((i+dx, j+dy))
        if pieza[0] == 2:
            dom += [((i+3, j), (i+3, j+1)), ((i+3, j+2), (i+3, j+3)),
                    ((i, j+3), (i+1, j+3))]
            solos.append((i+2, j+3))
    assert 0 <= c <= len(cuadros) and s >= len(solos)
    for i, j in sorted(cuadros):
        if c:
            im.update({(i+a, j+b): v for (a, b), v in piezas[1, 0, 0, 0].items()})
            c -= 1
        else:
            dom += [((i, j+k), (i+1, j+k)) for k in range(2)]
    assert 0 <= m <= len(dom)
    for z, (p, q) in enumerate(dom):
        im[p] = int(z < m)
        im[q] = 0
    im.update(dict.fromkeys(solos, 0))
    assert set(im) == tablero
    edades(im)
    return im, x


def ensayos():
    for i, (w, h, especiales) in enumerate([
        ([1]*3, [21]*3, [3, 3]),
        ([1]*3, [22]*3, []),
        ([1]*3, [28]*3, []),
        ([24]*5, [0]*5, [4, 3]),
        ([20]*6, [0]*6, []),
        ([15]*7, [1]*7, []),
        ([24]*6, [2]*6, [3])]):
        rayos, un, dob, pesos, largas = [], [], [], {}, []
        def punto(v):
            a = len(pesos)
            pesos[a] = v
            return a
        encima = [punto(v) for v in especiales]
        for a, b in zip(w, h):
            un.append([punto(1) for _ in range(a)])
            dob.append([punto(2) for _ in range(b)])
            rayos.append(un[-1]+dob[-1])
        U = sum(a*b for a, b in combinations(w, 2))
        V = sum((sum(w)-a)*b for a, b in zip(w, h))
        D = sum(a*b for a, b in combinations(h, 2))
        c, m, s, n = D, V, U, 0
        if i <= 2:
            for j in range(3):
                for a, b in zip(dob[(j+1)%3], dob[(j+2)%3]):
                    largas.append((un[j][0], a, b))
                    c += 1
                    m -= 2
                    n += 1
        elif i == 3:
            largas.append(tuple(a[0] for a in un))
            c, s, n = c+2, s-8, n+1
        elif i > 4:
            largas += [(dob[0][0], un[1][0], un[2][0], un[3][0]),
                       (dob[1][0], un[2][1], un[3][1]),
                       (un[0][2], un[1][2], un[2][2]),
                       (un[0][3], un[1][3], un[2][3], un[3][3])]
            c, m, s, n = c+4, m-4, s-8, n+1
        foto, exceso = empacar([a+2*b for a, b in zip(w, h)], c, m, s, n)
        print("Ejemplo", i+1, "objetivos", c, m, s, n, "exceso", exceso)
        for a in encima:
            grosor = pesos[a]
            foto = {(x+grosor, y): v for (x, y), v in foto.items()}
            y = 0
            for r in rayos[1:]:
                for z in r:
                    assert grosor+pesos[z] <= 5
                    for x, j in product(range(grosor), range(pesos[z])):
                        foto[x, y+j] = grosor+pesos[z]-2-x-j
                    y += pesos[z]
            rayos[0].insert(0, a)
        for vp in (1, 5, 13):
            control(rayos, pesos, largas, foto, vp)


if __name__ == "__main__":
    verificar_piezas()
    contactos()
    ensayos()
    print("Ideales", TODOS["ideales"], "coeficientes", TODOS["coeficientes"])
