#!/usr/bin/env python3
"""Control de REGIMEN_LEXICOGRAFICO.md.

Ningún humano revisó este archivo. Comprueba casos. No prueba ningún enunciado general.

Marco: rectas de tres puntos, orden de inserción 0, 1, ..., n-1.
La palabra del centro i tiene las letras 0, ..., i-1. Cada recta {x, y, i} con x, y < i da una pareja.
Una transición es compatible si cada corte viejo c tiene un corte nuevo en [c, c + a_g], con g = i-1.
Régimen lexicográfico: a_k = W + e_k para k <= n-2, con e_k > e_0 + ... + e_(k-1) y W > e_0 + ... + e_(n-2).
El peso del último punto no interviene.

Partes:
 1. Lema 1 (criterio por parejas) contra la definición, con palabras y disposiciones al azar.
 2. Lema 3 (regla de protección) con palabras al azar y todo orden del medio en palabras chicas.
 3. Lema 4 (dos pasos): todos los pares de emparejamientos M y N de 1 a 6 letras, con parejas comunes
    o sin ellas, y toda disposición anterior con la letra más pesada en el último bloque.
    Con 7 y 8 letras, por sorteo.
 4. Teorema L: la pila que arma la prueba, verificada con enteros exactos.
    Todos los sistemas de ternas rotulados de 3 a 7 puntos, sistemas de Steiner y sistemas al azar.
 5. Hecho B y Ejemplo B: con una recta de cuatro puntos el enunciado del Teorema L es falso.
    Búsqueda exhaustiva de pila en un ejemplo de 7 puntos, con cada último punto.

Uso: python3 -B control_regimen_lexicografico.py [semilla]
"""
import sys, random, itertools, collections, time


# ---------------------------------------------------------------- marco

def pesos(n, rng=None):
    """Pesos del régimen lexicográfico para las letras 0..n-1. Sin rng: desvíos 0, 1, 2, 4, ... y el W mínimo."""
    e, suma = [], 0
    for k in range(n):
        e.append(suma + (rng.randint(1, 4) if rng else 1) - (1 if k == 0 and not rng else 0))
        suma += e[-1]
    W = suma + (rng.randint(1, 5) if rng else 1)
    return [W + x for x in e]


def cortes(disposicion, a):
    suma, salida = 0, [0]
    for bloque in disposicion:
        suma += sum(a[x] for x in bloque)
        salida.append(suma)
    return salida


def compatible(vieja, nueva, a, g):
    """Definición: cada corte viejo tiene un corte nuevo en la ventana a_g."""
    cn = cortes(nueva, a)
    return all(any(c <= d <= c + a[g] for d in cn) for c in cortes(vieja, a))


def bloques(letras, parejas):
    usadas = {x for p in parejas for x in p}
    return [tuple(p) for p in parejas] + [(x,) for x in letras if x not in usadas]


def bloque_de(parejas, x):
    for p in parejas:
        if x in p:
            return tuple(p)
    return (x,)


def emparejamientos(letras):
    letras = list(letras)
    if not letras:
        yield []
        return
    primero, resto = letras[0], letras[1:]
    for m in emparejamientos(resto):
        yield m
    for k, otro in enumerate(resto):
        for m in emparejamientos(resto[:k] + resto[k + 1:]):
            yield [(primero, otro)] + m


def espejo(disposicion):
    return disposicion[::-1]


# ---------------------------------------------------------------- Lema 1

def mayor_o_igual(A, B):
    """A >=_lex B para conjuntos del mismo tamaño: iguales, o la letra más pesada de la diferencia está en A."""
    A, B = set(A), set(B)
    return A == B or max(A ^ B) in A


def criterio(vieja, nueva, g):
    """Lema 1: criterio por parejas. Las letras son enteros y pesan en ese orden."""
    letras = [x for b in vieja for x in b]
    m = len(letras)
    es_corte, t = {0}, 0
    for b in vieja:
        t += len(b)
        es_corte.add(t)
    for k, Q in enumerate(nueva):
        if len(Q) != 2:
            continue
        A = [x for b in nueva[:k] for x in b]
        B = [x for b in nueva[k + 1:] for x in b]
        if g not in A and len(A) in es_corte and not mayor_o_igual(A, letras[:len(A)]):
            return False
        if g not in B and m - len(B) in es_corte and not mayor_o_igual(B, letras[m - len(B):]):
            return False
    return True


