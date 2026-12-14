"""Control de CRITERIO_SIN_PESOS. Ningún humano revisó este texto.

Puntos 0..m-1 en orden de peso no decreciente. Rectas de hasta tres puntos.
Se insertan en ese orden. La palabra del punto j ordena las letras 0..j-1.
Parte 1: el criterio exacto coincide con la ventana para pesos reales.
Parte 2: la regla de sumas coincide con la ventana en el régimen casi igual.
Parte 3: Fano. Inserción por peso y último punto libre.
Parte 4: Fano T2 con pesos casi iguales. Condición exacta.
Parte 5: una etiqueta de STS(9) sin solución exacta para ningún último punto.
"""
import itertools
import random

assert __debug__
T1 = [(0, 1, 5), (0, 2, 6), (0, 3, 4), (1, 2, 4), (1, 3, 6), (2, 3, 5), (4, 5, 6)]
T2 = [(0, 1, 4), (0, 2, 3), (0, 5, 6), (1, 2, 5), (1, 3, 6), (2, 4, 6), (3, 4, 5)]
S9 = [(0, 3, 8), (1, 3, 6), (3, 4, 7), (2, 3, 5), (0, 1, 4), (0, 2, 7),
      (0, 5, 6), (1, 2, 8), (6, 7, 8), (4, 5, 8), (1, 5, 7), (2, 4, 6)]


def parejas(triples, pivote, letras):
    par = {}
    for T in triples:
        if pivote in T:
            p, q = [x for x in T if x != pivote]
            if p in letras and q in letras:
                par[p], par[q] = q, p
    return par


def desde(mask, j):
    """c[t] = cantidad de elementos de la máscara mayores o iguales que t."""
    c = [0] * (j + 2)
    for t in range(j, -1, -1):
        c[t] = c[t + 1] + (mask >> t & 1)
    return c


def exacta(cS, cA, cB, j):
    """Corte viejo S. Pareja nueva entre los prefijos A y B. Letra nueva j.

    Falsa si algún peso monótono cumple m(A) < m(S) < m(B) - w_j.
    Usa los generadores u_t del cono de pesos monótonos.
    """
    P, Q = [], []
    for t in range(j + 1):
        x = cS[t] - cA[t]
        y = cB[t] - 1 - cS[t]
        if x > 0 and y > 0:
            return False
        if x > 0:
            P.append((x, y))
        elif y > 0:
            Q.append((x, y))
    return all(px * qy - py * qx <= 0 for px, py in P for qx, qy in Q)


def casi_igual(cS, cA, cB, j):
    """Criterio del régimen casi igual. Solo cuentan los cortes de las ranuras k y k+1."""
    if cS[0] == cA[0]:
        return all(cS[t] <= cA[t] for t in range(j + 1))
    if cS[0] == cA[0] + 1:
        return all(cB[t] - 1 <= cS[t] for t in range(j + 1))
    return True


def tablas(palabra, par, j):
    """Tablas de conteo de los cortes interiores de la palabra."""
    res, mask = [], 0
    for k in range(1, len(palabra)):
        mask |= 1 << palabra[k - 1]
        if par.get(palabra[k - 1]) != palabra[k]:
            res.append(desde(mask, j))
    return res


def sucesoras(viejos, j, par, criterio):
    """Palabras sobre 0..j con las parejas de par fusionadas y admisibles."""
    lleno = (1 << (j + 1)) - 1
    palabra = []

    def rec(mask, cA):
        if mask == lleno:
            yield tuple(palabra)
            return
        for x in range(j + 1):
            if mask >> x & 1:
                continue
            y = par.get(x)
            if y is None:
                m1 = mask | 1 << x
                palabra.append(x)
                yield from rec(m1, desde(m1, j))
                palabra.pop()
            else:
                m2 = mask | 1 << x | 1 << y
                cB = desde(m2, j)
                if all(criterio(cS, cA, cB, j) for cS in viejos):
                    palabra.extend((x, y))
                    yield from rec(m2, cB)
                    del palabra[-2:]

    yield from rec(0, desde(0, j))


