#!/usr/bin/env python3
"""Control de PEGADOS_Y_DOMINANCIA.md.

Ningún humano revisó este archivo.
Usa las funciones de control_ultimo_punto_libre.py y de control_criterio_sin_pesos.py.
Los dos archivos deben estar en la misma carpeta.
Usa a lo sumo 12 puntos.
Comprueba ejemplos. No prueba ningún enunciado general.
Uso: python3 -B control_pegados.py
"""
import math
import os
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
_fuente = open(os.path.join(AQUI, "control_ultimo_punto_libre.py")).read()
_corte = "# ------------------------------------------------- Parte 1: último punto libre\n"
assert _fuente.count(_corte) == 1
exec(_fuente.split(_corte)[0])

T0 = time.time()


def es_espacio(tr):
    """Dos ternas comparten a lo sumo un punto."""
    return all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(tr, 2))


def restringe_a(tr, a, orden, puntos):
    """Restricción a un conjunto de puntos. Devuelve ternas, pesos y orden inducido, con rótulos nuevos."""
    pos = {x: i for i, x in enumerate(sorted(puntos))}
    tr2 = [tuple(sorted(pos[x] for x in T)) for T in tr if all(x in pos for x in T)]
    a2 = [a[x] for x in sorted(puntos)]
    return len(pos), tr2, a2, [pos[x] for x in orden if x in pos]


def orden_con_pila(m, tr, a, rng, intentos=60, primero=None):
    """Busca al azar un orden de inserción con pila anidada. Puede fijar el primer punto."""
    resto = [x for x in range(m) if x != primero]
    for _ in range(intentos):
        rng.shuffle(resto)
        o = ([primero] if primero is not None else []) + resto
        if pila_real(m, tr, a, o):
            return list(o)
    return None


# ------------------------------------------------- Dominancia con enteros empaquetados
def prepara(n):
    """Vector del punto x: la coordenada k vale 1 si x está entre los k más pesados. Ocho bits por coordenada."""
    vec = [sum(1 << (8 * (k - 1)) for k in range(1, n + 1) if x >= n - k) for x in range(n)]
    alto = sum(0x80 << (8 * (k - 1)) for k in range(1, n + 1))
    return vec, alto


def pila_dom(n, tr, orden):
    """Decide si el orden admite pila de dominancia. El rótulo de cada punto es su lugar en el orden de pesos."""
    vec, alto = prepara(n)
    por_punto = [[] for _ in range(n)]
    for (x, y, z) in tr:
        por_punto[x].append((y, z))
        por_punto[y].append((x, z))
        por_punto[z].append((x, y))
    memo = {}

    def rec(k, viejos):
        if k == n:
            return True
        key = (k, viejos)
        if key in memo:
            return memo[key]
        dentro = set(orden[:k])
        masas, usadas = [], set()
        for x, y in por_punto[orden[k]]:
            if x in dentro and y in dentro:
                masas.append(vec[x] + vec[y])
                usadas.update((x, y))
        masas += [vec[x] for x in orden[:k] if x not in usadas]
        w = vec[orden[k - 1]]
        libre, nuevos = [True] * len(masas), []

        def arma(tot, i):
            if len(nuevos) == len(masas):
                return rec(k + 1, tuple(nuevos))
            probadas = set()
            for b, mb in enumerate(masas):
                if not libre[b] or mb in probadas:
                    continue
                probadas.add(mb)
                e, i2, ok = tot + mb, i, True
                while i2 < len(viejos):
                    v = viejos[i2]
                    if ((e | alto) - v) & alto != alto:        # no vale v <= e
                        break
                    if (((v + w) | alto) - e) & alto != alto:  # no vale e <= v + w
                        ok = False
                        break
                    i2 += 1
                if not ok:
                    continue
                libre[b] = False
                nuevos.append(e)
                r = arma(e, i2)
                libre[b] = True
                nuevos.pop()
                if r:
                    return True
            return False

        memo[key] = arma(0, 0)
        return memo[key]

    return rec(1, ())


def cumple_nc(n, tr, orden):
    """Condición necesaria: si g precede a f, toda pareja {x, y} de la palabra de f cumple min(x, y) <= g."""
    lugar = {x: i for i, x in enumerate(orden)}
    for i in range(2, n):
        f, g = orden[i], orden[i - 1]
        for T in tr:
            if f in T:
                x, y = [z for z in T if z != f]
                if lugar[x] < i and lugar[y] < i and min(x, y) > g:
                    return False
    return True


