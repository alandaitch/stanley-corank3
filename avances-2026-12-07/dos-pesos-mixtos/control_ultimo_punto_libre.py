#!/usr/bin/env python3
"""Control de ULTIMO_PUNTO_LIBRE.md.

Ningún humano revisó este archivo.
Usa las funciones de control_criterio_sin_pesos.py, que debe estar en la misma carpeta.
Uso: python3 -B control_ultimo_punto_libre.py [--escala K]
La escala multiplica el tamaño de las muestras al azar. La escala 1 tarda menos de un minuto.
"""
import bisect
import itertools
import os
import random
import sys
import time
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(AQUI, "control_criterio_sin_pesos.py")).read().split("rng = random.Random")[0])

ESCALA = int(sys.argv[sys.argv.index("--escala") + 1]) if "--escala" in sys.argv else 1
rng = random.Random(2026121402)
T0 = time.time()


# ---------------------------------------------------------------- utilidades
def sistema_al_azar(m, rng, dens=1.0):
    """Sistema triple parcial al azar: dos ternas comparten a lo sumo un punto."""
    pares, tr = set(), []
    cand = list(itertools.combinations(range(m), 3))
    rng.shuffle(cand)
    for T in cand:
        ps = [(T[0], T[1]), (T[0], T[2]), (T[1], T[2])]
        if any(p in pares for p in ps) or rng.random() > dens:
            continue
        tr.append(T)
        pares.update(ps)
    return tr


def sistema_grande(m, rng):
    """El mayor de 20 sistemas voraces. Es maximal: no admite otra terna. No siempre es máximo."""
    return max((sistema_al_azar(m, rng) for _ in range(20)), key=len)


def pesos_al_azar(m, rng):
    """Pesos ordenados de seis tipos: casi iguales, con empates, generales y en tres escalas."""
    t = rng.randrange(6)
    if t == 0:
        return sorted(10**6 + e for e in rng.sample(range(1000), m))
    if t == 1:
        return sorted(10**6 + rng.randrange(12) for _ in range(m))
    if t == 2:
        return sorted(rng.randint(1, 40) for _ in range(m))
    if t == 3:
        return sorted(rng.randint(1, 6) for _ in range(m))
    if t == 4:
        return sorted(rng.choice((rng.randint(1, 5), rng.randint(50, 60), rng.randint(500, 520))) for _ in range(m))
    return sorted(100 + rng.randrange(40) for _ in range(m))


def por_peso(m, f):
    """Orden de inserción por peso con f al final."""
    return [x for x in range(m) if x != f] + [f]


def buenos(m, tr, a):
    """Últimos puntos f con pila real en el orden por peso."""
    return [f for f in range(m) if pila_real(m, tr, a, por_peso(m, f))]


def tercero(tr, x, y):
    for T in tr:
        if x in T and y in T:
            return [z for z in T if z != x and z != y][0]
    return None


def restringe(tr, k):
    return [T for T in tr if max(T) < k]


def primer_prefijo_malo(m, tr, a):
    """Menor k tal que los k puntos más livianos, en su orden, no admiten pila. None si no hay."""
    for k in range(3, m + 1):
        if not pila_real(k, restringe(tr, k), a[:k], list(range(k))):
            return k
    return None


def regla_estrella(m, tr, a):
    """Sin prefijo malo: el punto más pesado. Si no: la regla del tercero dentro del primer prefijo malo."""
    k = primer_prefijo_malo(m, tr, a)
    if k is None:
        return m - 1, None
    t = tercero(restringe(tr, k), k - 1, k - 2)
    return (t if t is not None else k - 1), k


# ------------------------------------------------- Parte 1: último punto libre
print("Parte 1. Inserción por peso con último punto libre. Rectas de tres puntos, pesos enteros.")
muestras = [("STS(9)", 9, 4000, "s9"), ("maximal", 8, 3000, "max"), ("maximal", 9, 3000, "max"),
            ("maximal", 10, 1500, "max"), ("maximal", 11, 600, "max"), ("maximal", 12, 300, "max"),
            ("densidad 0,7", 10, 1000, 0.7), ("densidad 0,8", 12, 200, 0.8)]
