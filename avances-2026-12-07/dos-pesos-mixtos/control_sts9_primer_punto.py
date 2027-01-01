#!/usr/bin/env python3
"""Control de STS9_PRIMER_PUNTO.md.

Ningún humano revisó este archivo. Es un control asistido por cómputo. Depende de z3.

Sistema de Steiner de 9 puntos, con rectas de tres puntos:
013 027 046 058 126 145 178 235 248 347 368 567.
Pesos reales positivos a_0, ..., a_8. Orden de inserción p_0, ..., p_8.
La palabra del centro p_i tiene como letras los puntos p_0, ..., p_{i-1}.
Cada recta por p_i con sus otros dos puntos anteriores da una pareja. Las demás letras son sueltas.
Una disposición ordena los bloques de la palabra. Sus cortes son las sumas parciales de masas.
La transición de la palabra de p_{i-1} a la de p_i es compatible si cada corte c de la primera
tiene un corte de la segunda en [c, c + a_g], con g = p_{i-1}.
Una pila anidada elige una disposición por palabra, con todas las transiciones compatibles.

Enunciado que se controla: para todo peso real positivo, alguno de los 96 órdenes del archivo
sts9_ordenes_primer_punto.txt admite pila anidada. Los 96 órdenes empiezan en el punto 8.

Partes:
 1. Casos chicos hechos a mano, para probar las funciones.
    Para cada punto p halla un automorfismo del sistema que lleva el 8 a p.
 2. z3 con aritmética racional exacta. Las condiciones son homogéneas: se fija a_8 = 1.
    La fórmula dice: a > 0 y ningún orden de la lista admite pila. Se espera «unsat».
 3. Sorteo con pesos enteros. Cada vector debe admitir pila en algún orden de la lista.
    Usa programación dinámica exacta, sin z3.

Uso: python3 -B control_sts9_primer_punto.py [procesos] [vectores]
"""
import sys, os, random, time, itertools
from multiprocessing import Pool

RECTAS = [frozenset(int(c) for c in r) for r in
          "013 027 046 058 126 145 178 235 248 347 368 567".split()]
AQUI = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- marco

def bloques(orden, i):
    """Bloques de la palabra del centro orden[i]: parejas y letras sueltas."""
    letras = set(orden[:i])
    centro = orden[i]
    parejas = []
    for r in RECTAS:
        if centro in r:
            resto = r - {centro}
            if resto <= letras:
                parejas.append(tuple(sorted(resto)))
    usadas = {x for p in parejas for x in p}
    return parejas + [(x,) for x in orden[:i] if x not in usadas]


def cortes(disposicion, a):
    suma, salida = 0, [0]
    for bloque in disposicion:
        suma += sum(a[x] for x in bloque)
        salida.append(suma)
    return salida


def compatible(cortes_viejos, cortes_nuevos, ventana):
    return all(any(c <= d <= c + ventana for d in cortes_nuevos) for c in cortes_viejos)


def admite_pila(orden, a):
    """Programación dinámica exacta sobre las disposiciones alcanzables de cada palabra."""
    alcanzables = None
    for i in range(1, len(orden)):
        todas = [cortes(d, a) for d in itertools.permutations(bloques(orden, i))]
        if alcanzables is None:
            alcanzables = todas
        else:
            ventana = a[orden[i - 1]]
            alcanzables = [c for c in todas if any(compatible(v, c, ventana) for v in alcanzables)]
        if not alcanzables:
            return False
    return True


def lee_ordenes():
    ordenes = []
    for linea in open(os.path.join(AQUI, "sts9_ordenes_primer_punto.txt")):
        linea = linea.strip()
        if linea and not linea.startswith("#"):
            ordenes.append(tuple(int(c) for c in linea))
    assert len(set(ordenes)) == len(ordenes)
    assert all(o[0] == 8 and sorted(o) == list(range(9)) for o in ordenes)
    return ordenes


# ---------------------------------------------------------------- parte 1

def parte_1():
    # Es un sistema de Steiner: cada par de puntos está en exactamente una recta.
    for x, y in itertools.combinations(range(9), 2):
        assert sum(1 for r in RECTAS if x in r and y in r) == 1
    # Cortes 0, 2, 5 y ventana 1.
    assert compatible([0, 2, 5], [0, 3, 6], 1)
    assert not compatible([0, 2, 5], [0, 4, 6], 1)
    assert compatible([0, 2, 5], [0, 2, 4, 6], 1)
    # Orden 8, 0, 1, 2, 3, ...: la palabra del centro 3 tiene la pareja {0, 1} por la recta 013.
    o = (8, 0, 1, 2, 3, 4, 5, 6, 7)
    assert sorted(bloques(o, 2)) == [(0,), (8,)]
    assert sorted(bloques(o, 4)) == [(0, 1), (2,), (8,)]
    # La palabra del último centro, el 7, tiene las parejas de 027, 178, 347 y 567.
    assert sorted(bloques(o, 8)) == [(0, 2), (1, 8), (3, 4), (5, 6)]
    # Con pesos iguales la transición entre dos palabras pide solo contar letras.
    assert admite_pila(o, [1] * 9)
    # Corolario S9: para cada punto p hay un automorfismo que lleva el 8 a p.
    conjunto = set(RECTAS)
    for p in range(9):
        otros = [x for x in range(9) if x != p]
        hallado = False
        for imagen in itertools.permutations(otros):
            tau = dict(zip(range(8), imagen))
            tau[8] = p
            if all(frozenset(tau[x] for x in r) in conjunto for r in RECTAS):
                hallado = True
                break
        assert hallado, p
    return True