# ------------------------------------------------- Parte 1: Lema H'
print("Parte 1. Lema H': restricción pesada con orden libre.")
rng1 = random.Random(2026121431)
con_pila = sin_pila = 0
while con_pila < 400:
    nl, nh = rng1.randint(1, 4), rng1.randint(3, 6)
    m = nl + nh
    tr = sistema_al_azar(m, rng1, rng1.choice((0.7, 1.0)))
    pts = list(range(m))
    rng1.shuffle(pts)
    L, H = pts[:nl], pts[nl:]
    a = [0] * m
    for x in L:
        a[x] = rng1.randint(1, 4)
    N = sum(a[x] for x in L) + 1
    for x in H:
        a[x] = N * rng1.randint(1, 6)
    orden = list(range(m))
    rng1.shuffle(orden)                       # orden libre: livianos y pesados intercalados
    if not pila_real(m, tr, a, orden):
        sin_pila += 1
        continue
    con_pila += 1
    mh, trh, ah, oh = restringe_a(tr, a, orden, H)
    assert pila_real(mh, trh, ah, oh), (tr, a, orden, H)
print("   Órdenes al azar con pila en el espacio completo:", con_pila)
print("   En todos, la restricción pesada tiene pila con el orden inducido.")
print("   Órdenes al azar sin pila, descartados:", sin_pila)
TRD = [(0, 1, 4), (0, 3, 5), (1, 2, 5), (2, 3, 4)]
AD = [4, 201, 105, 203, 203, 1]
assert es_espacio(TRD) and pila_real(6, TRD, AD, [0, 5, 3, 4, 1, 2])
assert math.gcd(AD[1], math.gcd(AD[2], math.gcd(AD[3], AD[4]))) == 1 and AD[0] + AD[5] == 5
mh, trh, ah, oh = restringe_a(TRD, AD, [0, 5, 3, 4, 1, 2], [1, 2, 3, 4])
assert not pila_real(mh, trh, ah, oh)
print("   Sin divisibilidad la conclusión falla: ejemplo de 6 puntos comprobado. Divisor común de los pesados: 1.")

# ------------------------------------------------- Parte 2: Lema V
print("Parte 2. Lema V: pegado por un punto.")
rng2 = random.Random(2026121432)
pegados = descartes = 0
while pegados < 400:
    m1, m2 = rng2.randint(3, 6), rng2.randint(3, 6)
    tr1, tr2 = sistema_al_azar(m1, rng2), sistema_al_azar(m2, rng2)
    a1, a2 = pesos_al_azar(m1, rng2), pesos_al_azar(m2, rng2)
    rng2.shuffle(a1)
    rng2.shuffle(a2)
    p1, p2 = rng2.randrange(m1), rng2.randrange(m2)
    a2[p2] = a1[p1]                            # el punto común tiene un solo peso
    o1 = orden_con_pila(m1, tr1, a1, rng2)
    o2 = orden_con_pila(m2, tr2, a2, rng2, primero=p2)
    if o1 is None or o2 is None:
        descartes += 1
        continue
    # Rótulos del pegado: S1 conserva los suyos; el punto x de S2 distinto de p2 pasa a m1 + (lugar entre los demás).
    otros = [x for x in range(m2) if x != p2]
    nuevo = {x: m1 + i for i, x in enumerate(otros)}
    nuevo[p2] = p1
    tr = [tuple(T) for T in tr1] + [tuple(sorted(nuevo[x] for x in T)) for T in tr2]
    assert es_espacio(tr)
    a = list(a1) + [a2[x] for x in otros]
    orden = list(o1) + [nuevo[x] for x in o2[1:]]
    assert pila_real(m1 + m2 - 1, tr, a, orden), (tr, a, orden)
    pegados += 1
print("   Pegados con pila en las dos piezas:", pegados, "- todos tienen pila con el orden del lema.")
print("   Casos sin orden hallado en alguna pieza, descartados:", descartes)

