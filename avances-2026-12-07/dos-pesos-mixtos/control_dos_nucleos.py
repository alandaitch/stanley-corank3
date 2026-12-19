#!/usr/bin/env python3
"""Control de DOS_NUCLEOS.md.

Ningún humano revisó este archivo.
Usa las funciones de control_ultimo_punto_libre.py y de control_criterio_sin_pesos.py.
Los dos archivos deben estar en la misma carpeta.
Usa a lo sumo 12 puntos. No comprueba el ejemplo de 14 puntos.
Comprueba ejemplos. No prueba ningún enunciado general.
Uso: python3 -B control_dos_nucleos.py [--escala K]
"""
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
_fuente = open(os.path.join(AQUI, "control_ultimo_punto_libre.py")).read()
_corte = "# ------------------------------------------------- Parte 1: último punto libre\n"
assert _fuente.count(_corte) == 1
exec(_fuente.split(_corte)[0])

T0 = time.time()
TODOS = lambda m: list(range(m))


def es_espacio(tr):
    """Dos ternas comparten a lo sumo un punto."""
    return all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(tr, 2))


def union(tr_l, a_l, tr_h, a_h, mixtas=()):
    """Pone primero los puntos de la primera parte. Corre los rótulos de la segunda."""
    n = len(a_l)
    tr = [tuple(T) for T in tr_l] + [tuple(n + x for x in T) for T in tr_h] + [tuple(T) for T in mixtas]
    assert es_espacio(tr)
    return n + len(a_h), tr, list(a_l) + list(a_h)


def restringido(tr, puntos):
    """Ternas contenidas en el conjunto, con rótulos nuevos en orden creciente."""
    pos = {x: i for i, x in enumerate(sorted(puntos))}
    return [tuple(pos[x] for x in T) for T in tr if all(x in pos for x in T)]


# ------------------------------------------------- Parte 1: núcleos malos de 7 puntos
print("Parte 1. Espacios malos de 7 puntos con pesos distintos.")
W = [4, 5, 6, 7, 8, 9, 10]
V = [T for T in T2 if T != (0, 2, 3)]
assert len(T2) == 7 and len(V) == 6 and es_espacio(T2)
# T2 con los pesos W es malo. Ningún prefijo propio es malo.
assert not pila_real(7, T2, W, TODOS(7))
assert primer_prefijo_malo(7, T2, W) == 7
VALIDOS = buenos(7, T2, W)
assert VALIDOS == [0, 1, 2, 3, 4, 5]
# El plano de Fano sin la recta 023 también es malo con los pesos W.
assert not pila_real(7, V, W, TODOS(7))
assert all(tercero(V, x, y) is None for x, y in ((0, 2), (0, 3), (2, 3)))
VALIDOS_V = buenos(7, V, W)
assert VALIDOS_V
print("   T2 con pesos", W, "no admite pila en el orden por peso.")
print("   Últimos puntos válidos de T2:", VALIDOS)
print("   T2 sin la recta 023, con los mismos pesos, tampoco admite pila en el orden por peso.")
print("   Sus puntos 0, 2 y 3 no son colineales de a dos. Sus últimos puntos válidos:", VALIDOS_V)

# ------------------------------------------------- Parte 2: Lema H
print("Parte 2. Lema H. Puntos livianos antes de un espacio pesado malo.")
N = sum(W) + 1
PESADO = [N * w for w in W]
# 2a. Todos los subconjuntos de 3 puntos de la copia liviana de T2, con sus ternas.
n2a = 0
for L in itertools.combinations(range(7), 3):
    m, tr, a = union(restringido(T2, L), [W[x] for x in L], T2, PESADO)
    assert a == sorted(a) and sum(a[:3]) < N
    assert not pila_real(m, tr, a, TODOS(m))
    n2a += 1
print("   Escala N =", N, ". Tres livianos de T2 y T2 pesado:", n2a, "espacios de 10 puntos. Ninguno admite pila.")
# 2b. Algunos subconjuntos de 4 puntos.
CUATRO = [(0, 1, 2, 3), (0, 1, 4, 6), (3, 4, 5, 6)][:max(1, min(3, ESCALA + 1))]
for L in CUATRO:
    m, tr, a = union(restringido(T2, L), [W[x] for x in L], T2, PESADO)
    assert not pila_real(m, tr, a, TODOS(m))