total1 = 0
fallas_regla = Counter({"regla estrella": 0})
prefijos = Counter()
tipos_prefijo = Counter()
for nombre, m, n, modo in muestras:
    hist = Counter()
    for _ in range(n * ESCALA):
        if modo == "s9":
            p = list(range(9))
            rng.shuffle(p)
            tr = rotula(S9, dict(enumerate(p)))
        elif modo == "max":
            tr = sistema_grande(m, rng)
        else:
            tr = sistema_al_azar(m, rng, modo)
        a = pesos_al_azar(m, rng)
        b = buenos(m, tr, a)
        assert b, ("sin último punto válido", tr, a)
        hist[len(b)] += 1
        total1 += 1
        t = tercero(tr, m - 1, m - 2)
        reglas = {"el más pesado": m - 1, "el más liviano": 0, "tercero de los dos más pesados": t if t is not None else m - 1}
        for r, f in reglas.items():
            fallas_regla[r] += f not in b
        if m - 1 not in b:
            # El orden completo no tiene pila: hay un primer prefijo malo.
            f, k = regla_estrella(m, tr, a)
            prefijos["con prefijo malo"] += 1
            prefijos["prefijo malo propio"] += k < m
            prefijos["colineales"] += tercero(restringe(tr, k), k - 1, k - 2) is not None
            tipos_prefijo[(k, len(restringe(tr, k)))] += 1
            fallas_regla["regla estrella"] += f not in b
    print("   %-13s m = %2d casos %6d cantidad de últimos puntos válidos: %s" % (nombre, m, n * ESCALA, sorted(hist.items())))
print("   Total", total1, "casos. Ninguno quedó sin último punto válido.")
print("   Fallas de cada regla para f:", dict(fallas_regla))
print("   Casos con prefijo malo:", prefijos["con prefijo malo"], "De ellos, con prefijo malo propio:", prefijos["prefijo malo propio"])
print("   Casos donde los dos puntos más pesados del primer prefijo malo son colineales:", prefijos["colineales"])
print("   Primer prefijo malo por (puntos, ternas):", sorted(tipos_prefijo.items()))

# ----------------------------------------------------- Parte 2: prefijo malo
print("Parte 2. Prefijo malo. T2 con e3 + e4 > e0 + e5 sobre los siete puntos más livianos.")


def eps_malos(m, rng, desde):
    while True:
        e = sorted(rng.sample(range(1000), m))
        if e[desde + 3] + e[desde + 4] > e[desde] + e[desde + 5]:
            return e


for k in (1, 2, 3):
    n = 150 * ESCALA
    for _ in range(n):
        a = [10**6 + x for x in eps_malos(7 + k, rng, 0)]
        assert not pila_real(7, T2, a[:7], list(range(7)))
        assert buenos(7 + k, list(T2), a) == list(range(7))
    print("   Con", k, "puntos pesados aislados encima:", n, "casos. Los f válidos son exactamente los siete puntos de T2.")
n = 300 * ESCALA
for _ in range(n):
    a = [10**6 + x for x in eps_malos(8, rng, 1)]
    tr = [tuple(x + 1 for x in T) for T in T2]
    assert not pila_real(7, T2, a[1:], list(range(7)))
    assert buenos(8, tr, a) == list(range(1, 8))
print("   Con un punto liviano aislado debajo:", n, "casos. Sirve todo f salvo el punto aislado.")
for m, n in ((9, 300), (10, 300), (11, 200), (12, 150)):
    hechos = 0
    cand0 = [T for T in itertools.combinations(range(m), 3) if T[1] >= 7]
    for _ in range(n * ESCALA):
        pares = set(itertools.combinations(range(7), 2))
        tr = list(T2)
        cand = cand0[:]
        rng.shuffle(cand)
        dens = rng.choice((1.0, 0.7, 0.4))
        for T in cand:
            ps = [(T[0], T[1]), (T[0], T[2]), (T[1], T[2])]
            if any(p in pares for p in ps) or rng.random() > dens:
                continue
            tr.append(T)
            pares.update(ps)
        for _ in range(200):
            a = pesos_al_azar(m, rng)
            if not pila_real(7, T2, a[:7], list(range(7))):
                break
        else:
            continue
        hechos += 1
        assert buenos(m, tr, a) == list(range(7)), (tr, a)
    print("   Búsqueda dirigida, m = %2d: %4d casos con ternas extra sobre el prefijo malo. Los f válidos son siempre los siete puntos de T2." % (m, hechos))