# ------------------------------------------------- Parte 3: Lema W
print("Parte 3. Lema W: livianos primero, rectas mixtas con un solo punto pesado.")
rng3 = random.Random(2026121433)
hechos = descartes = con_mixtas = 0
while hechos < 300:
    nl, nh = rng3.randint(2, 5), rng3.randint(2, 5)
    m = nl + nh
    L, H = list(range(nl)), list(range(nl, m))
    cand = [T for T in itertools.combinations(range(m), 3) if sum(x >= nl for x in T) in (0, 1, 3)]
    rng3.shuffle(cand)
    tr, pares = [], set()
    for T in cand:
        ps = list(itertools.combinations(T, 2))
        if rng3.random() < 0.8 and not any(q in pares for q in ps):
            tr.append(T)
            pares.update(ps)
    a = [rng3.randint(1, 5) for _ in L]
    suma_l = sum(a)
    a += [suma_l + rng3.randint(0, 2 * suma_l) for _ in H]
    ol, oh = L[:], H[:]
    rng3.shuffle(ol)
    rng3.shuffle(oh)
    m3, tr3, a3, o3 = restringe_a(tr, a, oh, H)
    m4, tr4, a4, o4 = restringe_a(tr, a, ol + [oh[0]], L + [oh[0]])
    if not (pila_real(m3, tr3, a3, o3) and pila_real(m4, tr4, a4, o4)):
        descartes += 1
        continue
    assert pila_real(m, tr, a, ol + oh), (tr, a, ol, oh)
    hechos += 1
    con_mixtas += any(0 < sum(x >= nl for x in T) < 3 for T in tr)
print("   Espacios que cumplen las hipótesis:", hechos, "- con alguna recta mixta:", con_mixtas)
print("   Todos tienen pila con los livianos primero. Descartados por las hipótesis (iii) o (iv):", descartes)

# ------------------------------------------------- Parte 4: dominancia con orden libre
print("Parte 4. Dominancia con orden libre.")
rng4 = random.Random(2026121434)
dom = dom_y_real = restricciones = 0
for _ in range(4000):
    m = rng4.randint(5, 8)
    tr = sistema_al_azar(m, rng4, rng4.choice((0.7, 1.0)))
    orden = list(range(m))
    rng4.shuffle(orden)
    if pila_dom(m, tr, orden):
        dom += 1
        assert cumple_nc(m, tr, orden), (tr, orden)
        for k in range(3, m):                  # Lema S: restricción a los k puntos más pesados
            mk, trk, _, ok = restringe_a(tr, list(range(m)), orden, list(range(m - k, m)))
            assert pila_dom(mk, trk, ok), (tr, orden, k)
            restricciones += 1
        for _ in range(3):                     # una pila de dominancia vale para todo peso con ese orden de pesos
            assert pila_real(m, tr, pesos_al_azar(m, rng4), orden), (tr, orden)
            dom_y_real += 1
print("   Órdenes al azar con pila de dominancia:", dom, "de 4000. Todos cumplen la condición necesaria.")
print("   Pesos al azar con ese orden de pesos:", dom_y_real, "- todos dan pila real anidada.")
print("   Restricciones a los k puntos más pesados:", restricciones, "- todas tienen pila de dominancia con el orden inducido.")

vistos, rotulados = set(), []
for perm in itertools.permutations(range(7)):
    tr = tuple(sorted(rotula(T2, perm)))
    if tr not in vistos:
        vistos.add(tr)
        rotulados.append(list(tr))
assert len(rotulados) == 30


def orden_fano(tr, peso_de, al_reves=False):
    """Cuadrángulo por peso, después la recta de los dos puntos más pesados. El punto de M0 no va en el medio."""
    idx = sorted(range(7), key=lambda x: (peso_de[x], x))
    x6, x7 = idx[5], idx[6]
    recta = next(T for T in tr if x6 in T and x7 in T)
    t = next(z for z in recta if z not in (x6, x7))
    Q = [x for x in idx if x not in recta]
    m0 = sorted([tuple(sorted(Q[:2])), tuple(sorted(Q[2:]))])
    empareja = lambda p: sorted(tuple(sorted(set(T) - {p})) for T in tr if p in T and p not in Q and set(T) - {p} <= set(Q))
    l1, l2 = (x7, x6) if empareja(x7) == m0 else (x6, x7)
    if al_reves:
        l1, l2 = l2, l1
    return Q + [l1, l2, t]


sirve = por_peso_sirve = reves = 0
for tr in rotulados:
    sirve += pila_dom(7, tr, orden_fano(tr, list(range(7))))
    reves += pila_dom(7, tr, orden_fano(tr, list(range(7)), True))
    por_peso_sirve += pila_dom(7, tr, list(range(7)))