def solucion(m, triples, criterio):
    """Búsqueda exhaustiva con inserción 0,1,...,m-1. Devuelve palabras o None."""
    M = [parejas(triples, j, set(range(j))) for j in range(m)]
    muertas = set()

    def rec(j, palabra):
        if j == m - 1:
            return [palabra]
        if (j, palabra) in muertas:
            return None
        viejos = tablas(palabra, M[j], j)
        for w in sucesoras(viejos, j, M[j + 1], criterio):
            r = rec(j + 1, w)
            if r is not None:
                return [palabra] + r
        muertas.add((j, palabra))
        return None

    for w0 in sucesoras([], 1, M[2], criterio):
        r = rec(2, w0)
        if r is not None:
            return r
    return None


def cortes_reales(palabra, par, a):
    res, tot = [], 0
    for k, x in enumerate(palabra):
        tot += a[x]
        if k + 1 < len(palabra) and par.get(x) == palabra[k + 1]:
            continue
        res.append(tot)
    return res


def ventana(viejos, nuevos, w):
    return all(any(c <= d <= c + w for d in nuevos) for c in viejos)


def transicion_real(vieja, par_v, nueva, par_n, a, j):
    return ventana(cortes_reales(vieja, par_v, a), cortes_reales(nueva, par_n, a), a[j])


def transicion_criterio(vieja, par_v, nueva, par_n, j, criterio):
    """Aplica el criterio a cada pareja nueva y cada corte viejo interior."""
    viejos = tablas(vieja, par_v, j)
    mask = 0
    k = 0
    while k < len(nueva):
        x = nueva[k]
        if k + 1 < len(nueva) and par_n.get(x) == nueva[k + 1]:
            cA = desde(mask, j)
            mask |= 1 << x | 1 << nueva[k + 1]
            cB = desde(mask, j)
            if not all(criterio(cS, cA, cB, j) for cS in viejos):
                return False
            k += 2
        else:
            mask |= 1 << x
            k += 1
    return True


def pila_real(m, triples, a, orden):
    """Decide si el orden de inserción admite pila real anidada con pesos a."""
    memo = {}

    def bloques(k):
        letras = orden[:k]
        par = parejas(triples, orden[k], set(letras))
        vistos, out = set(), []
        for x in letras:
            if x in vistos:
                continue
            y = par.get(x)
            vistos.add(x)
            if y is None:
                out.append(a[x])
            else:
                vistos.add(y)
                out.append(a[x] + a[y])
        return out

    def rec(k, viejos):
        if k == m:
            return True
        key = (k, viejos)
        if key in memo:
            return memo[key]
        masas = bloques(k)
        w = a[orden[k - 1]]
        usados = [False] * len(masas)
        nuevos = []

        def arma(tot, i):
            if len(nuevos) == len(masas):
                return rec(k + 1, tuple(nuevos))
            probadas = set()
            for b, c in enumerate(masas):
                if usados[b] or c in probadas:
                    continue
                probadas.add(c)
                e, i2, ok = tot + c, i, True
                while i2 < len(viejos) and viejos[i2] <= e:
                    if e - viejos[i2] > w:
                        ok = False
                        break
                    i2 += 1
                if not ok:
                    continue
                usados[b] = True
                nuevos.append(e)
                r = arma(e, i2)
                nuevos.pop()
                usados[b] = False
                if r:
                    return True
            return False

        memo[key] = arma(0, 0)
        return memo[key]

    return rec(1, ())


def rotula(triples, perm):
    return [tuple(sorted(perm[x] for x in T)) for T in triples]


def al_final(triples, m, f):
    """Mueve f al último lugar. Los demás conservan su orden."""
    resto = [x for x in range(m) if x != f]
    perm = {x: i for i, x in enumerate(resto)}
    perm[f] = m - 1
    return rotula(triples, perm)