# --------------------------------- Parte 3: criterio casi igual y regla del tercero
print("Parte 3. Criterio casi igual (soluciones válidas para todo peso casi igual) con la regla del tercero.")


def regla_T(tr, m):
    t = tercero(tr, m - 1, m - 2)
    return t if t is not None else m - 1


def con_solucion(tr, m, f):
    return solucion(m, al_final(list(tr), m, f), casi_igual) is not None


fanos = sorted({tuple(sorted(tuple(sorted(p[x] for x in T)) for T in T1)) for p in itertools.permutations(range(7))})
print("   Fano: rotulaciones", len(fanos), "con solución bajo la regla:", sum(con_solucion(t, 7, regla_T(t, 7)) for t in fanos))
etiquetas = sorted({tuple(sorted(tuple(sorted(p[x] for x in T)) for T in S9)) for p in itertools.permutations(range(9))})
ok9 = sum(con_solucion(t, 9, regla_T(t, 9)) for t in etiquetas)
print("   STS(9): rotulaciones", len(etiquetas), "con solución bajo la regla:", ok9)
assert len(fanos) == 30 and len(etiquetas) == 840 and ok9 == 840
for m, n in ((8, 3000), (9, 2000), (10, 600)):
    falla = rescate = 0
    for _ in range(n * ESCALA):
        tr = sistema_grande(m, rng)
        f = regla_T(tr, m)
        if not con_solucion(tr, m, f):
            falla += 1
            rescate += any(con_solucion(tr, m, g) for g in range(m) if g != f)
    assert rescate == falla
    print("   Sistemas maximales m = %2d: casos %5d, la regla falla en %d, otro f sirve en %d de esos." % (m, n * ESCALA, falla, rescate))
ejemplo = [(0, 1, 7), (0, 2, 4), (0, 5, 6), (1, 2, 5), (1, 4, 6), (2, 3, 6), (3, 4, 5)]
assert regla_T(ejemplo, 8) == 7 and not con_solucion(ejemplo, 8, 7)
otros = [g for g in range(7) if con_solucion(ejemplo, 8, g)]
assert otros
print("   Ejemplo de 8 puntos donde la regla falla: sirven los últimos puntos", otros)


# ------------------------------------------------ Parte 4: rectas largas
def pila_rectas(m, rectas, a, orden):
    """Pila real con rectas de cualquier longitud y orden de inserción arbitrario."""
    memo = {}

    def bloques(k):
        letras, piv = set(orden[:k]), orden[k]
        vistos, out = set(), []
        for L in rectas:
            if piv in L:
                b = [x for x in L if x in letras]
                if b:
                    out.append(sum(a[x] for x in b))
                    vistos.update(b)
        out.extend(a[x] for x in orden[:k] if x not in vistos)
        return out

    def rec(k, viejos):
        if k == m:
            return True
        key = (k, viejos)
        if key in memo:
            return memo[key]
        masas, w = bloques(k), a[orden[k - 1]]
        usados, nuevos = [False] * len(masas), []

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


def espacio_al_azar(m, rng, tam_max, dens=1.0):
    """Rectas de 3 a tam_max puntos. Dos rectas comparten a lo sumo un punto."""
    pares, rectas = set(), []
    for _ in range(400):
        L = tuple(sorted(rng.sample(range(m), rng.randint(3, tam_max))))
        ps = list(itertools.combinations(L, 2))
        if any(p in pares for p in ps) or rng.random() > dens:
            continue
        rectas.append(L)
        pares.update(ps)
    return rectas


print("Parte 4. Rectas largas.")
dos = [(3, 4, 5, 6, 8), (0, 1, 2, 7, 8)]
for a in ([1000249, 1000301, 1000470, 1000820, 1000905, 1000953, 1000986, 1000992, 1000995], list(range(11, 20))):
    assert not any(pila_rectas(9, dos, a, por_peso(9, f)) for f in range(9))