assert sirve == 30
print("   Plano de Fano: 30 rotulados. La regla da pila de dominancia en", sirve)
print("   El orden por peso da pila de dominancia en", por_peso_sirve, "- la regla con los dos pesados al revés en", reves)
casos = 0
for _ in range(3000):
    a = [rng4.choice((rng4.randint(1, 6), rng4.randint(1, 60), 100 + rng4.randint(0, 12), rng4.randint(1, 1000))) for _ in range(7)]
    assert pila_real(7, T2, a, orden_fano(T2, a)), a
    casos += 1
print("   Plano de Fano con pesos al azar, sin ordenar:", casos, "- la regla da pila real en todos.")

# ------------------------------------------------- Parte 5: la reparación local falla con 10 puntos
print("Parte 5. Reparación local y reparación final.")
TR10 = [(0, 1, 6), (0, 7, 8), (1, 4, 7), (1, 5, 8), (2, 3, 7), (2, 6, 8), (3, 4, 8), (3, 5, 9), (4, 6, 9), (5, 6, 7)]
assert es_espacio(TR10)
for a in ([6, 8, 9, 10, 11, 12, 13, 14, 20, 21], [3, 4, 4, 5, 5, 6, 6, 6, 10, 10]):
    assert a == sorted(a)
    assert primer_prefijo_malo(10, TR10, a) == 9
    assert regla_estrella(10, TR10, a) == (0, 9)
    local = [1, 2, 3, 4, 5, 6, 7, 8, 0, 9]
    final = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    assert not pila_real(10, TR10, a, local)
    assert pila_real(10, TR10, a, final)
    assert not cumple_nc(10, TR10, local)
    print("   Pesos", a, "- primer prefijo malo de 9 puntos, t = 0.")
    print("      Orden local 1..8, 0, 9: sin pila. Orden final 1..9, 0: con pila. Últimos puntos válidos:", buenos(10, TR10, a))

# ------------------------------------------------- Parte 6: todos los sistemas de ternas rotulados de hasta 8 puntos
print("Parte 6. Dominancia en todos los sistemas de ternas rotulados de hasta 8 puntos.")


def recorre(n):
    """Recorre todos los conjuntos de ternas donde dos ternas comparten a lo sumo un punto."""
    T = list(itertools.combinations(range(n), 3))
    choca = [0] * len(T)
    for i, S in enumerate(T):
        for j, U in enumerate(T):
            if i != j and len(set(S) & set(U)) >= 2:
                choca[i] |= 1 << j
    elegidas = []

    def rec(libres):
        yield [T[i] for i in elegidas]
        while libres:
            b = libres & -libres
            libres ^= b
            elegidas.append(b.bit_length() - 1)
            yield from rec(libres & ~choca[b.bit_length() - 1])
            elegidas.pop()

    yield from rec((1 << len(T)) - 1)


for n in (6, 7, 8):
    tot = peso = ultimo = 0
    for tr in recorre(n):
        tot += 1
        if pila_dom(n, tr, list(range(n))):
            peso += 1
        else:
            assert any(pila_dom(n, tr, por_peso(n, f)) for f in range(n)), tr
            ultimo += 1
    print("   n = %d: %d sistemas. Orden por peso: %d. Con un último punto: %d. Sin pila de dominancia: 0." % (n, tot, peso, ultimo))

# ------------------------------------------------- Parte 7: recta mixta con dos puntos pesados
print("Parte 7. Ejemplo B6: una recta mixta con dos puntos pesados.")
TR6 = [(1, 3, 5), (0, 2, 5)]
A6 = [1, 4, 6, 4, 2, 2]
m5, tr5, a5, o5 = restringe_a(TR6, A6, [1, 2, 3, 4, 5], [1, 2, 3, 4, 5])
assert pila_real(m5, tr5, a5, o5)
assert not pila_real(6, TR6, A6, [0, 1, 2, 3, 4, 5])
assert pila_real(6, TR6, A6, [1, 2, 3, 4, 5, 0])
assert pila_real(6, TR6, A6, [0, 1, 2, 3, 5, 4])
con = sum(1 for o in itertools.permutations(range(6)) if pila_real(6, TR6, A6, list(o)))
print("   La restricción pesada tiene pila con el orden 1..5. El orden 0, 1..5 no tiene pila.")
print("   Los órdenes 1..5, 0 y 0,1,2,3,5,4 tienen pila. Órdenes con pila: %d de 720." % con)

# ------------------------------------------------- Parte 8: primer punto libre en el plano de Fano
print("Parte 8. Plano de Fano: todo punto puede ser el primero.")
pares = 0
for tr in rotulados:
    for p in range(7):
        resto = [x for x in range(7) if x != p]
        assert any(pila_dom(7, tr, [p] + list(o)) for o in itertools.permutations(resto)), (tr, p)
        pares += 1
