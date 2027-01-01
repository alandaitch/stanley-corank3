"""Comprobación independiente del argumento para p,p,t."""
from collections import Counter
from itertools import product


def rutas(c):
    """Ambas simulaciones de la primera pareja, incluidos a=b y monto cero."""
    fallas = [0, 0]
    iguales = [0, 0]
    for a, d, u in product(range(c), range(c), (0, 1)):
        # La fase central se trasladó a cero.
        m = (a-u) % c
        h = d or c
        if h >= m:
            continue
        assert 0 < d < m
        fallas[u] += 1
        iguales[u] += a == 0
        # IAL terminal y primera operación de monto m-d.
        assert c-d >= m-d
        assert (a-(m-d)) % c == d+u
        # IAL terminal y primera operación de monto d.
        assert m >= d
        assert ((d+u)-d, d, m) == (u, d, (a-u) % c)
    return fallas, iguales


def cuadrado(c):
    """Contactos de ida y vuelta en las cuatro aristas del §2."""
    for a, b, i, k in product(range(c), range(c), (0, 1), (0, 1)):
        s = 2*a+b
        A, C = a+i, b+k
        for x, y in ((A, C), (C, A)):
            central = (y-i) % c
            d = (s-x-central) % c
            r = (x-central-i) % c
            h = (d-central) % c or c
            assert (x-r-y) % c == 0
            assert (central+r-(x-i)) % c == 0
            assert h >= r-1


def grafo(c, t):
    """Recorridos hacia delante y hacia atrás en cada suma de fases."""
    for s in range(c):
        arcos = {}
        vuelta = {(a, b): [] for a, b in product(range(c), repeat=2)}
        for a, b in vuelta:
            d = (s-a-b) % c
            h = (d-b) % c or c
            # En la última pareja basta el intercambio de alturas.
            arcos[a, b] = [(a, d)]
            for u in (0, 1):
                m = (a-b-u) % c
                if t+h >= c+m:
                    arcos[a, b].append(((a-m) % c, (b+m) % c))
            for v in arcos[a, b]:
                vuelta[v].append((a, b))
        for lista in (arcos, vuelta):
            pila = [(0, 0)]
            vistos = set()
            while pila:
                v = pila.pop()
                if v not in vistos:
                    vistos.add(v)
                    pila.extend(lista[v])
            assert len(vistos) == c*c


def verificar(c, anchos, a, b, marcas, r=0, i=0, signo=0, j=0):
    """Calcula la edad buscando el mínimo de las sumas de marcas alcanzables."""
    p, K = c+1, sum(anchos)
    extremos = (anchos[0], sum(anchos[:2]), K)
    piso, techo = min(a)-2*c, max(b)+2*c
    todas = set(marcas)
    for x, y, z in zip(extremos, a, b):
        todas.update((x, u) for u in range(y, piso-1, -c))
        todas.update((x, u) for u in range(z+c, techo+c+1, c))
    obtenido = Counter()
    for k, extremo in enumerate(extremos):
        for x in range(extremo-anchos[k]+1, extremo+1):
            candidatas = sorted((y, u+y) for u, y in todas if u >= x)
            minimo = 100*K
            for y in range(techo, piso-1, -1):
                while candidatas and candidatas[-1][0] >= y:
                    minimo = min(minimo, candidatas.pop()[1])
                edad = minimo-x-y
                assert 0 <= edad <= c+max(anchos)-2
                if a[k] < y <= b[k]:
                    obtenido[edad] += c
                else:
                    fase = a[k] if y <= a[k] else b[k]
                    assert edad == extremo-x+(fase-y) % c
    esperado = Counter()
    for alto, base, ancho in zip(b, a, anchos):
        for x, y in product(range(ancho), range(c)):
            esperado[x+y] += alto-base
    if r:
        for k, s in ((i, -1), (i+1, 1)):
            for x, y in product(range(anchos[k]), range(c)):
                esperado[x+y] += s*(c*(y < r)-r)
    if signo:
        for x, y in product(range(p), range(c)):
            esperado[x+y] -= signo
        for y in range(c):
            esperado[c+y] += c*signo
        esperado[c+j] += c*signo
    assert all(v >= 0 for v in esperado.values())
    assert obtenido == +esperado, (c, anchos, a, b, marcas, r, i, signo, j)


def piezas(c, t):
    p = c+1
    for h in range(1, c+1):
        # Corrección A_0 en la primera pareja.
        yield (p, p, t), (1, 0, h), (c, c, h), {(p+1, c), (2*p, c)}, 0, 0, -1
        # B_0 en la pareja terminal, con traslación de la segunda base.
        yield ((t, p, p), (h, 0, 1-c), (h, 2*c+1, 1+c),
               {(t+c, p), (t+p, 2*c+1), (t+2*p-1, 1), (t+2*p, 1+c)}, 0, 0, 1)
        # B_1 en la primera pareja.
        yield ((p, p, t), (0, 1, h), (2*c+1, 1, h),
               {(c, p), (p, 2*c+1)}, 0, 0, 1, 1)
        for r in range(1, c+1):
            # A_{r-1} en la pareja terminal.
            yield ((t, p, p), (h, r, 0), (h, c, c+r-1),
                   {(t+p+r, c), (t+2*p, c+r-1)}, 0, 0, -1, r-1)
            if r == c:
                continue
            for X, Z in ((t, p), (p, t)):
                if Z+h >= c+r:
                    # IAL e IFC en la primera pareja.
                    yield ((X, p, Z), (r, 0, h), (c, c+r, h),
                           {(X+r, c), (X+p, c+r)}, r)
                    yield ((X, p, Z), (1+r, 0, h), (p+c, c+r, h),
                           {(X+r, p), (X, p+c), (X+p, c+r)}, r)
    # Los dos órdenes de la pareja terminal para la imparidad de f.
    for X, Y in ((t, p), (p, t)):
        for r in range(1, c):
            m = (Y-r+c-1)//c
            V = m*c+r
            marcas = {(p+X+Y, V)}
            marcas.update((p+X+u, V-u) for u in range(r, V, c))
            yield ((p, X, Y), (0, V-c, 0), (0, m*c, V), marcas, r, 1)
    for r in range(1, c-1):
        # B_{r+1} en la primera columna con diagonal en las dos últimas.
        m = (t-r+c-1)//c
        marcas = {(c, p), (p, 2*c+1), (2*p+t, 1+r)}
        marcas.update((2*p+r+c*k, 1-c*k) for k in range(m))
        yield ((p, p, t), (0, 1-c+r, 1-c*m), (2*c+1, 1, 1+r),
               marcas, r, 1, 1, r+1)


if __name__ == "__main__":
    for c in range(2, 10):
        cuadrado(c)
        fallas, iguales = rutas(c)
        n = 0
        for t in list(range(c+1, 2*c+3)) + [3*c+1]:
            grafo(c, t)
            for pieza in piezas(c, t):
                verificar(c, *pieza)
                n += 1
        print(f"c={c}  tramos={n}  rodeos={fallas}  "
              f"de ellos con a=b: {iguales}  sin discrepancias")