libre = [7, 0, 3, 1, 2, 8, 4, 6, 5]
for a in ([1000249, 1000301, 1000470, 1000820, 1000905, 1000953, 1000986, 1000992, 1000995], list(range(11, 20))):
    assert pila_rectas(9, dos, a, libre)
print("   Dos rectas de cinco puntos por el punto más pesado, dos vectores de pesos: el orden por peso falla con todo f. El orden", libre, "sirve.")
for m, n, tam in ((7, 600, 5), (8, 400, 5), (9, 200, 6)):
    hechos = peso = 0
    for _ in range(n * ESCALA):
        rectas = espacio_al_azar(m, rng, tam)
        if not any(len(L) >= 4 for L in rectas):
            continue
        a = pesos_al_azar(m, rng)
        hechos += 1
        if any(pila_rectas(m, rectas, a, por_peso(m, f)) for f in range(m)):
            peso += 1
            continue
        hallado = False
        for _ in range(3000):
            orden = list(range(m))
            rng.shuffle(orden)
            if pila_rectas(m, rectas, a, orden):
                hallado = True
                break
        if not hallado:
            hallado = any(pila_rectas(m, rectas, a, list(o)) for o in itertools.permutations(range(m)))
        assert hallado, ("sin ningún orden", rectas, a)
    print("   m = %d, rectas de hasta %d puntos: %4d espacios con recta larga; %4d con pila por peso; %3d solo con otro orden; 0 sin pila." % (m, tam, hechos, peso, hechos - peso))


# ------------------------------------- Parte 5: orden libre y cimas alcanzables
class Espacio:
    """Cimas alcanzables con orden de inserción libre. Una cima es (centro f, orden de masas de W_f)."""

    def __init__(self, m, rectas, a):
        self.m, self.rectas, self.a, self.memo, self.bl = m, rectas, a, {}, {}

    def bloques(self, mask, piv):
        key = (mask, piv)
        if key not in self.bl:
            vistos, out = 0, []
            for L in self.rectas:
                if piv in L:
                    b = [x for x in L if x != piv and mask >> x & 1]
                    if b:
                        out.append((sum(self.a[x] for x in b), len(b)))
                        for x in b:
                            vistos |= 1 << x
            for x in range(self.m):
                if x != piv and mask >> x & 1 and not vistos >> x & 1:
                    out.append((self.a[x], 1))
            self.bl[key] = out
        return self.bl[key]

    def alcanzable(self, mask, f, A):
        if bin(mask).count("1") <= 2:
            return True
        key = (mask, f, A)
        if key in self.memo:
            return self.memo[key]
        cortes = [0]
        for x in A:
            cortes.append(cortes[-1] + x)
        m2, res = mask & ~(1 << f), False
        for g in range(self.m):
            if not m2 >> g & 1:
                continue
            w = self.a[g]
            masas = [b[0] for b in self.bloques(m2, g)]
            n, usados, orden = len(masas), [False] * len(masas), []

            def rec(tot, k):
                if k == n:
                    return self.alcanzable(m2, g, tuple(orden))
                probadas = set()
                for b in range(n):
                    if usados[b] or masas[b] in probadas:
                        continue
                    probadas.add(masas[b])
                    e = tot + masas[b]
                    i = bisect.bisect_left(cortes, e)
                    if i >= len(cortes) or cortes[i] - e > w:
                        continue
                    usados[b] = True
                    orden.append(masas[b])
                    r = rec(e, k + 1)
                    orden.pop()
                    usados[b] = False
                    if r:
                        return True
                return False

            if rec(0, 0):
                res = True
                break
        self.memo[key] = res
        return res


def compatible(B, A, w):
    """Cada corte de B tiene un corte de A en [c, c + w]."""
    cA = [0]
    for x in A:
        cA.append(cA[-1] + x)
    c = 0
    for x in B:
        c += x
        i = bisect.bisect_left(cA, c)
        if i >= len(cA) or cA[i] - c > w:
            return False
    return True


