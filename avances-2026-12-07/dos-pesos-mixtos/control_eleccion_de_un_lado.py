"""Pruebas auxiliares del criterio de elección de un lado."""
from itertools import combinations, product
from collections import Counter


def rectas(m, largas):
    pares = set(combinations(range(m), 2))
    for L in largas:
        for p in combinations(sorted(L), 2):
            pares.remove(p)
    return largas + [set(x) for x in sorted(pares)]


def repartir(m, lineas):
    E = set(range(m))
    familia = []
    for p in range(m):
        E.remove(p)
        grupos = [L & E for L in lineas if p in L and L & E]
        usado = set()
        for rayo in grupos:
            if usado:
                familia.append(({p}, rayo, usado))
            usado = usado | rayo
    for q in range(1 << m):
        D = {i for i in range(m) if q >> i & 1}
        activo = not any(D <= L for L in lineas)
        assert sum(D <= a | b | c and bool(D & a) and bool(D & b) and bool(D & c)
                   for a, b, c in familia) == activo
    return familia


def grupo(m, lineas, ternas, modo):
    # Grupos de dos, tres y cuatro elementos. El último es el de Klein.
    def peso(d):
        if modo == 4:
            res = 0
            for p in d:
                res ^= g[p]
            return res
        return sum(g[i] for i in d) % modo

    total = 0
    for g in product(range(modo), repeat=m):
        S = {i for i in range(m) if g[i]}
        act = sum(all(peso(d) for d in terna) for terna in ternas)
        assert bool(act) == (not any(S <= L for L in lineas))
        if act:
            lines = [L & S for L in lineas if len(L & S) >= 2]
            T = 1-len(S)+sum(len(L)-1 for L in lines)
            valor = T+sum(peso(L) == 0 for L in lines)-(peso(S) == 0)
            assert 4*act >= valor
            if modo == 2:
                assert 4*act == valor
        total += 1
    return total


def acortar(x, y):
    q = x[0]//y[0]
    return tuple(a-q*b for a, b in zip(x, y))


def eliminacion(filas, blancos):
    if not blancos:
        return 0, []
    while True:
        candidatos = [a for a in filas if a[0]]
        if not candidatos:
            dim, fallos = eliminacion([a[1:] for a in filas], blancos[1:])
            return dim, fallos+[blancos[0]]
        pivote = min(candidatos, key=lambda a: abs(a[0]))
        filas = [acortar(a, pivote) for a in filas]
        if any(a[0] for a in filas):
            filas.append(pivote)
            continue
        resto = [a[1:] for a in filas if any(a)]
        dim, fallos = eliminacion(resto, blancos[1:])
        # Comprobar por reducción si la primera unidad pertenece.
        nuevas = [pivote]+[tuple([0])+a for a in resto]
        if not pertenece((1,)+(0,)*(len(blancos)-1), nuevas):
            fallos.append(blancos[0])
        return 1+dim, fallos


def pertenece(z, filas):
    while any(z):
        posibles = [a for a in filas if a[0]]
        if not posibles:
            if z[0]:
                return False
        else:
            p = min(posibles, key=lambda a: abs(a[0]))
            nuevas = [acortar(a, p) for a in filas]
            if any(a[0] for a in nuevas):
                filas = nuevas+[p]
                continue
            z = acortar(z, p)
            if z[0]:
                return False
            filas = nuevas
        filas = [a[1:] for a in filas if any(a)]
        z = z[1:]
    return True


def ensayo(m, largas):
    lineas = rectas(m, largas)
    ternas = repartir(m, lineas)
    cuentas = [grupo(m, lineas, ternas, d) for d in (2, 3, 4)]
    K = max(map(len, lineas))
    resumen = Counter()
    vectores = [[tuple(int(p in D) for p in range(m)) for D in t] for t in ternas]
    for filas in product(*vectores):
        dim, fallos = eliminacion(list(filas), list(range(m)))
        assert any(set(fallos) <= L for L in lineas)
        assert dim >= m-K
        if dim == m-K:
            assert len(fallos) == K and all(not a[i] for a in filas for i in fallos)
        resumen[dim] += 1
    assert min(resumen) == m-K
    print("puntos", m, "rectas", len(lineas), "ternas", len(ternas),
          "grupos", cuentas, "rangos", sorted(resumen.items()))


ensayo(5, [])
ensayo(6, [{0, 1, 2}, {0, 3, 4}, {1, 4, 5}])
ensayo(6, [{0, 1, 2, 3, 4}])
ensayo(7, [{a-1, b-1, (a ^ b)-1} for a in range(1, 8) for b in range(a+1, 8)
           if a ^ b > b])