print("   Cuatro livianos de T2 y T2 pesado:", len(CUATRO), "espacios de 11 puntos. Ninguno admite pila.")

# 2c. Rectas mixtas entre livianos y pesados. El espacio pesado es T2 o V, con pesos malos.
rng2 = random.Random(2026121420)
N2C = 40 * ESCALA
mixtos = Counter()
for _ in range(N2C):
    liv = sorted(rng2.sample(range(1, 10), 3))
    n = sum(liv) + 1
    base = T2 if rng2.random() < 0.5 else V
    tr_l = [(0, 1, 2)] if rng2.random() < 0.3 else []
    mixtas = []
    if not tr_l:
        # Rectas con dos livianos y un pesado. Cada recta usa un pesado distinto.
        hs = rng2.sample(range(3, 10), 3)
        for (x, y), h in zip(((0, 1), (0, 2), (1, 2)), hs):
            if rng2.random() < 0.6:
                mixtas.append((x, y, h))
    if base is V:
        # Rectas con un liviano y dos pesados no colineales de V. Cada recta usa un liviano distinto.
        xs = rng2.sample(range(3), 3)
        for (p, q), x in zip(((0, 2), (0, 3), (2, 3)), xs):
            cand = (x, 3 + p, 3 + q)
            if rng2.random() < 0.6 and es_espacio(tr_l + [tuple(3 + z for z in T) for T in V] + mixtas + [cand]):
                mixtas.append(cand)
    m, tr, a = union(tr_l, liv, base, [n * w for w in W], mixtas)
    assert a == sorted(a) and sum(liv) < n
    assert not pila_real(m, tr, a, TODOS(m))
    mixtos["espacios"] += 1
    mixtos["con alguna recta mixta"] += bool(mixtas)
    mixtos["rectas mixtas"] += len(mixtas)
print("   Con rectas mixtas:", mixtos["espacios"], "espacios de 10 puntos,", mixtos["con alguna recta mixta"],
      "con alguna recta mixta,", mixtos["rectas mixtas"], "rectas mixtas en total. Ninguno admite pila.")

# 2d. La implicación del lema con pesos pesados al azar: pila del espacio completo implica pila del pesado.
N2D = 150 * ESCALA
impl = Counter()
for _ in range(N2D):
    liv = sorted(rng2.randint(1, 9) for _ in range(3))
    n = sum(liv) + 1
    base = T2 if rng2.random() < 0.5 else V
    b = sorted(rng2.choice(W + [4, 5, 6, 7, 8]) for _ in range(7)) if rng2.random() < 0.6 else pesos_al_azar(7, rng2)
    tr_l = [(0, 1, 2)] if rng2.random() < 0.3 else []
    mixtas = []
    if not tr_l:
        hs = rng2.sample(range(3, 10), 3)
        for (x, y), h in zip(((0, 1), (0, 2), (1, 2)), hs):
            if rng2.random() < 0.4:
                mixtas.append((x, y, h))
    m, tr, a = union(tr_l, liv, base, [n * w for w in b], mixtas)
    assert a == sorted(a)
    completo = pila_real(m, tr, a, TODOS(m))
    pesado = pila_real(7, base, b, TODOS(7))
    # Lema H: si el completo admite pila, el pesado también.
    assert pesado or not completo
    impl[("pesado con pila" if pesado else "pesado sin pila", "completo con pila" if completo else "completo sin pila")] += 1
print("   Pesos pesados al azar,", N2D, "espacios de 10 puntos:", sorted(impl.items()))
print("   El control no comprueba el ejemplo de 14 puntos. Usa a lo sumo 12 puntos.")