def emparejamiento_al_azar(letras, rng, prohibidas=()):
    letras = list(letras)
    rng.shuffle(letras)
    prohibidas = {frozenset(p) for p in prohibidas}
    parejas, k = [], 0
    while k + 1 < len(letras):
        if rng.random() < 0.6 and frozenset(letras[k:k + 2]) not in prohibidas:
            parejas.append(tuple(sorted(letras[k:k + 2])))
            k += 2
        else:
            k += 1
    return parejas


def al_azar(lista, rng):
    lista = list(lista)
    rng.shuffle(lista)
    return lista


def parte_1(rng, casos):
    iguales = compatibles = 0
    for _ in range(casos):
        m = rng.randint(1, 8)
        a = pesos(m + 1, rng)
        vieja = al_azar(bloques(range(m), emparejamiento_al_azar(range(m), rng)), rng)
        nueva = al_azar(bloques(range(m + 1), emparejamiento_al_azar(range(m + 1), rng)), rng)
        d, c = compatible(vieja, nueva, a, m), criterio(vieja, nueva, m)
        iguales += d == c
        compatibles += d
    return casos, iguales, compatibles


# ---------------------------------------------------------------- Lema 3

def regla_de_proteccion(V, parejas_nuevas, t, g, medio=None):
    """V tiene la letra más pesada t en el último bloque. La palabra nueva no tiene la pareja [t g]."""
    letras = [x for b in V for x in b] + [g]
    bt, bg = bloque_de(parejas_nuevas, t), bloque_de(parejas_nuevas, g)
    assert t in V[-1] and bt != bg
    resto = [b for b in bloques(letras, parejas_nuevas) if b != bt and b != bg]
    if medio is not None:
        resto = medio(resto)
    return [bt] + resto + [bg]


def parte_2(rng, casos):
    hechos = fallas = 0
    # Palabras chicas: todo emparejamiento, toda disposición con t al final, todo orden del medio.
    for m in range(1, 6):
        t, g = m - 1, m
        a = pesos(m + 1)
        for M in emparejamientos(range(m)):
            viejas = [list(p) for p in itertools.permutations(bloques(range(m), M)) if t in p[-1]]
            for Mn in emparejamientos(range(m + 1)):
                if (t, g) in Mn:
                    continue
                base = regla_de_proteccion(viejas[0], Mn, t, g)
                for medio in itertools.permutations(base[1:-1]):
                    nueva = [base[0]] + list(medio) + [base[-1]]
                    for V in viejas:
                        hechos += 1
                        fallas += not compatible(V, nueva, a, g)
    # Palabras más largas al azar.
    for _ in range(casos):
        m = rng.randint(6, 14)
        t, g = m - 1, m
        a = pesos(m + 1, rng)
        M = emparejamiento_al_azar(range(m), rng)
        resto = [b for b in bloques(range(m), M) if t not in b]
        V = al_azar(resto, rng) + [bloque_de(M, t)]
        Mn = emparejamiento_al_azar(range(m + 1), rng, prohibidas=[(t, g)])
        nueva = regla_de_proteccion(V, Mn, t, g, medio=lambda r: al_azar(r, rng))
        hechos += 1
        fallas += not compatible(V, nueva, a, g) or g not in nueva[-1]
    return hechos, fallas


# ---------------------------------------------------------------- Lema 4

CASOS = collections.Counter()


