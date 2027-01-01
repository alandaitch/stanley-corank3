"""Verificación independiente de TPLNX1 en los planos de órdenes dos y tres."""
from collections import Counter
from itertools import combinations, permutations
from math import factorial


def plano(p):
    v = p*p + p + 1
    lineas = [frozenset(range(p*p, v))]
    for a in range(p):
        lineas.append(frozenset(range(a*p, a*p+p)) | {v-1})
        for b in range(p):
            lineas.append(frozenset(i*p + (a*i+b) % p for i in range(p)) | {p*p+a})
    por_par = {}
    for l in lineas:
        assert len(l) == p+1
        for i,j in permutations(l, 2):
            assert (i,j) not in por_par
            por_par[i,j] = l
    assert len(por_par) == v * (v-1) and len(lineas) == v
    return v, lineas, por_par


def todas(v, lineas):
    por = [[l for l in lineas if i in l] for i in range(v)]
    usadas = {l: [0]*3 for l in lineas}
    def visitar(lista):
        i = len(lista)
        if i == v:
            if len(set(lista)) == 3:
                yield lista
            return
        for c in range(3):
            if any(usadas[l][(c+1)%3] and usadas[l][(c+2)%3] for l in por[i]):
                continue
            for l in por[i]:
                usadas[l][c] += 1
            yield from visitar(lista + (c,))
            for l in por[i]:
                usadas[l][c] -= 1
    return list(visitar(()))


def grafo(coloraciones):
    # Ordenaciones lineales compatibles con los cambios. Posiciones en el orden.
    mascara = [[sum(1 << h for h,o in enumerate(permutations(range(3))) if o[i] <= o[j])
                for j in range(3)] for i in range(3)]
    vecinos = [0] * len(coloraciones)
    for i, j in combinations(range(len(coloraciones)), 2):
        ordenes = 63
        for a,b in zip(coloraciones[i], coloraciones[j]):
            ordenes &= mascara[a][b]
            if not ordenes:
                break
        if ordenes:
            vecinos[i] |= 1 << j
            vecinos[j] |= 1 << i
    return vecinos


def maximales(vecinos):
    def visitar(elegidos, disponibles, previos):
        if disponibles | previos == 0:
            yield elegidos
            return
        pivote = ((disponibles | previos) & -(disponibles | previos)).bit_length() - 1
        rama = disponibles & ~vecinos[pivote]
        while rama:
            v = rama & -rama
            i = v.bit_length() - 1
            yield from visitar(elegidos + (i,), disponibles & vecinos[i], previos & vecinos[i])
            disponibles ^= v
            previos |= v
            rama ^= v
    return visitar((), (1 << len(vecinos))-1, 0)


def clave(p, v, por_par, familia):
    triangulo = []
    for color in range(3):
        comunes = [i for i in range(v) if all(f[i] == color for f in familia)]
        assert len(comunes) == 1
        triangulo.append(comunes[0])
    assert triangulo[0] not in por_par[triangulo[1], triangulo[2]]
    ordenes = []
    reconstruida = set()
    for i in range(3):
        j,k = sorted({0,1,2} - {i})
        li = por_par[triangulo[j],triangulo[k]]
        restricciones = {frozenset(t for t in li if f[t] == j) for f in familia
                         if all(f[t] != i for t in li)}
        cadena = sorted(restricciones, key=len)
        assert [len(x) for x in cadena] == list(range(1,p+1))
        assert all(x < y for x,y in zip(cadena,cadena[1:]))
        ordenes.append(tuple(next(iter(y-x)) for x,y in zip(cadena,cadena[1:])))
        for prefijo in cadena:
            de_punto = [i]*v
            de_recta = [i]*v
            for t in li:
                color = j if t in prefijo else k
                de_recta[t] = color
                for u in por_par[triangulo[i], t]:
                    if u != triangulo[i]:
                        de_punto[u] = color
            reconstruida.add(tuple(de_recta))
            reconstruida.add(tuple(de_punto))
    assert reconstruida == familia
    return tuple(triangulo),tuple(ordenes)


def control(p):
    v, rectas, por_par = plano(p)
    listas = todas(v, rectas)
    vecinos = grafo(listas)
    print('q', p, 'vértices', len(listas), 'aristas', sum(x.bit_count() for x in vecinos)//2)
    cuentas = Counter()
    claves = set()
    for indices in maximales(vecinos):
        f = {listas[i] for i in indices}
        cuentas[len(f)] += 1
        c = clave(p, v, por_par, f)
        assert c not in claves
        claves.add(c)
    esperado = v*(v-1)*p*p*factorial(p-1)**3
    assert cuentas == {6*(p-1): esperado}
    print('Familias maximales por cardinal', dict(cuentas), 'triángulos', len({t for t,o in claves}))


for p in (2,3):
    control(p)