# ------------------------------------------------- Parte 3: Lema U
print("Parte 3. Lema U. Unión disjunta con orden libre.")
rng3 = random.Random(2026121421)
N3 = 1500 * ESCALA
uni = Counter()
for _ in range(N3):
    m1, m2 = rng3.choice((4, 5, 6, 7)), rng3.choice((3, 4, 5))
    tr1 = sistema_al_azar(m1, rng3, rng3.choice((0.5, 0.8, 1.0)))
    tr2 = sistema_al_azar(m2, rng3, rng3.choice((0.5, 0.8, 1.0)))
    tipo = rng3.randrange(3)
    if tipo == 0:
        a1, a2 = [rng3.randint(1, 12) for _ in range(m1)], [rng3.randint(1, 12) for _ in range(m2)]
    elif tipo == 1:
        a1, a2 = [100 + rng3.randrange(12) for _ in range(m1)], [100 + rng3.randrange(12) for _ in range(m2)]
    else:
        a1, a2 = [rng3.choice((1, 2, 3, 20, 21, 22)) for _ in range(m1)], [rng3.randint(1, 30) for _ in range(m2)]
    s1, s2 = TODOS(m1), TODOS(m2)
    rng3.shuffle(s1)
    rng3.shuffle(s2)
    if pila_real(m1, tr1, a1, s1) and pila_real(m2, tr2, a2, s2):
        m, tr, a = union(tr1, a1, tr2, a2)
        # Lema U: el orden del primero seguido del orden del segundo admite pila.
        assert pila_real(m, tr, a, s1 + [m1 + x for x in s2])
        uni["pares con pila en los dos órdenes"] += 1
    else:
        uni["pares descartados"] += 1
# Los dos núcleos de la Parte 1, cada uno con su último punto válido, hasta 12 puntos.
for f in VALIDOS:
    for k in (3, 4, 5):
        s1 = por_peso(7, f)
        tr2, a2 = restringe(T2, k), [N * w for w in W[:k]]
        m, tr, a = union(T2, W, tr2, a2)
        assert pila_real(m, tr, a, s1 + [7 + x for x in range(k)])
        uni["T2 reparado y un prefijo pesado de T2"] += 1
for clave in ("pares con pila en los dos órdenes", "pares descartados", "T2 reparado y un prefijo pesado de T2"):
    print("  ", clave + ":", uni[clave])
print("   La unión admitió pila con los dos órdenes seguidos en todos los casos.")

# ------------------------------------------------- Parte 4: Lema G
print("Parte 4. Lema G. Pesos lacunares.")
rng4 = random.Random(2026121422)


def regla_g(m, tr, a, rng):
    """Arma las disposiciones del Lema G. Devuelve si todas las transiciones son compatibles."""
    viejos = None
    for f in range(1, m):
        letras = TODOS(f)
        par = parejas(tr, f, set(letras))
        resto = [x for x in letras if x != f - 1]
        rng.shuffle(resto)
        palabra, vistos = [], set()
        # Primero va el bloque de la letra más pesada. Los demás bloques van al azar.
        for x in [f - 1] + resto:
            if x in vistos:
                continue
            palabra.append(x)
            vistos.add(x)
            if par.get(x) is not None:
                palabra.append(par[x])
                vistos.add(par[x])
        nuevos = cortes_reales(palabra, par, a)
        if viejos is not None and not ventana(viejos, nuevos, a[f - 1]):
            return False
        viejos = nuevos
    return True


N4 = 3000 * ESCALA
lac = Counter()
for _ in range(N4):
    m = rng4.choice((5, 6, 7, 8, 9, 10))
    if rng4.random() < 0.5:
        # Pesos con a_c >= a_{c-1} + a_{c-2}.
        a = sorted(rng4.randint(1, 5) for _ in range(2))
        while len(a) < m:
            a.append(a[-1] + a[-2] + rng4.randint(0, 3))
        tr = sistema_al_azar(m, rng4, rng4.choice((0.5, 0.8, 1.0)))
        lac["con pesos de crecimiento lacunar"] += 1
    else:
        # Pesos generales. Quedan solo las ternas que cumplen la hipótesis.
        a = pesos_al_azar(m, rng4) if rng4.random() < 0.5 else sorted(rng4.randint(1, 60) for _ in range(m))
        tr = [T for T in sistema_al_azar(m, rng4) if T[1] == T[2] - 1 or a[T[0]] + a[T[1]] <= a[T[2] - 1]]
        lac["con pesos generales y ternas filtradas"] += 1
    assert all(T[0] < T[1] < T[2] for T in tr)
    assert all(T[1] == T[2] - 1 or a[T[0]] + a[T[1]] <= a[T[2] - 1] for T in tr)
    assert regla_g(m, tr, a, rng4)
    assert pila_real(m, tr, a, TODOS(m))
    lac["ternas"] += len(tr)