def formas(bl):
    """Formas canónicas de una palabra. bl = lista de (masa, cantidad de letras)."""
    dec = sorted(bl, key=lambda b: -b[0])
    cre = dec[::-1]
    gd = [b for b in dec if b[1] >= 2]
    sd = [b for b in dec if b[1] == 1]
    f = {"decreciente": dec, "valle": dec[0::2] + dec[1::2][::-1], "monte": cre[0::2] + cre[1::2][::-1],
         "grupos y sueltas decrecientes": gd + sd, "grupos decrecientes, sueltas crecientes": gd + sd[::-1]}
    return {k: tuple(b[0] for b in v) for k, v in f.items()}


print("Parte 5. Orden de inserción libre, rectas de tres puntos. Cimas alcanzables.")
for m, n in ((6, 300), (7, 200), (8, 60)):
    pares_f = 0
    alc, loc = Counter(), Counter()
    for _ in range(n * ESCALA):
        tr = sistema_al_azar(m, rng, rng.choice((1.0, 1.0, 0.7)))
        a = pesos_al_azar(m, rng)
        E = Espacio(m, tr, a)
        full = (1 << m) - 1
        for f in range(m):
            pares_f += 1
            m2 = full & ~(1 << f)
            for nombre, A in formas(E.bloques(full, f)).items():
                alc[nombre] += E.alcanzable(full, f, A)
                loc[nombre] += any(compatible(formas(E.bloques(m2, g))[nombre], A, a[g]) for g in range(m) if g != f)
    for nombre in ("decreciente", "valle", "grupos y sueltas decrecientes", "grupos decrecientes, sueltas crecientes"):
        assert alc[nombre] == pares_f, (m, nombre)
    print("   m = %d: pares (espacio, f) %5d. Formas siempre alcanzables: decreciente, valle y las dos de parejas primero." % (m, pares_f))
    print("          monte alcanzable en %d. Propiedad local con la misma forma: valle %d, decreciente %d, de %d." % (alc["monte"], loc["valle"], loc["decreciente"], pares_f))
a = [1000000, 1000010, 1000020, 1000050, 1000060, 1000070, 1000080]
assert not pila_real(7, T2, a, list(range(7)))
E = Espacio(7, T2, a)
masas = [b[0] for b in E.bloques(127, 6)]
assert all(E.alcanzable(127, 6, A) for A in itertools.permutations(masas))
assert pila_rectas(7, T2, a, [5, 4, 3, 1, 2, 0, 6])
print("   T2 malo con el punto más pesado arriba: sin pila en el orden por peso; con orden libre sirven las 6 disposiciones.")
print("   El orden de inserción 5, 4, 3, 1, 2, 0, 6 da una pila anidada de T2 malo.")


def en_valle(masas):
    """Órdenes en valle amplio: las masas no crecen hasta un mínimo y después no decrecen."""
    s = sorted(masas, reverse=True)
    vistos = set()
    for bits in range(1 << (len(s) - 1)):
        izq = [s[i] for i in range(len(s) - 1) if bits >> i & 1]
        der = [s[i] for i in range(len(s) - 1) if not bits >> i & 1]
        vistos.add(tuple(izq + [s[-1]] + der[::-1]))
    return vistos


# Una disposición sin predecesor: la pareja más pesada al medio y la letra suelta en una punta.
E = Espacio(6, [(0, 1, 4), (0, 2, 5), (1, 2, 3), (3, 4, 5)], [15, 28, 32, 32, 35, 37])
assert not E.alcanzable(63, 3, (60, 72, 15)) and not E.alcanzable(63, 3, (15, 72, 60))
assert all(E.alcanzable(63, 3, A) for A in ((72, 60, 15), (15, 60, 72), (60, 15, 72), (72, 15, 60)))
m2 = 63 & ~(1 << 3)
assert not any(compatible(B, (60, 72, 15), E.a[g]) for g in (0, 1, 2, 4, 5)
               for B in itertools.permutations([b[0] for b in E.bloques(m2, g)]))
