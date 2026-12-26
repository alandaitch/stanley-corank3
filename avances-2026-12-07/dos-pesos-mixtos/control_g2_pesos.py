#!/usr/bin/env python3
"""Control de G2_CON_PESOS.md.

Ningún humano revisó este archivo. Comprueba casos. No prueba ningún enunciado general.

Marco: rectas de tres puntos, pesos enteros positivos, orden de inserción dado.
La palabra de un centro tiene como letras los puntos anteriores. Cada recta por el centro
con sus otros dos puntos anteriores da una pareja. Las demás letras son sueltas.
Una transición de B a A, con centro anterior g, es compatible si cada corte de B
tiene un corte de A en [corte, corte + a_g].
Un bloque de la palabra es pesado si su masa es al menos a_g + 2.
En el orden por peso, todo bloque pesado es una pareja.

Partes:
 1. Corolario E en todos los sistemas de ternas rotulados de 6, 7 y 8 puntos, con varios pesos.
 2. Corolario E con último punto libre, en sorteos de 6 a 12 puntos.
 3. Corolario G: si ningún punto cierra tres rectas, vale la hipótesis con todo peso.
 4. Lema X (extremos) con orden de inserción y disposiciones al azar. Mira todos los bloques pesados.
 5. El plano de Fano del §6: umbral exacto del orden por peso con tres parejas pesadas.

Uso: python3 -B control_g2_pesos.py [procesos]
"""
import sys, itertools, random, time
from multiprocessing import Pool


# ---------------------------------------------------------------- marco

def palabras(orden, ternas):
    """Para cada lugar i >= 1 del orden: bloques de la palabra del centro orden[i]."""
    lugar = {p: i for i, p in enumerate(orden)}
    por = {p: [] for p in orden}
    for t in ternas:
        ult = max(t, key=lambda p: lugar[p])
        por[ult].append(tuple(p for p in t if p != ult))
    res = [None]
    for i in range(1, len(orden)):
        f = orden[i]
        usadas = set()
        bl = []
        for par in por[f]:
            bl.append(par)
            usadas.update(par)
        for x in orden[:i]:
            if x not in usadas:
                bl.append((x,))
        res.append(bl)
    return res


def masa(b, a):
    return sum(a[x] for x in b)


def cortes(disp, a):
    c = [0]
    for b in disp:
        c.append(c[-1] + masa(b, a))
    return c


def compatible(B, A, w, a):
    """Criterio de ventanas, directo."""
    cb, ca = cortes(B, a), cortes(A, a)
    return all(any(c <= d <= c + w for d in ca) for c in cb)


def anidada(orden, D, a):
    """D[i] es la disposición de la palabra de orden[i], para i >= 1."""
    for i in range(2, len(orden)):
        if not compatible(D[i - 1], D[i], a[orden[i - 1]], a):
            return False
    return True


def orden_valido(orden, a):
    """Cada punto, salvo el último, pesa al menos tanto como los anteriores."""
    return all(a[orden[i]] >= a[orden[i - 1]] for i in range(1, len(orden) - 1))


# ---------------------------------------------------------------- Corolario E

def esquema(orden, ternas, a):
    """Regla del Corolario E: los dos bloques de mayor masa van en los extremos.

    Devuelve las disposiciones, o None si alguna palabra tiene tres parejas pesadas.
    El bloque de mayor masa queda del lado del extremo de mayor masa de la disposición anterior.
    """
    W = palabras(orden, ternas)
    n = len(orden)
    D = [None] * n
    for i in range(1, n):
        bl = W[i]
        w = a[orden[i - 1]]
        if sum(1 for b in bl if masa(b, a) >= w + 2) > 2:
            return None
        if len(bl) == 1:
            D[i] = list(bl)
            continue
        por_masa = sorted(bl, key=lambda b: -masa(b, a))
        A1, A2 = por_masa[0], por_masa[1]
        medio = [b for b in bl if b != A1 and b != A2]
        prev = D[i - 1]
        if masa(prev[0], a) >= masa(prev[-1], a):
            D[i] = [A1] + medio + [A2]
        else:
            D[i] = [A2] + medio + [A1]
    return D


# ---------------------------------------------------------------- búsqueda exacta de una pila