for clave in ("con pesos de crecimiento lacunar", "con pesos generales y ternas filtradas", "ternas"):
    print("  ", clave + ":", lac[clave])
print("   La regla del Lema G dio transiciones compatibles en todos los casos.")

# ------------------------------------------------- Parte 5: Lema F'
print("Parte 5. Lema F'. Orden libre y a lo sumo una pareja en la palabra nueva.")
rng5 = random.Random(2026121423)


def bloques_libres(tr, centro, letras):
    """Bloques de la palabra del centro: parejas y letras sueltas."""
    par = parejas(tr, centro, set(letras))
    out, vistos = [], set()
    for x in letras:
        if x in vistos:
            continue
        vistos.add(x)
        if par.get(x) is None:
            out.append((x,))
        else:
            vistos.add(par[x])
            out.append((x, par[x]))
    return out, par


def construye(B, par_f, g, a):
    """Disposición A de la prueba del Lema F'. B es una lista de bloques. Devuelve la palabra de A."""
    pareja = sorted(set(par_f))
    if not pareja:
        # Caso 0: sin parejas. Las letras de B en su orden y g al final.
        return [x for b in B for x in b] + [g]
    if g in pareja:
        # Caso 1: la pareja contiene a g. Va g justo después de su compañera.
        z = par_f[g]
        out = []
        for b in B:
            for x in b:
                out.append(x)
                if x == z:
                    out.append(g)
        return out
    # Caso 2: pareja {x, y} sin g. La letra y pesa a lo sumo a_g.
    x, y = pareja
    if a[y] > a[g]:
        x, y = y, x
    assert a[y] <= a[g]
    ix = [i for i, b in enumerate(B) if x in b][0]
    iy = [i for i, b in enumerate(B) if y in b][0]
    assert ix != iy
    resto_x = [z for z in B[ix] if z != x]
    resto_y = [z for z in B[iy] if z != y]
    antes = [z for b in B[:min(ix, iy)] for z in b]
    medio = [z for b in B[min(ix, iy) + 1:max(ix, iy)] for z in b]
    despues = [z for b in B[max(ix, iy) + 1:] for z in b]
    if ix < iy:
        # Caso 2a: y sube hasta x. Las letras del medio corren a_y. La letra g va al final.
        return antes + resto_x + [x, y] + medio + resto_y + despues + [g]
    # Caso 2b: g ocupa el lugar de y. Las letras del medio corren a_g - a_y.
    return antes + resto_y + [g] + medio + [y, x] + resto_x + despues


N5 = 1200 * ESCALA
efe = Counter()
for _ in range(N5):
    m = rng5.choice((5, 6, 7, 8))
    tr = sistema_al_azar(m, rng5, rng5.choice((0.3, 0.6, 1.0)))
    tipo = rng5.randrange(3)
    if tipo == 0:
        a = [rng5.randint(1, 20) for _ in range(m)]
    elif tipo == 1:
        a = [100 + rng5.randrange(15) for _ in range(m)]
    else:
        a = [rng5.choice((1, 2, 3, 30, 31, 32, 33)) for _ in range(m)]
    orden = TODOS(m)
    rng5.shuffle(orden)
    for i in range(2, m):
        g, f = orden[i - 1], orden[i]
        bl_g, par_g = bloques_libres(tr, g, orden[:i - 1])
        bl_f, par_f = bloques_libres(tr, f, orden[:i])
        parejas_f = [b for b in bl_f if len(b) == 2]
        if len(parejas_f) > 1:
            efe["transiciones con dos parejas o más, omitidas"] += 1
            continue
        if parejas_f and g not in parejas_f[0] and min(a[z] for z in parejas_f[0]) > a[g]:
            efe["transiciones fuera de la hipótesis, omitidas"] += 1
            continue
        efe["transiciones dentro de la hipótesis"] += 1
        efe["con pareja que contiene al centro anterior"] += bool(parejas_f) and g in parejas_f[0]
        efe["con pareja sin el centro anterior"] += bool(parejas_f) and g not in parejas_f[0]
        for B in itertools.permutations(bl_g):
            palabra_B = [x for b in B for x in b]
            palabra_A = construye(list(B), par_f, g, a)
            assert sorted(palabra_A) == sorted(orden[:i])
            # Cada pareja de la palabra nueva va seguida en la palabra de A.
            assert all(abs(palabra_A.index(x) - palabra_A.index(y)) == 1 for x, y in par_f.items())
            # Toda disposición de la palabra anterior tiene la continuación de la prueba.
            assert ventana(cortes_reales(palabra_B, par_g, a), cortes_reales(palabra_A, par_f, a), a[g])
            efe["disposiciones de la palabra anterior"] += 1