def dos_pasos(L, M, N, r, t, g):
    """Lema 4. L: letras de la palabra anterior, con r la más pesada. M: parejas sobre L (t suelta).
    N: parejas sobre L de la palabra que tiene además la terna [t g]. Devuelve V y V'."""
    L = sorted(L)
    Mr, Nr = bloque_de(M, r), bloque_de(N, r)
    if len(Mr) == 2:                                           # caso C
        CASOS["C"] += 1
        otras = [tuple(p) for p in M if tuple(p) != Mr]
        sueltas_M = [x for x in L if len(bloque_de(M, x)) == 1]
        V = [Mr] + otras + [(t,)] + [(x,) for x in sueltas_M]
        pares = [tuple(p) for p in N if tuple(p) != Nr]
        sueltas = [x for x in L if len(bloque_de(N, x)) == 1 and x != r]
        unidades = []
        for _ in range(len(M) - 1):
            if pares:
                unidades.append(pares.pop())
            else:
                unidades += [(sueltas.pop(),), (sueltas.pop(),)]
        return V, [(t, g)] + unidades + pares + [(x,) for x in sueltas] + [Nr]
    K = [x for x in L if x != r]                               # caso A
    if not K:
        CASOS["A, una sola letra"] += 1
        return [(r,), (t,)], [(r,), (t, g)]
    h = max(K)
    Mh = bloque_de(M, h)
    termina_en_h = [b for b in bloques(K, M) if b != Mh] + [Mh]
    if len(Nr) == 1:                                           # A1
        CASOS["A1"] += 1
        Nh = bloque_de(N, h)
        U = termina_en_h
        X = [(r,), Nh] + [b for b in bloques(K, N) if b != Nh]
    else:
        y = Nr[0] if Nr[1] == r else Nr[1]
        N1 = [p for p in N if tuple(p) != Nr]
        Ky = [x for x in K if x != y]
        if h == y:                                             # A2
            CASOS["A2"] += 1
            U, X = termina_en_h, [Nr] + bloques(Ky, N1)
        else:
            Nh = bloque_de(N1, h)
            X = [Nr, Nh] + [b for b in bloques(Ky, N1) if b != Nh]
            if len(Nh) == 1:                                   # A3
                CASOS["A3"] += 1
                U = termina_en_h
            else:
                sin_h = [tuple(p) for p in M if h not in p]
                if sin_h:                                      # A4, primera opción
                    CASOS["A4, pareja primero"] += 1
                    p0 = sin_h[0]
                    U = [p0] + [b for b in bloques(K, M) if b != p0 and b != Mh] + [Mh]
                elif len(bloque_de(M, y)) == 1:                # A4, segunda opción
                    CASOS["A4, y primero"] += 1
                    U = [(y,)] + [b for b in bloques(K, M) if b != (y,) and b != Mh] + [Mh]
                else:                                          # A4, tercera opción
                    CASOS["A4, [y h] primero"] += 1
                    assert set(Mh) == {y, h}
                    U = [Mh] + [(x,) for x in sorted(K) if x not in Mh]
    return [(r,)] + U + [(t,)], X + [(t, g)]


def parte_3(rng, casos):
    hechos = fallas = 0
    for n in range(1, 7):
        L, r, t, g = list(range(n)), n - 1, n, n + 1
        a = pesos(n + 2)
        todos = list(emparejamientos(L))
        anteriores = [list(p) for Mm in todos for p in itertools.permutations(bloques(L, Mm)) if r in p[-1]]
        for M in todos:
            for N in todos:
                V, Vp = dos_pasos(L, M, N, r, t, g)
                assert sorted(V) == sorted(bloques(L + [t], M))
                assert sorted(Vp) == sorted(bloques(L + [t, g], N + [(t, g)]))
                bien = compatible(V, Vp, a, g) and (g in Vp[0] or g in Vp[-1])
                hechos += 1
                fallas += not bien
                for Vm in anteriores:
                    hechos += 1
                    fallas += not compatible(Vm, V, a, t)
    for _ in range(casos):
        n = rng.randint(7, 8)
        L, r, t, g = list(range(n)), n - 1, n, n + 1
        a = pesos(n + 2, rng)
        Mm = emparejamiento_al_azar(L, rng)
        resto = [b for b in bloques(L, Mm) if r not in b]
        Vm = al_azar(resto, rng) + [bloque_de(Mm, r)]
        M = emparejamiento_al_azar(L, rng)
        N = emparejamiento_al_azar(L, rng)
        V, Vp = dos_pasos(L, M, N, r, t, g)
        hechos += 1
        fallas += not (compatible(Vm, V, a, t) and compatible(V, Vp, a, g) and (g in Vp[0] or g in Vp[-1]))
    return hechos, fallas


# ---------------------------------------------------------------- Teorema L

def parejas_del_centro(i, rectas):
    return [tuple(sorted(R - {i})) for R in rectas if max(R) == i]