def pila_real(orden, ternas, a):
    """Decide por búsqueda completa si el orden admite pila anidada."""
    W = palabras(orden, ternas)
    n = len(orden)
    memo = {}

    def rec(i, viejos):
        if i == n:
            return True
        clave = (i, viejos)
        if clave in memo:
            return memo[clave]
        w = a[orden[i - 1]]
        ms = sorted(masa(b, a) for b in W[i])
        nb = len(ms)
        usado = [False] * nb
        nuevos = []

        def arma(tot, j, puestos):
            if puestos == nb:
                return rec(i + 1, tuple(nuevos))
            probadas = set()
            for b in range(nb):
                if usado[b] or ms[b] in probadas:
                    continue
                probadas.add(ms[b])
                e, j2, ok = tot + ms[b], j, True
                while j2 < len(viejos) and viejos[j2] <= e:
                    if e > viejos[j2] + w:
                        ok = False
                        break
                    j2 += 1
                if not ok:
                    continue
                usado[b] = True
                nuevos.append(e)
                r = arma(e, j2, puestos + 1)
                usado[b] = False
                nuevos.pop()
                if r:
                    return True
            return False

        r = arma(0, 0, 0)
        memo[clave] = r
        return r

    return rec(1, ())


# ---------------------------------------------------------------- sorteos

def sistema_azar(m, rng, dens):
    usados, ternas = set(), []
    cand = list(itertools.combinations(range(m), 3))
    rng.shuffle(cand)
    for t in cand:
        ps = [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]
        if any(p in usados for p in ps):
            continue
        if rng.random() < dens:
            ternas.append(t)
            usados.update(ps)
    return ternas


TIPOS = 8


def pesos(m, rng, tipo):
    if tipo == 0:
        a = [300 + rng.randrange(40) for _ in range(m)]
    elif tipo == 1:
        a = [rng.randrange(1, 41) for _ in range(m)]
    elif tipo == 2:
        a = [rng.randrange(1, 7) for _ in range(m)]
    elif tipo == 3:
        a = [rng.choice([1, 10, 100]) * rng.randrange(1, 10) for _ in range(m)]
    elif tipo == 4:
        a = [100 + rng.randrange(40) for _ in range(m)]
    elif tipo == 5:
        a = [int(1.6 ** i) + rng.randrange(3) + 1 for i in range(m)]
    elif tipo == 6:
        a = [rng.choice([1, 2, 7, 30]) for _ in range(m)]
    else:
        a = rng.sample(range(1000, 1100), m)
    return sorted(a)


# ---------------------------------------------------------------- Parte 1

def tarea_exhaustiva(args):
    n, primero = args
    T = list(itertools.combinations(range(n), 3))
    N = len(T)
    choca = [0] * N
    for i, S in enumerate(T):
        for j, U in enumerate(T):
            if i != j and len(set(S) & set(U)) >= 2:
                choca[i] |= 1 << j
    rng = random.Random(7000 * n + primero + 1)
    orden = list(range(n))
    cuenta = [0, 0, 0, 0, 0]   # sistemas, casos, casos con hipótesis, sistemas sin triple cierre, casos de esos
    elegidas = []

    def visita():
        tr = [T[i] for i in elegidas]
        cuenta[0] += 1
        cierres = [0] * n
        for t in tr:
            cierres[t[2]] += 1
        sin3 = max(cierres) <= 2
        cuenta[3] += sin3
        for tipo in range(TIPOS):
            a = pesos(n, rng, tipo)
            cuenta[1] += 1
            D = esquema(orden, tr, a)
            if D is None:
                assert not sin3, ("el corolario falla", tr, a)
                continue
            cuenta[2] += 1
            cuenta[4] += sin3
            assert anidada(orden, D, a), ("el esquema falla", tr, a)

    def rec(libres):
        visita()
        while libres:
            b = libres & -libres
            i = b.bit_length() - 1
            libres ^= b
            elegidas.append(i)
            rec(libres & ~choca[i])
            elegidas.pop()

    if primero < 0:
        visita()
    else:
        elegidas.append(primero)
        mayores = ((1 << N) - 1) & ~((1 << (primero + 1)) - 1)
        rec(mayores & ~choca[primero])
    return cuenta


def parte1(procesos):
    print("Parte 1. Corolario E en todos los sistemas de ternas rotulados, orden por peso, %d tipos de pesos." % TIPOS)
    for n in (6, 7, 8):
        N = len(list(itertools.combinations(range(n), 3)))
        total = [0] * 5
        with Pool(procesos) as pool:
            for c in pool.imap_unordered(tarea_exhaustiva, [(n, p) for p in range(-1, N)]):
                total = [u + v for u, v in zip(total, c)]
        print("  n = %d: sistemas %d; casos %d; con a lo sumo dos parejas pesadas por palabra %d; el esquema da pila anidada en todos."
              % (n, total[0], total[1], total[2]))
        print("     sistemas sin punto que cierre tres rectas: %d; sus %d casos cumplen la hipótesis." % (total[3], total[4]))
        assert total[4] == TIPOS * total[3]


# ---------------------------------------------------------------- Parte 2