print("   Pares (rotulado, primer punto) con pila de dominancia:", pares, "de 210.")
# Dos planos de Fano pegados por un punto: 13 puntos. No se computa. Sale del Lema V y de esta parte.

# ------------------------------------------------- Parte 9: el ejemplo de 14 puntos, por piezas
print("Parte 9. Ejemplo de 14 puntos de DOS_NUCLEOS, por piezas de 7 y 8 puntos.")
W = [4, 5, 6, 7, 8, 9, 10]
W50 = [50 * x for x in W]
assert not pila_real(7, T2, W, list(range(7)))                    # el plano es malo en el orden por peso
t, k = regla_estrella(7, T2, W)
assert k == 7
estrella = por_peso(7, t)
assert pila_real(7, T2, W, estrella) and pila_real(7, T2, W50, estrella)   # piezas del primer orden (Lema U)
assert pila_real(8, T2, W + [450], [0, 1, 2, 3, 4, 5, 7, 6])              # plano liviano más el punto h
assert pila_real(7, T2, W50, [5, 0, 1, 2, 3, 4, 6])                       # plano pesado, empieza en h
print("   Primer orden: cada plano con la regla estrella tiene pila. Punto movido de cada plano:", t)
print("   Segundo orden: la pieza de 8 puntos y la pieza de 7 puntos tienen pila.")
# Prefijo de 12 puntos del segundo orden. Rótulos: plano liviano 0..6, plano pesado 7..13, h = 12.
TR14 = [tuple(T) for T in T2] + [tuple(x + 7 for x in T) for T in T2]
orden14 = [0, 1, 2, 3, 4, 5, 12, 6, 7, 8, 9, 10, 11, 13]
m12, tr12, a12, o12 = restringe_a(TR14, W + W50, orden14[:12], orden14[:12])
assert m12 == 12 and pila_real(m12, tr12, a12, o12)
m12, tr12, a12, o12 = restringe_a(TR14, W + W50, sorted(orden14[:12]), orden14[:12])
print("   Prefijo de 12 puntos del segundo orden: con pila. El mismo conjunto en su orden por peso:",
      "con pila." if pila_real(m12, tr12, a12, o12) else "sin pila.")

# ------------------------------------------------- Parte 10: primer punto libre por dominancia
print("Parte 10. Primer punto libre por dominancia en todos los sistemas de ternas rotulados de 6, 7 y 8 puntos.")


def familia_con_primero(n, tr, p):
    """0: p y el orden por peso. 1: además un último punto libre. 2: otro orden que empieza en p. 3: ninguno."""
    resto = [x for x in range(n) if x != p]
    if pila_dom(n, tr, [p] + resto):
        return 0
    for f in resto:
        if pila_dom(n, tr, [p] + [x for x in resto if x != f] + [f]):
            return 1
    if any(pila_dom(n, tr, [p] + list(o)) for o in itertools.permutations(resto)):
        return 2
    return 3


for n in (6, 7, 8):
    cuenta = [0, 0, 0, 0]
    for tr in recorre(n):
        for p in range(n):
            cuenta[familia_con_primero(n, tr, p)] += 1
    assert cuenta[3] == 0
    print("   n = %d: %d pares. Orden por peso: %d. Con un último punto: %d. Otro orden: %d. Sin orden: 0." % (n, sum(cuenta), cuenta[0], cuenta[1], cuenta[2]))

# ------------------------------------------------- Parte 11: con 9 puntos el primer punto no es libre por dominancia
print("Parte 11. Sistema de Steiner de 9 puntos: el punto 8 no puede ir primero por dominancia.")
TR9 = [(0, 1, 3), (0, 2, 7), (0, 4, 6), (0, 5, 8), (1, 2, 6), (1, 4, 5), (1, 7, 8), (2, 3, 5), (2, 4, 8), (3, 4, 7), (3, 6, 8), (5, 6, 7)]
assert es_espacio(TR9) and len(TR9) == 12
assert not any(pila_dom(9, TR9, [8] + list(o)) for o in itertools.permutations(range(8)))
assert all(familia_con_primero(9, TR9, p) < 3 for p in range(8))
print("   Ninguno de los 40320 órdenes que empiezan en 8 tiene pila de dominancia. Los otros 8 puntos pueden ir primeros.")

# ------------------------------------------------- Parte 12: Lema R, pegado por una recta
print("Parte 12. Lema R: pegado por una recta.")
rng12 = random.Random(2026121442)