def palabra_al_azar(j, par, rng):
    """Palabra sobre 0..j-1 con las parejas de par contiguas."""
    vistos, bloques = set(), []
    for x in range(j):
        if x in vistos:
            continue
        y = par.get(x)
        vistos.add(x)
        if y is None:
            bloques.append((x,))
        else:
            vistos.add(y)
            bloques.append((x, y) if rng.random() < 0.5 else (y, x))
    rng.shuffle(bloques)
    return tuple(x for b in bloques for x in b)


def emparejamiento(letras, rng, prob):
    letras = list(letras)
    rng.shuffle(letras)
    par = {}
    while len(letras) >= 2:
        x, y = letras.pop(), letras.pop()
        if rng.random() < prob:
            par[x], par[y] = y, x
    return par


COMBINACIONES = [(l1, l2) for l1 in range(1, 9) for l2 in range(0, 9)]


def peso_testigo(vieja, par_v, nueva, par_n, j):
    """Busca un peso monótono que viole la ventana. Combina dos generadores."""
    for t1 in range(j + 1):
        for t2 in range(t1, j + 1):
            for l1, l2 in COMBINACIONES:
                a = [1 + 1000 * (l1 * (x >= t1) + l2 * (x >= t2)) for x in range(j + 1)]
                if not transicion_real(vieja, par_v, nueva, par_n, a, j):
                    return a
    return None


rng = random.Random(20261214)

# Parte 1. El criterio exacto equivale a la ventana para todo peso monótono.
si = no = 0
for _ in range(6000):
    j = rng.randint(3, 8)
    par_v = emparejamiento(range(j), rng, 0.6)
    par_n = emparejamiento(range(j + 1), rng, 0.6)
    vieja = palabra_al_azar(j, par_v, rng)
    nueva = palabra_al_azar(j + 1, par_n, rng)
    if transicion_criterio(vieja, par_v, nueva, par_n, j, exacta):
        si += 1
        for _ in range(30):
            tipo = rng.randrange(3)
            if tipo == 0:
                a = sorted(rng.randint(1, 60) for _ in range(j + 1))
            elif tipo == 1:
                a = sorted(10**4 + rng.randint(0, 99) for _ in range(j + 1))
            else:
                a = sorted(rng.choice((1, 2, 3, 50, 51, 100)) for _ in range(j + 1))
            assert transicion_real(vieja, par_v, nueva, par_n, a, j), (vieja, nueva, a)
    else:
        no += 1
        assert peso_testigo(vieja, par_v, nueva, par_n, j) is not None, (vieja, par_v, nueva, par_n)
print("Parte 1. Transiciones al azar: válidas para todo peso", si, "con peso testigo en contra", no)

# Parte 2. Régimen casi igual: pesos W + e con W grande. Regla de sumas reales.
coinciden = 0
for _ in range(6000):
    j = rng.randint(3, 8)
    par_v = emparejamiento(range(j), rng, 0.6)
    par_n = emparejamiento(range(j + 1), rng, 0.6)
    vieja = palabra_al_azar(j, par_v, rng)
    nueva = palabra_al_azar(j + 1, par_n, rng)
    eps = sorted(rng.sample(range(1000), j + 1))
    a = [10**5 + e for e in eps]
    real = transicion_real(vieja, par_v, nueva, par_n, a, j)
    corte_v = {0, j} | {i for i in range(1, j) if par_v.get(vieja[i - 1]) != vieja[i]}
    pref_v = [0]
    for x in vieja:
        pref_v.append(pref_v[-1] + eps[x])
    pref_n = [0]
    for x in nueva:
        pref_n.append(pref_n[-1] + eps[x])
    ok, k = True, 0
    while k < j + 1:
        if k + 1 < j + 1 and par_n.get(nueva[k]) == nueva[k + 1]:
            if k in corte_v and pref_n[k] < pref_v[k]:
                ok = False
            if k + 1 in corte_v and pref_n[k + 2] > pref_v[k + 1] + eps[j]:
                ok = False
            k += 2
        else:
            k += 1
    assert ok == real, (vieja, nueva, eps)
    coinciden += 1
    if transicion_criterio(vieja, par_v, nueva, par_n, j, casi_igual):
        assert real