for clave in ("transiciones dentro de la hipótesis", "con pareja que contiene al centro anterior",
              "con pareja sin el centro anterior", "disposiciones de la palabra anterior",
              "transiciones con dos parejas o más, omitidas", "transiciones fuera de la hipótesis, omitidas"):
    print("  ", clave + ":", efe[clave])
print("   La disposición de la prueba fue compatible en todos los casos.")

# La hipótesis sobre el peso hace falta: ejemplo fijo de 4 puntos.
tr_n, a_n = [(0, 1, 3)], [5, 5, 1, 1]
# Orden 0, 1, 2, 3. El centro anterior es 2, de peso 1. La pareja {0, 1} no lo contiene y pesa más.
assert not pila_real(4, tr_n, a_n, [0, 1, 2, 3])
# Con el centro anterior dentro de la pareja, el orden admite pila.
assert pila_real(4, tr_n, a_n, [2, 0, 1, 3])
print("   Ejemplo de 4 puntos: terna 013, pesos 5, 5, 1, 1. El orden 0, 1, 2, 3 no admite pila. El orden 2, 0, 1, 3 sí.")


def aciclico(m, rng):
    """Sistema de ternas acíclico al azar. Cada terna nueva une tres componentes del grafo de incidencia."""
    comp = list(range(m))

    def raiz(x):
        while comp[x] != x:
            x = comp[x]
        return x

    tr, dens = [], rng.choice((0.3, 0.6, 1.0))
    cand = list(itertools.combinations(range(m), 3))
    rng.shuffle(cand)
    for T in cand:
        raices = sorted({raiz(x) for x in T})
        if len(raices) == 3 and rng.random() < dens:
            tr.append(T)
            comp[raices[1]] = comp[raices[2]] = raices[0]
    return tr


def orden_de_cierre(m, tr, rng):
    """Orden de la prueba del Corolario D. No usa el modo en que se generó el sistema."""
    puestos, orden = set(), []
    while len(orden) < m:
        listas = [T for T in tr if len(puestos & set(T)) == 1]
        if listas:
            # Paso 1: una terna con exactamente un punto insertado recibe sus otros dos puntos.
            nuevos = [x for x in rng.choice(listas) if x not in puestos]
            rng.shuffle(nuevos)
        else:
            # Paso 2: un punto cualquiera.
            nuevos = [rng.choice([x for x in range(m) if x not in puestos])]
        orden += nuevos
        puestos.update(nuevos)
    return orden


N5B = 1500 * ESCALA
aci = Counter()
for _ in range(N5B):
    m = rng5.choice((6, 7, 8, 9, 10))
    tr = aciclico(m, rng5)
    orden = orden_de_cierre(m, tr, rng5)
    assert es_espacio(tr)
    tipo = rng5.randrange(4)
    if tipo == 0:
        a = [rng5.randint(1, 30) for _ in range(m)]
    elif tipo == 1:
        a = [100 + rng5.randrange(15) for _ in range(m)]
    elif tipo == 2:
        a = [rng5.choice((1, 2, 3, 30, 31, 32, 33)) for _ in range(m)]
    else:
        a = [2 ** rng5.randrange(8) for _ in range(m)]
    # Cada punto cierra a lo sumo una terna y su centro anterior está en ella.
    for i in range(1, m):
        cierra = [T for T in tr if orden[i] in T and all(z in orden[:i + 1] for z in T)]
        assert len(cierra) <= 1 and all(orden[i - 1] in T for T in cierra)
    assert pila_real(m, tr, a, orden)
    aci["sistemas acíclicos"] += 1
    aci["ternas"] += len(tr)
print("   Sistemas acíclicos con su orden de cierre simple:", aci["sistemas acíclicos"], "sistemas,", aci["ternas"],
      "ternas. Todos admiten pila.")
print("Fin. Segundos:", round(time.time() - T0, 1))