def tarea_sorteo(args):
    semilla, casos = args
    rng = random.Random(semilla)
    cuenta = [0, 0, 0, 0]   # casos, con hipótesis, con hipótesis solo gracias al último punto, sin3 comprobados
    for _ in range(casos):
        m = rng.randrange(6, 13)
        tr = sistema_azar(m, rng, rng.choice([0.3, 0.6, 1.0]))
        a = pesos(m, rng, rng.randrange(TIPOS))
        cuenta[0] += 1
        base = list(range(m))
        sirve_peso = False
        algun = False
        for f in [m - 1] + list(range(m - 1)):
            orden = [x for x in base if x != f] + [f]
            assert orden_valido(orden, a)
            D = esquema(orden, tr, a)
            if D is None:
                continue
            assert anidada(orden, D, a), ("el esquema falla", tr, a, orden)
            algun = True
            if f == m - 1:
                sirve_peso = True
        cuenta[1] += algun
        cuenta[2] += algun and not sirve_peso
        cierres = [0] * m
        for t in tr:
            cierres[max(t)] += 1
        if max(cierres) <= 2:
            assert sirve_peso
            cuenta[3] += 1
    return cuenta


def parte2(procesos):
    print("Parte 2. Corolario E con último punto libre, sorteos de 6 a 12 puntos.")
    total = [0] * 4
    with Pool(procesos) as pool:
        for c in pool.imap_unordered(tarea_sorteo, [(8100 + s, 5000) for s in range(12)]):
            total = [u + v for u, v in zip(total, c)]
    print("  casos %d; con hipótesis para algún último punto %d; de ellos, %d solo con un último punto distinto del más pesado."
          % (total[0], total[1], total[2]))
    print("  el esquema da pila anidada en todos los órdenes con hipótesis.")
    print("  casos sin punto que cierre tres rectas: %d; todos cumplen la hipótesis en el orden por peso." % total[3])


# ---------------------------------------------------------------- Parte 4

def parte4():
    print("Parte 4. Lema X con orden de inserción y disposiciones al azar.")
    rng = random.Random(8400)
    probados = 0
    intentos = 0
    while probados < 40000:
        intentos += 1
        m = rng.randrange(5, 11)
        tr = sistema_azar(m, rng, rng.choice([0.4, 0.8, 1.0]))
        a = [rng.randrange(1, 30) for _ in range(m)]
        orden = list(range(m))
        rng.shuffle(orden)
        W = palabras(orden, tr)
        i = rng.randrange(2, m)
        B = W[i - 1][:]
        A = W[i][:]
        rng.shuffle(B)
        rng.shuffle(A)
        w = a[orden[i - 1]]
        mL, mR = masa(B[0], a), masa(B[-1], a)
        T = sum(masa(b, a) for b in B)
        s = 0
        cumple = True
        for b in A:
            h = masa(b, a)
            if h >= w + 2 and not (s + h <= mL + w or s >= T - mR):
                cumple = False
                break
            s += h
        if not cumple:
            continue
        probados += 1
        assert compatible(B, A, w, a), ("el Lema X falla", orden, tr, a, B, A)
    print("  %d transiciones con la hipótesis del lema (de %d sorteadas): todas compatibles." % (probados, intentos))


# ---------------------------------------------------------------- Parte 5

FANO = [(0, 1, 3), (0, 2, 4), (0, 5, 6), (1, 2, 5), (1, 4, 6), (2, 3, 6), (3, 4, 5)]


def parte5():
    print("Parte 5. Plano de Fano 013 024 056 125 146 236 345 con pesos 1000 + e_i, e creciente.")
    rng = random.Random(8500)
    orden = list(range(7))
    tercero = [1, 2, 3, 4, 5, 6, 0]
    a_favor = en_contra = 0
    for _ in range(3000):
        e = sorted(rng.sample(range(0, 60), 7))
        a = [1000 + x for x in e]
        hay = pila_real(orden, FANO, a)
        predicho = e[3] + e[4] <= e[0] + e[5]
        assert hay == predicho, ("el umbral falla", e)
        assert esquema(orden, FANO, a) is None        # la cima tiene tres parejas pesadas
        assert pila_real(tercero, FANO, a), ("falla el orden con último punto 0", e)
        if hay:
            a_favor += 1
        else:
            en_contra += 1
    print("  3000 vectores: el orden por peso admite pila exactamente cuando e_3 + e_4 <= e_0 + e_5.")
    print("  con pila %d; sin pila %d. La cima tiene tres parejas pesadas en todos." % (a_favor, en_contra))
    print("  el orden 1, 2, 3, 4, 5, 6, 0 admite pila anidada en los 3000.")


if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    t0 = time.time()
    parte1(procesos)
    parte2(procesos)
    print("Parte 3. Corolario G: comprobado dentro de las partes 1 y 2 (sistemas sin punto que cierre tres rectas).")
    parte4()
    parte5()
    print("Todo pasa. Segundos: %.0f" % (time.time() - t0))
