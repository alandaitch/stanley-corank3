"""Control de INTERCALAR_LOS_TRIPLES. Python 3.10+, sin -O."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def familias():
    for i in range(10):
        yield [[]]+[[1] for _ in range(86+i)], [3]
        yield [[1] for _ in range(86+i)], [3, 3, 3, 3]
        yield [[1] for _ in range(86+i)], [5, 4]
        yield [[1, 2], [1, 1]] + [[2] for _ in range(43+i)], [3, 3, 3]
        yield [[1]+[2]*(30+i), [1, 1]+[2]*16, [2]*18, [2]*19], [3, 3]
        yield [[1]*(j+3)+[2]*(10+i) for j in range(6)], [3, 3, 3]
        yield [[1, 1]+[2]*(5+j+i) for j in range(9)], [4, 3]


def orden(g):
    primero = g.index(max(g))
    pares = [i for i, b in enumerate(g) if b % 2 == 0 and i != primero and b]
    impares = sorted((i for i, b in enumerate(g) if b % 2 and i != primero),
                     key=g.__getitem__)
    if len(impares) % 2 != g[primero] % 2 and len(impares) >= 2:
        inicio = int(g[primero] % 2 == 1)
        lista = []
        while impares:
            lista.append(impares.pop(0 if (inicio+len(lista)) % 2 else -1))
        impares = lista
    return [primero] + (impares + pares if g[primero] % 2 else pares + impares)


def datos(filas, extra, azar):
    pesos, rayo = [], []
    for i, fila in enumerate(filas):
        pesos.extend(fila)
        rayo.extend([i]*len(fila))
    l = len(pesos)
    g = list(map(sum, filas))
    if extra[0] == 3:
        for j in range(len(extra)-1):
            rayo.append(j)
        rayo.append(0 if g[0] == 0 else g.index(max(g)))
    else:
        rayo.extend([0]*len(extra))
    pesos += extra
    centros = sorted(range(l, len(pesos)), key=lambda x: (g[rayo[x]], rayo[x]))
    restantes = {(x, y) for x, y in combinations(range(len(pesos)), 2)
                  if rayo[x] != rayo[y]}
    lineas = []

    def poner(ll):
        par = set(combinations(sorted(ll), 2))
        if par <= restantes:
            restantes.difference_update(par)
            lineas.append(tuple(ll))
            return True
        return False

    x = centros[-1]
    if pesos[x] == 3:
        libres = [i for i in range(l) if rayo[i] != rayo[x]]
        for j in range(0, len(libres)-2, 3):
            a, b, c = libres[j:j+3]
            if pesos[a]+pesos[b]+pesos[c] == 3:
                poner([x, a, b, c])
        for a in libres:
            if pesos[a] == 1:
                for b in libres:
                    if pesos[b] == 2 and poner([x, a, b]):
                        break
    if not g[0] and l % 2:
        poner([0, 3, 6, 9, 12, 15])
    for _ in range(140 if g[0] else 0):
        t = azar.sample(range(l), azar.randrange(3, 7))
        if sum(pesos[x] for x in t) <= 6:
            poner(t)
    lineas += sorted(restantes)
    assert max(sum(pesos[x] for x in t) for t in lineas) <= 6
    assert sum(len(t)*(len(t)-1)//2 for t in lineas) == sum(
        rayo[x] != rayo[y] for x, y in combinations(range(len(pesos)), 2))
    return pesos, rayo, l, g, centros, lineas


def ligero(alturas, lineas, pesos, sitios):
    """Construir la parte ligera por tiras con las reservas adicionales."""
    mas = Counter(sum(pesos[i] for i in t) for t in lineas)
    a, b, c, m = (mas[i] for i in [6, 5, 4, 3])
    s = sum(sum(pesos[i] == 1 for i in t)//2 for t in lineas)
    assert len(sitios) <= m
    u = alturas[::2]
    v = alturas[1::2]+[0]*(len(u) - len(alturas[1::2]))
    h = v+[0, 0]
    r = range(len(u))
    assert sum(alturas) == 12*a+8*b+4*c+2*m+s
    f = []
    for i in r:
        f.append(min(a-sum(f), (a+int(a == 1))//2, max(0, (h[i+2]-3)//4)))
    assert sum(f) == a
    ocup = [4*f[max(0, i-1)] for i in r]
    if a == 1:
        ocup[1] = 2
    w = [max(0, (h[i+1]-ocup[i])//3) or int(v[i] >= 3 and h[i+1] == 1) for i in r]
    n = [0]*len(u)
    pendientes = b
    for i in r:
        if v[i] % 2 and w[i] and pendientes:
            n[i] = 1
            pendientes -= 1
    for i in r:
        q = min(pendientes//2, (w[i]-n[i])//2)
        n[i] += 2*q
        pendientes -= 2*q
    for i in r:
        q = min(pendientes, w[i]-n[i])
        n[i] += q
        pendientes -= q
    assert pendientes == 0
    proteccion = {(2*i+2, ocup[i]+3*j) for i in r for j in range(n[i])}
    proteccion |= {(0, y) for y in sitios}
    marcas, domino = set(), []
    faltan = c+a - (sum(ocup)-4*a)//2
    assert faltan >= 0
    for i in r:
        alto = 0
        agrega = min(faltan, (v[i]-ocup[i]-3*n[i])//2)
        assert agrega >= 0
        faltan -= agrega
        for largo in [4]*f[i]+[2]*(ocup[i]//2-2*f[i])+[3]*n[i]+[2]*agrega:
            alto += largo
            marcas.add((2*i+1, alto-1))
        for y in range(alto, v[i]):
            domino.append((2*i, y))
            marcas.add((2*i+1, y))
        for y in range(v[i], u[i], 2):
            if y+1 < u[i]:
                domino.append((2*i, y))
                marcas.add((2*i, y+1))
            else:
                marcas.add((2*i, y))
    assert faltan == 0
    assert len(set(domino) & proteccion) <= m+b <= len(domino)
    domino.sort(key=lambda celda: celda not in proteccion)
    marcas.update(domino[m+b:])
    assert not marcas & proteccion
    return marcas, a, b, len({(0, y) for y in sitios} & set(domino))


def ejemplo(filas, extra, azar, cuenta):
    p, r, l, g, centros, lineas = datos(filas, extra, azar)
    assert sum(g)-max(g) >= 85
    pos = {x: i for i, x in enumerate(centros)}
    partes = defaultdict(list)
    ligero_l = []
    q = Counter()
    for t in lineas:
        residuo = [x for x in t if x < l]
        if len(residuo) >= 2:
            ligero_l.append(residuo)
        h = sum(p[x] for x in t)
        for j in range(h-1):
            q[j] += h-1-j-sum(max(0, p[x]-1-j) for x in t)
        for x in sorted((x for x in t if x >= l), key=pos.__getitem__):
            h -= p[x]
            if h:
                partes[x].append(h)

    alturas = []
    marcas = set()
    for x in centros:
        alturas += [sum(partes[x])]*p[x]
        y = 0
        for h in sorted(partes[x], reverse=True):
            y += h
            marcas.add((len(alturas)-1, y-1))
    m = len(alturas)
    f = partes[centros[-1]].count(3)
    for i in orden(g):
        alturas += [sum(p)-len(alturas)-g[i]]*g[i]
    assert alturas == sorted(alturas, reverse=True)
    masas = [sum(p[x] for x in range(len(p)) if r[x] == j) for j in range(len(g))]
    continuas = []
    for i in range(len(masas)):
        continuas += [sum(p)-len(continuas)-masas[i]]*masas[i]
    assert sorted(x+h for x, h in enumerate(alturas)) == sorted(
        x+h for x, h in enumerate(continuas))
    sitios = list(range(0, min(3*f, alturas[m]), 3))
    ligeras, a, b, reservas = ligero(alturas[m:], ligero_l, p, sitios)
    marcas.update((x+m, y) for x, y in ligeras)
    medido = Counter()
    columna = []
    for x in reversed(range(len(alturas))):
        h = alturas[x]
        columna.extend([1000]*(h+1-len(columna)))
        for y in reversed(range(h)):
            columna[y] = 0 if (x, y) in marcas else 1+min(columna[y], columna[y+1])
            medido[columna[y]] += 1
    assert medido == q
    cuenta.update(ejemplos=1, celdas=sum(alturas), sitios=len(sitios),
                  alturas_cuatro=a, alturas_tres=b, reservas_nuevas=reservas)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    azar, cuenta = Random(316), Counter()
    for filas, extra in familias():
        ejemplo(filas, extra, azar, cuenta)
    for clave in sorted(cuenta):
        print(clave, cuenta[clave])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