# ---------------------------------------------------------------- parte 2

def parte_2(ordenes):
    import z3
    a = [z3.Real(f"a{x}") for x in range(9)]
    s = z3.Solver()
    s.add(a[8] == 1)
    for x in range(8):
        s.add(a[x] > 0)
    for t, orden in enumerate(ordenes):
        previas = None
        for i in range(1, 9):
            actuales = []
            for k, d in enumerate(itertools.permutations(bloques(orden, i))):
                v = z3.Bool(f"r_{t}_{i}_{k}")
                cs = [z3.Sum([a[x] for b in d[:j] for x in b]) if j else z3.RealVal(0)
                      for j in range(len(d) + 1)]
                if previas is None:
                    s.add(v)
                else:
                    ventana = a[orden[i - 1]]
                    opciones = []
                    for vp, csp in previas:
                        sirve = z3.And([z3.Or([z3.And(c <= e, e <= c + ventana) for e in cs]) for c in csp])
                        opciones.append(z3.And(vp, sirve))
                    s.add(v == z3.Or(opciones))
                actuales.append((v, cs))
            previas = actuales
        # Ninguna disposición de la última palabra es alcanzable: el orden no admite pila.
        s.add(z3.Not(z3.Or([v for v, _ in previas])))
    t0 = time.time()
    r = s.check()
    return str(r), time.time() - t0, z3.get_version_string()


# ---------------------------------------------------------------- parte 3

def sorteo(cantidad, semilla):
    r = random.Random(semilla)
    vectores = []
    for k in range(cantidad):
        tipo = k % 6
        if tipo == 0:
            w = [r.randint(1, 10 ** 6) for _ in range(9)]
        elif tipo == 1:                                   # casi iguales
            w = [r.randint(10 ** 6 - 50, 10 ** 6) for _ in range(9)]
        elif tipo == 2:                                   # muy dispersos
            w = [int(10 ** r.uniform(0, 9)) for _ in range(9)]
        elif tipo == 3:                                   # con empates
            valores = [r.randint(1, 100) for _ in range(r.randint(1, 3))]
            w = [r.choice(valores) for _ in range(9)]
        elif tipo == 4:                                   # el punto 8 es el más pesado
            w = [r.randint(1, 10 ** 4) for _ in range(9)]
            w[8] = max(w) + r.randint(0, 10 ** 4)
        else:                                             # un peso muy grande o muy chico
            w = [r.randint(1, 1000) for _ in range(9)]
            w[r.randrange(9)] = r.choice([1, 10 ** 6])
        vectores.append(w)
    return vectores


ORDENES = None

def inicia(ordenes):
    global ORDENES
    ORDENES = ordenes


def sin_cubrir(w):
    for o in ORDENES:
        if admite_pila(o, w):
            return None
    return w


# ---------------------------------------------------------------- principal

if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    cantidad = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    ordenes = lee_ordenes()
    print("Control de STS9_PRIMER_PUNTO.md. Ningún humano revisó este archivo.")
    print(f"Órdenes de la lista: {len(ordenes)}. Todos empiezan en el punto 8.")
    print("Parte 1. Casos a mano:", "bien" if parte_1() else "MAL", flush=True)
    resultado, segundos, version = parte_2(ordenes)
    print(f"Parte 2. z3 {version}. «a > 0 y ningún orden de la lista admite pila»: {resultado} ({segundos:.0f} s).", flush=True)
    t0 = time.time()
    with Pool(procesos, initializer=inicia, initargs=(ordenes,)) as pool:
        malos = [w for w in pool.imap_unordered(sin_cubrir, sorteo(cantidad, 2026), chunksize=200) if w]
    print(f"Parte 3. Sorteo entero: {cantidad} vectores. Sin orden con pila en la lista: {len(malos)} ({time.time() - t0:.0f} s).")
    for w in malos[:10]:
        print("   sin cubrir:", w)
    bien = resultado == "unsat" and not malos
    print("RESULTADO:", "todo coincide con la nota." if bien else "HAY DIFERENCIAS CON LA NOTA.")