print("   Ejemplo de 6 puntos: la cima (60, 72, 15) y su espejo no son alcanzables; las otras cuatro disposiciones sí.")
print("   Ningún centro anterior tiene una disposición compatible con (60, 72, 15).")
# Una cima en valle cuyos predecesores alcanzables no están en valle.
a = [1000001, 1000004, 1000006, 1000007, 1000007, 1000009, 1000011]
E = Espacio(7, [(3, 5, 6), (0, 2, 3), (1, 4, 5), (0, 1, 6), (2, 4, 6)], a)
A = (2000005, 2000013, 2000016)
assert E.alcanzable(127, 6, A)
m2 = 127 & ~(1 << 6)
assert not any(compatible(B, A, a[g]) for g in range(6) for B in en_valle([b[0] for b in E.bloques(m2, g)]))
previos = set()
for g in range(6):
    for perm in set(itertools.permutations(E.bloques(m2, g))):
        B = tuple(b[0] for b in perm)
        if compatible(B, A, a[g]) and E.alcanzable(m2, g, B):
            previos.add(g)
            assert [b[1] for b in perm] == [1, 2, 1, 1], perm
assert previos == {3, 5}
print("   Ejemplo de 7 puntos: una cima creciente es alcanzable, pero ningún predecesor en valle amplio es compatible.")
print("   Sus predecesores alcanzables tienen centro 3 o 5 y llevan la pareja en el segundo lugar.")

# ---------------------------------------- Parte 6: lema de rotación de ciclos
print("Parte 6. Lema de rotación de ciclos, comprobado con pesos al azar.")
n6 = 20000 * ESCALA
for _ in range(n6):
    r = rng.randint(2, 6)
    v = [rng.randint(1, 60) for _ in range(2 * r)]
    antes = rng.random() < 0.5
    k = min(range(0, 2 * r, 2), key=lambda i: v[i]) if antes else max(range(0, 2 * r, 2), key=lambda i: v[i])
    v = v[k:] + v[:k]                       # v[0] es el impar más liviano (o el más pesado)
    g = rng.randint(max(v) - min(v), 80)    # a_g cubre la diferencia entre impares
    base = [rng.randint(1, 60) for _ in range(rng.randint(0, 3))]
    viejo = [v[i] + v[i + 1] for i in range(0, 2 * r, 2)]
    nuevo = [v[i] + v[(i + 1) % (2 * r)] for i in range(1, 2 * r, 2)]
    if antes:
        assert compatible(base + viejo, base + nuevo + [g], g)
    else:
        assert compatible(base + viejo, base + [g] + nuevo, g)
print("   ", n6, "ciclos alternados de 4 a 12 letras: la rotación indicada siempre es compatible.")


# ------------------------------------------------- Parte 7: regla estrella
def extiende(m, m0, base, rng, dens):
    """Agrega a un sistema base de m0 puntos ternas al azar con algún punto nuevo, hasta m puntos."""
    pares, tr = set(), list(base)
    for T in base:
        pares.update(itertools.combinations(T, 2))
    cand = list(itertools.combinations(range(m), 3))
    rng.shuffle(cand)
    for T in cand:
        ps = list(itertools.combinations(T, 2))
        if max(T) < m0 or any(q in pares for q in ps) or rng.random() > dens:
            continue
        tr.append(T)
        pares.update(ps)
    return tr


print("Parte 7. Regla estrella sobre núcleos malos extendidos hasta 12 puntos.")
rng7 = random.Random(2026121407)
nucleos = []
while len(nucleos) < 60 * ESCALA:
    r = rng7.random()
    if r < 0.5:
        # Plano de Fano, entero o sin una recta.
        m0, tr = 7, list(rng7.choice(fanos))
        if r < 0.25:
            tr.remove(rng7.choice(tr))
    elif r < 0.8:
        # STS(9), entero o sin una, dos o tres ternas.
        q = list(range(9))
        rng7.shuffle(q)
        m0, tr = 9, rotula(S9, dict(enumerate(q)))
        if r < 0.65:
            for _ in range(rng7.randint(1, 3)):
                tr.remove(rng7.choice(tr))
    elif r < 0.9:
        m0 = rng7.choice((7, 8, 9))
        tr = sistema_grande(m0, rng7)
    else:
        m0 = rng7.choice((7, 8, 9, 10))
        tr = sistema_al_azar(m0, rng7, rng7.choice((0.7, 0.85, 1.0)))
    a = pesos_al_azar(m0, rng7)
    if primer_prefijo_malo(m0, tr, a) == m0:
        nucleos.append((m0, tr, a))