def pila(n, rectas):
    """Disposiciones D_1, ..., D_(n-1) como en la prueba del Teorema L."""
    M = {i: parejas_del_centro(i, rectas) for i in range(1, n)}
    D = {1: [(0,)]}
    i = 1
    while i < n - 1:
        V, r = D[i], i - 1
        al_reves = r not in V[-1]
        if al_reves:
            assert r in V[0]
            V = espejo(V)
        if i + 2 <= n - 1 and (i, i + 1) in M[i + 2]:          # después viene una terna: Lema 4
            N = [p for p in M[i + 2] if p != (i, i + 1)]
            nuevas = dos_pasos([x for b in V for x in b], M[i + 1], N, r, i, i + 1)
        elif (i - 1, i) in M[i + 1]:                           # terna en la primera transición
            assert i == 1
            nuevas = ([(0, 1)],)
        else:                                                  # Lema 3
            nuevas = (regla_de_proteccion(V, M[i + 1], r, i),)
        for nueva in nuevas:
            i += 1
            D[i] = espejo(nueva) if al_reves else nueva
    return D, M


def error_de_pila(n, D, M, a):
    for i in range(1, n):
        if sorted(D[i]) != sorted(bloques(list(range(i)), M[i])):
            return f"bloques mal en el nivel {i}"
    for i in range(2, n):
        if not compatible(D[i - 1], D[i], a, i - 1):
            return f"transición incompatible de {i - 1} a {i}"
    return None


def todos_los_sistemas(n):
    ternas = list(itertools.combinations(range(n), 3))

    def sigue(k, elegidas, pares):
        if k == len(ternas):
            yield [frozenset(T) for T in elegidas]
            return
        yield from sigue(k + 1, elegidas, pares)
        nuevos = {frozenset(p) for p in itertools.combinations(ternas[k], 2)}
        if not (nuevos & pares):
            yield from sigue(k + 1, elegidas + [ternas[k]], pares | nuevos)
    yield from sigue(0, [], set())


def sistema_al_azar(n, rng, densidad):
    pares, rectas = set(), []
    ternas = list(itertools.combinations(range(n), 3))
    rng.shuffle(ternas)
    for T in ternas:
        if rng.random() > densidad:
            continue
        nuevos = {frozenset(p) for p in itertools.combinations(T, 2)}
        if not (nuevos & pares):
            pares |= nuevos
            rectas.append(frozenset(T))
    return rectas


def steiner(v):
    if v == 9:
        return [frozenset(int(c) for c in s) for s in "013 027 046 058 126 145 178 235 248 347 368 567".split()]
    if v == 15:
        return [frozenset((x - 1, y - 1, (x ^ y) - 1)) for x in range(1, 16) for y in range(x + 1, 16) if y < x ^ y]
    base = {7: [(0, 1, 3)], 13: [(0, 1, 4), (0, 2, 7)]}[v]
    return [frozenset((x + s) % v for x in b) for b in base for s in range(v)]


def parte_4(rng, casos):
    cuenta = collections.Counter()

    def prueba(nombre, n, rectas, a):
        D, M = pila(n, rectas)
        cuenta[nombre] += 1
        if error_de_pila(n, D, M, a):
            cuenta["FALLAS"] += 1

    for n in range(3, 8):
        a = pesos(n)
        for rectas in todos_los_sistemas(n):
            prueba(f"todos los sistemas rotulados de {n} puntos", n, rectas, a)
    for v in (7, 9, 13, 15):
        base = steiner(v)
        assert all(sum(1 for R in base if x in R and y in R) == 1 for x, y in itertools.combinations(range(v), 2))
        for _ in range(casos):
            perm = al_azar(range(v), rng)
            n = v - rng.randint(0, 3)
            rectas = [R for R in (frozenset(perm[x] for x in S) for S in base) if max(R) < n]
            prueba(f"Steiner de {v} puntos menos 0 a 3 puntos, rótulos al azar", n, rectas, pesos(n, rng))
    for _ in range(casos):
        n = rng.randint(8, 40)
        prueba("sistemas al azar de 8 a 40 puntos", n, sistema_al_azar(n, rng, rng.choice([0.05, 0.2, 1.0])), pesos(n, rng))
    return cuenta


# ---------------------------------------------------------------- Hecho B y Ejemplo B