def orden_al_azar_con(m, tr, a, rng, fijo_al_frente, fijo_al_final, intentos=80):
    """Busca un orden con pila con un comienzo y un final prescritos."""
    medio = [x for x in range(m) if x not in fijo_al_frente and x not in fijo_al_final]
    for _ in range(intentos):
        rng.shuffle(medio)
        frente = list(fijo_al_frente)
        rng.shuffle(frente)
        o = frente + medio + list(fijo_al_final)
        if pila_real(m, tr, a, o):
            return o
    return None


hechos = descartes = 0
while hechos < 300:
    m1, m2 = rng12.randint(4, 6), rng12.randint(4, 6)
    tr1, tr2 = sistema_al_azar(m1, rng12), sistema_al_azar(m2, rng12)
    if not tr1 or not tr2:
        continue
    l1, l2 = list(rng12.choice(tr1)), list(rng12.choice(tr2))
    rng12.shuffle(l2)
    a1, a2 = pesos_al_azar(m1, rng12), pesos_al_azar(m2, rng12)
    rng12.shuffle(a1)
    rng12.shuffle(a2)
    for x, y in zip(l1, l2):
        a2[y] = a1[x]                              # los puntos comunes tienen un solo peso
    o1 = orden_al_azar_con(m1, tr1, a1, rng12, [], [rng12.choice(l1)])
    o2 = orden_al_azar_con(m2, tr2, a2, rng12, l2, [])
    if o1 is None or o2 is None:
        descartes += 1
        continue
    otros = [x for x in range(m2) if x not in l2]
    nuevo = {x: m1 + i for i, x in enumerate(otros)}
    nuevo.update(dict(zip(l2, l1)))
    tr = sorted(set(tuple(sorted(T)) for T in tr1) | set(tuple(sorted(nuevo[x] for x in T)) for T in tr2))
    assert es_espacio(tr) and len(tr) == len(tr1) + len(tr2) - 1
    a = list(a1) + [a2[x] for x in otros]
    orden = list(o1) + [nuevo[x] for x in o2[3:]]
    assert pila_real(m1 + m2 - 3, tr, a, orden), (tr, a, orden)
    hechos += 1
print("   Pegados que cumplen las dos hipótesis:", hechos, "- todos tienen pila con el orden del lema. Descartados:", descartes)
TRF = [(0, 1, 2), (0, 3, 5), (0, 4, 6), (1, 3, 6), (1, 4, 5), (2, 3, 4), (2, 5, 6)]
AF = [3, 3, 10, 1, 10, 2, 30]
assert es_espacio(TRF)
con_recta = [list(u) + list(o) for u in itertools.permutations((0, 4, 6)) for o in itertools.permutations((1, 2, 3, 5))]
assert len(con_recta) == 144 and not any(pila_real(7, TRF, AF, o) for o in con_recta)
assert any(pila_real(7, TRF, AF, list(o)) for o in itertools.permutations(range(7)))
print("   Plano de Fano con pesos", AF, "- ningún orden que empieza con la recta 046 tiene pila, de 144. Otro orden sí.")

# ------------------------------------------------- Parte 13: Lema P3
print("Parte 13. Lema P3: los tres primeros puntos.")
rng13 = random.Random(2026121443)
hechos = con_pareja = 0
while hechos < 400:
    m = rng13.randint(5, 8)
    tr = sistema_al_azar(m, rng13, rng13.choice((0.7, 1.0)))
    a = pesos_al_azar(m, rng13)
    rng13.shuffle(a)
    o = list(range(m))
    rng13.shuffle(o)
    if not pila_real(m, tr, a, o):
        continue
    p1, p2, p3 = o[:3]
    assert pila_real(m, tr, a, [p2, p1, p3] + o[3:])
    if tuple(sorted((p1, p3, o[3]))) in {tuple(sorted(T)) for T in tr}:
        assert pila_real(m, tr, a, [p3, p2, p1] + o[3:]), (tr, a, o)     # la palabra de p4 tiene la pareja {p1, p3}
        con_pareja += 1
    else:
        assert pila_real(m, tr, a, [p3, p1, p2] + o[3:]), (tr, a, o)
    hechos += 1
print("   Órdenes al azar con pila:", hechos, "- en todos sirve el orden que indica el lema. Casos con la pareja {p1, p3}:", con_pareja)

print("Fin. Segundos: %.1f" % (time.time() - T0))