casos7 = 0
for m0, tr0, a0 in nucleos:
    for _ in range(5):
        m = rng7.randint(m0, 12)
        tr = extiende(m, m0, tr0, rng7, rng7.choice((1.0, 0.7, 0.4, 0.0)))
        a = a0 + sorted(a0[-1] + rng7.choice((0, 1, 3, 20, 400)) * (1 + rng7.randrange(3)) + rng7.randrange(3) for _ in range(m - m0))
        f, k = regla_estrella(m, tr, a)
        assert k == m0 and pila_real(m, tr, a, por_peso(m, f)), (tr, a, f)
        casos7 += 1
print("   Núcleos malos por (puntos, ternas):", sorted(Counter((n[0], len(n[1])) for n in nucleos).items()))
print("   Núcleos con los dos puntos más pesados colineales:", sum(tercero(n[1], n[0] - 1, n[0] - 2) is not None for n in nucleos), "de", len(nucleos))
print("   Extensiones hasta 12 puntos:", casos7, "La regla estrella sirvió siempre.")
# ------------------------------------------------- Parte 8: dos planos de Fano con una recta común
print("Parte 8. Dos planos de Fano con una recta común, 11 o 12 puntos. Inserción por peso con último punto libre.")
rng8 = random.Random(2026121408)
F1 = [tuple(sorted(T)) for T in T2]


def dos_fanos(rng, extra):
    """El plano T2 sobre 0..6 y otro plano sobre una recta de T2 y los puntos 7..10. Con extra, un punto 11 y ternas (p, q, 11)."""
    L = rng.choice(F1)
    otros = [x for x in range(7) if x not in F1[0]]
    nuevos = [7, 8, 9, 10]
    rng.shuffle(nuevos)
    imagen = list(L)
    rng.shuffle(imagen)
    perm = dict(zip(F1[0], imagen))
    perm.update(dict(zip(otros, nuevos)))
    tr = sorted(set(F1) | set(rotula(F1, perm)))
    if not extra:
        return 11, tr
    pares = {frozenset(q) for T in tr for q in itertools.combinations(T, 2)}
    libres = [(x, y) for x in range(7) for y in range(7, 11) if frozenset((x, y)) not in pares]
    rng.shuffle(libres)
    usados = set()
    for x, y in libres:
        if x not in usados and y not in usados and rng.random() < 0.8:
            tr.append((x, y, 11))
            usados.update((x, y))
    return 12, tr


hist8 = Counter()
for _ in range(300 * ESCALA):
    m, tr = dos_fanos(rng8, rng8.random() < 0.4)
    assert len(tr) >= 13 and all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(tr, 2))
    modo = rng8.choice(("prefijo malo", "casi iguales", "seis tipos"))
    if modo == "prefijo malo":
        while True:
            e = sorted(rng8.sample(range(300), 7))
            if e[3] + e[4] > e[0] + e[5]:
                break
        a = [1000000 + x for x in e + sorted(rng8.sample(range(301, 900), m - 7))]
        assert not pila_real(7, F1, a[:7], list(range(7)))
    else:
        q = list(range(m))
        rng8.shuffle(q)
        tr = rotula(tr, dict(enumerate(q)))
        a = [1000000 + x for x in sorted(rng8.sample(range(2000), m))] if modo == "casi iguales" else pesos_al_azar(m, rng8)
    b = buenos(m, tr, a)
    assert b, ("sin último punto válido", tr, a)
    if modo == "prefijo malo":
        assert b == list(range(7)), (tr, a, b)
    hist8[(modo, len(b))] += 1
for modo in ("prefijo malo", "casi iguales", "seis tipos"):
    print("   %-13s cantidad de últimos puntos válidos: %s" % (modo, sorted((k[1], v) for k, v in hist8.items() if k[0] == modo)))
print("   Con prefijo malo, los últimos puntos válidos son exactamente los siete puntos del primer plano.")
print("Fin. Segundos:", round(time.time() - T0, 1))