def bloques_generales(orden, rectas, i):
    """Bloques de la palabra del centro orden[i]. Las rectas pueden tener cualquier largo."""
    centro, antes = orden[i], orden[:i]
    salida, usadas = [], set()
    for R in rectas:
        if centro in R:
            b = tuple(x for x in antes if x in R)
            if b:
                salida.append(b)
                usadas.update(b)
    return salida + [(x,) for x in antes if x not in usadas]


def hay_pila(orden, rectas, a):
    """Búsqueda exhaustiva de una pila anidada para un orden de inserción dado."""
    alcanzables = [[(orden[0],)]]
    for i in range(2, len(orden)):
        candidatas = itertools.permutations(bloques_generales(orden, rectas, i))
        alcanzables = [list(p) for p in candidatas if any(compatible(v, p, a, orden[i - 1]) for v in alcanzables)]
        if not alcanzables:
            return False
    return True


def parte_5(rng, casos):
    # Hecho B: bloque nuevo de tres letras o más contra una palabra vieja de letras sueltas.
    compatibles = 0
    for _ in range(casos):
        m = rng.randint(3, 8)
        a = pesos(m + 1, rng)
        vieja = al_azar([(x,) for x in range(m)], rng)
        letras = al_azar(range(m + 1), rng)
        b = rng.randint(3, min(4, m + 1))
        nueva = al_azar([tuple(letras[:b])] + [(x,) for x in letras[b:]], rng)
        compatibles += compatible(vieja, nueva, a, m)
    # Ejemplo B: los rótulos son los rangos de peso. La recta tiene los rangos 0, 1, 2 y 5.
    rectas, a = [frozenset((0, 1, 2, 5))], pesos(7)
    con_pila = [f for f in range(7) if hay_pila([x for x in range(7) if x != f] + [f], rectas, a)]
    return casos, compatibles, con_pila, hay_pila([0, 1, 2, 5, 3, 4, 6], rectas, a)


# ---------------------------------------------------------------- principal

if __name__ == "__main__":
    semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    rng = random.Random(semilla)
    t0 = time.time()
    print("Control de REGIMEN_LEXICOGRAFICO.md. Ningún humano revisó este archivo.")
    print(f"Semilla {semilla}.")
    casos, iguales, compatibles = parte_1(rng, 300000)
    print(f"Parte 1. Lema 1 contra la definición: {casos} transiciones al azar, {compatibles} compatibles. "
          f"Coinciden {iguales}.", flush=True)
    hechos2, fallas2 = parte_2(rng, 100000)
    print(f"Parte 2. Lema 3: {hechos2} transiciones. Fallas: {fallas2}.", flush=True)
    hechos3, fallas3 = parte_3(rng, 100000)
    print(f"Parte 3. Lema 4: {hechos3} transiciones. Fallas: {fallas3}.", flush=True)
    cuenta = parte_4(rng, 3000)
    print("Parte 4. Teorema L: pilas armadas por la prueba y verificadas con enteros.")
    for nombre, valor in cuenta.items():
        if nombre != "FALLAS":
            print(f"   {nombre}: {valor}")
    print(f"   Fallas: {cuenta['FALLAS']}.")
    print("Casos del Lema 4 usados en las partes 3 y 4:", ", ".join(f"{k}: {v}" for k, v in sorted(CASOS.items())))
    hechos5, compatibles5, con_pila, recta_primero = parte_5(rng, 20000)
    print(f"Parte 5. Hecho B: {hechos5} transiciones con un bloque nuevo de tres o cuatro letras "
          f"y letras viejas sueltas. Compatibles: {compatibles5}.")
    print(f"   Ejemplo B, una recta de cuatro puntos y tres puntos más: últimos puntos con pila: {con_pila}.")
    print(f"   El orden que empieza por la recta: {'con pila' if recta_primero else 'sin pila'}.")
    bien = iguales == casos and fallas2 == 0 and fallas3 == 0 and cuenta["FALLAS"] == 0
    bien = bien and compatibles5 == 0 and con_pila == [] and recta_primero
    print(f"Tiempo: {time.time() - t0:.0f} s.")
    print("RESULTADO:", "todo coincide con la nota." if bien else "HAY DIFERENCIAS CON LA NOTA.")