print("Parte 2. Régimen casi igual: la regla de sumas coincide con la ventana en", coinciden, "casos")

# Parte 3. Fano. Las 30 etiquetas. Inserción por peso y último punto libre.
fanos = sorted({tuple(sorted(tuple(sorted(p[x] for x in T)) for T in T1))
                for p in itertools.permutations(range(7))})
assert len(fanos) == 30
for nombre, criterio in (("exacto", exacta), ("casi igual", casi_igual)):
    por_f = [0] * 7
    cuantos = [0] * 8
    for t in fanos:
        fila = [solucion(7, al_final(list(t), 7, f), criterio) is not None for f in range(7)]
        assert any(fila)
        cuantos[sum(fila)] += 1
        for f in range(7):
            por_f[f] += fila[f]
    print("Parte 3. Fano, criterio", nombre + ":", "etiquetas con solución por último punto", por_f)
    print("        Etiquetas según su cantidad de últimos puntos válidos (0 a 7):", cuantos)
    if criterio is exacta:
        assert cuantos[1] == 2
    else:
        assert min(i for i in range(8) if cuantos[i]) == 5
assert solucion(7, T1, exacta) is None and solucion(7, T2, exacta) is None
assert solucion(7, T2, casi_igual) is None
verificadas = 0
for t in fanos:
    for f in range(7):
        tr = al_final(list(t), 7, f)
        sol = solucion(7, tr, exacta)
        if sol is None:
            continue
        for _ in range(10):
            a = sorted(rng.randint(1, 50) for _ in range(7))
            for idx in range(len(sol) - 1):
                j = idx + 2
                assert transicion_real(sol[idx], parejas(tr, j, set(range(j))),
                                       sol[idx + 1], parejas(tr, j + 1, set(range(j + 1))), a, j)
                verificadas += 1
print("        Transiciones de soluciones exactas verificadas con pesos reales:", verificadas)

# Parte 4. Fano T2 con pesos casi iguales e inserción por peso.
si = no = 0
for _ in range(400):
    eps = sorted(rng.sample(range(1000), 7))
    a = [10**6 + e for e in eps]
    ordenado = pila_real(7, T2, a, list(range(7)))
    assert ordenado == (eps[3] + eps[4] <= eps[0] + eps[5]), eps
    si += ordenado
    no += not ordenado
    if not ordenado:
        for f in range(6):
            assert pila_real(7, T2, a, [x for x in range(7) if x != f] + [f]), (eps, f)
print("Parte 4. T2, inserción por peso: admite pila", si, "no admite", no, "de 400")
print("        En los casos sin pila, cualquier otro último punto la admite.")

# Parte 5. Etiqueta de STS(9).
for T in itertools.combinations(range(9), 2):
    assert sum(set(T) <= set(L) for L in S9) == 1
exactos = [solucion(9, al_final(S9, 9, f), exacta) is not None for f in range(9)]
casi = [solucion(9, al_final(S9, 9, f), casi_igual) is not None for f in range(9)]
assert not any(exactos)
assert casi == [f != 3 for f in range(9)]
print("Parte 5. STS(9): últimos puntos con solución exacta", sum(exactos),
      "con solución casi igual", sum(casi))
exitos = [0] * 9
for it in range(300):
    if it % 2 == 0:
        a = [10**6 + e for e in sorted(rng.sample(range(1000), 9))]
    else:
        a = sorted(rng.randint(1, 40) for _ in range(9))
    fila = [pila_real(9, S9, a, [x for x in range(9) if x != f] + [f]) for f in range(9)]
    assert any(fila)
    for f in range(9):
        exitos[f] += fila[f]
print("        Pesos reales al azar, 300 casos. Pilas por último punto:", exitos)
