"""Pruebas de ADPX1 y ADPX3 con la biblioteca estándar."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

COLORES = range(3)
INICIO = (0, 0, 0, 0, 0)


def base(puertos):
    prefijos = [(0, 0, 0)]
    for q, interna in puertos:
        assert min(q) == 0 < max(q)
        assert interna or sum(q) == max(q)
        prefijos.append(tuple(x+y for x, y in zip(prefijos[-1], q)))
    assert len(set(prefijos[-1])) == 1

    @lru_cache(None)
    def intervalo(a, b):
        q = tuple(v-u for u, v in zip(prefijos[a], prefijos[b]))
        minimo, maximo = min(q), max(q)
        hacia_fuera = tuple(v-minimo for v in q)
        hacia_dentro = tuple(maximo-v for v in q)
        return hacia_fuera, hacia_dentro, maximo-minimo

    return intervalo


@lru_cache(None)
def ampliar(estado, mascara, interna):
    # Estado por color: 0 ausente, 1 único e interno, 2 satisfecho.
    vistos = list(estado[:3])
    pares, cantidad = estado[3:]
    for i in COLORES:
        if mascara & (1 << i):
            j, k = (i+2) % 3, (i+1) % 3
            if pares & (1 << (3*j+k)):
                return None
    for j in COLORES:
        if mascara & (1 << j):
            for i in COLORES:
                if i != j and vistos[i]:
                    pares |= 1 << (3*i+j)
    for i in COLORES:
        if mascara & (1 << i):
            vistos[i] = 1 if interna and not vistos[i] else 2
    return (*vistos, pares, min(cantidad+1, 3))


def leer(estado, incidencia):
    q, interna = incidencia
    mascara = sum(1 << i for i in COLORES if q[i] > 0)
    return ampliar(estado, mascara, interna)


def resolver(puertos):
    """Devuelve el perfil del árbol sin las aristas de fuera."""
    m = len(puertos)
    intervalo = base(puertos)
    listas, ramas = {}, {}
    for a in reversed(range(m)):
        for b in range(a+1, m+1):
            estados = {}
            listas[a, b] = estados
            if b == a+1:
                ramas[a, b] = (puertos[a], None)
            else:
                for j in range(a+1, b):
                    if (j, b) not in ramas:
                        continue
                    for estado in listas[a, j]:
                        nuevo = leer(estado, ramas[j, b][0])
                        if nuevo is not None:
                            estados.setdefault(nuevo, (j, estado))
                raiz = (a, b) == (0, m)
                sale, entra, d = intervalo(a, b)
                if raiz or d:
                    for estado in estados:
                        final = estado if raiz else leer(estado, (entra, True))
                        if final and final[:3] == (2, 2, 2) and final[4] == 3:
                            ramas[a, b] = ((sale, True), estado)
                            break
            if (a, b) in ramas and (a, b) != (0, m):
                abre = leer(INICIO, ramas[a, b][0])
                estados[abre] = None

    if (0, m) not in ramas:
        return None
    perfil = Counter()

    def extraer(a, b):
        if b == a+1:
            return
        _, estado = ramas[a, b]
        _, entrada, d = intervalo(a, b)
        masa = entrada[0]
        if d:
            perfil[d] -= 1
        j = b
        while j > a:
            predecesor = listas[a, j][estado]
            k, estado = (a, None) if predecesor is None else predecesor
            masa += ramas[k, j][0][0][0]
            extraer(k, j)
            j = k
        perfil[masa] += 1

    extraer(0, m)
    return perfil


def enumerar(puertos, n, lazos):
    """Prueba todas las particiones. En lugar del signo usa el área total."""
    m = len(puertos)
    intervalo = base(puertos)

    @lru_cache(None)
    def opciones(a, b):
        if a+1 == b:
            return [(puertos[a], Counter())]
        raiz = (a, b) == (0, m)
        sale, entra, d = intervalo(a, b)
        if not raiz and d == 0:
            return []
        resultado = []
        for mascara in range(1, 1 << (b-a-1)):
            cortes = [a]+[j for j in range(a+1, b) if mascara >> (j-a-1) & 1]+[b]
            if raiz and len(cortes) < 4:
                continue
            for partes in product(*(opciones(x, y) for x, y in zip(cortes, cortes[1:]))):
                incidencias = [par[0] for par in partes]
                if not raiz:
                    incidencias.append((entra, True))
                masas = [sum(q[i] for q, _ in incidencias) for i in COLORES]
                assert masas[0] == masas[1] == masas[2]
                if any(max(q) >= masas[0] for q, interna in incidencias if interna):
                    continue
                cuenta = Counter({masas[0]: 1})
                for _, sub in partes:
                    cuenta.update(sub)
                if not raiz:
                    cuenta[d] -= 1
                resultado.append(((sale, True), cuenta))
        return resultado

    validos = []
    for _, q in opciones(0, m):
        q.subtract(lazos)
        if sum(i*i*a for i, a in q.items()) == n*n:
            validos.append(q)
    return validos


def cajas(sitios, n):
    """Numerador por inclusión y exclusión de los mínimos."""
    numerador = Counter({0: 1})
    for r in range(1, len(sitios)+1):
        for grupo in combinations(sitios, r):
            actual = Counter({0: (-1)**r})
            for i in COLORES:
                m = min(v[i] for v in grupo)
                actual.subtract({u+m: f for u, f in actual.items()})
            numerador.update(actual)
    assert numerador[n] == len(sitios)
    return Counter({n-j: f for j, f in numerador.items() if j < n})


def componer(n):
    for mascara in range(1 << (n-1)):
        cortes = [0]+[i for i in range(1, n) if mascara >> (i-1) & 1]+[n]
        yield tuple(y-x for x, y in zip(cortes, cortes[1:]))


def ensayos():
    for n in (3, 4):
        bloques = [p for p in componer(n) if n == 3 or len(p) == 2]
        for arcos in product(bloques, repeat=3):
            for hueco in range(1, len(arcos[1])):
                for d in range(1, n):
                    for r in range(d+1):
                        yield n, arcos, {hueco: [(d, r), None]}
    arcos = ((1, 1, 1, 1),)*3
    for operaciones in (
        {1: [(1, 1), None], 3: [(1, 0), None]},
        {1: [(1, 1), (1, 1), None, None]},
        {2: [(1, 0), (1, 1), None, None]},
        {1: [(1, 1), None], 2: [(2, 1), None], 3: [(1, 0), None]},
        {1: [(1, 1), (1, 1), None, None], 3: [(1, 0), None]},
        {2: [(1, 0), None, (1, 0), None]},
    ):
        yield 4, arcos, operaciones


def construir(n, arcos, operaciones):
    puertos, lazos, sitios = [], [], []
    x, y = n, 0

    def agregar(q, interna):
        nonlocal x, y
        puertos.append((q, interna))
        x += q[2]-q[0]
        y += q[0]-q[1]

    for i, arco in enumerate(arcos):
        for j, a in enumerate(arco, 1):
            agregar(tuple(a*(k == i) for k in COLORES), False)
            if i == 1:
                pila = []
                for operacion in operaciones.get(j, ()):
                    if operacion is None:
                        d, r = pila.pop()
                        agregar((d, d-r, 0), True)
                    else:
                        d, r = operacion
                        pila.append(operacion)
                        lazos.append(d)
                        agregar((0, r, d), True)
                        sitios.append((x, y, n-x-y))
                assert not pila
    assert (x, y) == (n, 0)
    return puertos, lazos, sitios


if __name__ == "__main__":
    total = aceptadas = cortas = varias = ventanas = 0
    for n, arcos, operaciones in ensayos():
        puertos, lazos, sitios = construir(n, arcos, operaciones)
        total += 1
        q = resolver(puertos)
        if q is not None:
            aceptadas += 1
            q.subtract(lazos)
            assert all(min(v) > 0 for v in sitios)
            assert len(set(sitios)) == len(sitios)
            assert q == cajas(sitios, n)
        if len(puertos) <= 9:
            cortas += 1
            posibles = enumerar(puertos, n, lazos)
            assert bool(posibles) == (q is not None)
            assert all(p == q for p in posibles)
            varias += len(posibles) > 1
    for u, delta, g in combinations(range(1, 31), 3):
        demandas = ((u, g+u-delta, 0), (0, delta, u), (g, 0, g))
        assert len(set(map(sum, zip(*demandas)))) == 1
        for r in (1, 2):
            for subconjunto in combinations(demandas, r):
                b = list(map(sum, zip(*subconjunto)))
                assert max(b)-min(b) > u
        ventanas += 1
    print(f"Palabras ensayadas: {total}. Aceptadas: {aceptadas}.")
    print(f"Palabras con dos controles: {cortas}. Con varios árboles: {varias}.")
    print(f"Ventanas de tres grupos: {ventanas}. Sin discrepancias.")
