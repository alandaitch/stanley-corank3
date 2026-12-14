#!/usr/bin/env python3
"""Recorre todos los sistemas de ternas rotulados de n puntos y busca una pila de dominancia.

Rótulo = lugar en el orden de pesos (0 es el más liviano).
Vector del punto x: coordenada k (k = 1..n) vale 1 si x está entre los k más pesados.
Una transición de B (palabra del centro anterior g) a A es de dominancia si cada corte c de B
tiene un corte d de A con c <= d <= c + vector(g), coordenada a coordenada.
Los vectores van empaquetados en un entero, con 8 bits por coordenada.
Uso: python3 -B control_dominancia_ternas.py n procesos [tope_azar]

Ningún humano revisó este archivo.
Acompaña a PEGADOS_Y_DOMINANCIA.md. Comprueba casos. No prueba ningún enunciado general.
Prueba los órdenes de inserción por familias: orden por peso, un punto al final, un punto movido,
dos puntos al final y órdenes al azar. Con n <= 8 agrega la búsqueda sobre todos los órdenes.
Con n = 9 tarda unos 9 minutos con 6 procesos. Con n = 10 pide un programa compilado.
"""
import sys, itertools, time, random
from multiprocessing import Pool

def prepara(n):
    vec = [sum(1 << (8 * (k - 1)) for k in range(1, n + 1) if x >= n - k) for x in range(n)]
    alto = sum(0x80 << (8 * (k - 1)) for k in range(1, n + 1))
    return vec, alto

def pila_dom(n, por_punto, vec, alto, orden):
    """Decide si el orden admite pila de dominancia. por_punto[c] = pares (x, y) con {x, y, c} recta."""
    memo = {}
    def rec(k, viejos):
        if k == n:
            return True
        key = (k, viejos)
        r = memo.get(key)
        if r is not None:
            return r
        c = orden[k]
        dentro = set(orden[:k])
        masas, usadas = [], set()
        for x, y in por_punto[c]:
            if x in dentro and y in dentro:
                masas.append(vec[x] + vec[y]); usadas.add(x); usadas.add(y)
        for x in orden[:k]:
            if x not in usadas:
                masas.append(vec[x])
        w = vec[orden[k - 1]]
        nb, nv = len(masas), len(viejos)
        libre = [True] * nb
        nuevos = []
        def arma(tot, i, puestos):
            if puestos == nb:
                return rec(k + 1, tuple(nuevos))
            probadas = set()
            for b in range(nb):
                if not libre[b]:
                    continue
                mb = masas[b]
                if mb in probadas:
                    continue
                probadas.add(mb)
                e, i2, ok = tot + mb, i, True
                while i2 < nv:
                    v = viejos[i2]
                    if ((e | alto) - v) & alto != alto:      # no vale v <= e
                        break
                    if (((v + w) | alto) - e) & alto != alto:  # no vale e <= v + w
                        ok = False
                        break
                    i2 += 1
                if not ok:
                    continue
                libre[b] = False; nuevos.append(e)
                if arma(e, i2, puestos + 1):
                    libre[b] = True; nuevos.pop()
                    return True
                libre[b] = True; nuevos.pop()
            return False
        r = arma(0, 0, 0)
        memo[key] = r
        return r
    return rec(1, ())

def familias(n, rng, tope_azar):
    base = list(range(n))
    yield 0, base
    for f in range(n - 1, -1, -1):
        yield 1, [x for x in base if x != f] + [f]
    for f in range(n):
        resto = [x for x in base if x != f]
        for pos in range(n - 1):
            yield 2, resto[:pos] + [f] + resto[pos:]
    for f, h in itertools.permutations(range(n), 2):
        yield 3, [x for x in base if x not in (f, h)] + [f, h]
    for _ in range(tope_azar):
        o = base[:]; rng.shuffle(o)
        yield 4, o

NOMBRES = ["orden por peso", "un punto al final", "un punto movido", "dos puntos al final", "orden al azar", "búsqueda exhaustiva", "SIN PILA HALLADA"]

def resuelve(n, tr, vec, alto, rng, tope_azar, exhaustiva):
    por_punto = [[] for _ in range(n)]
    for (x, y, z) in tr:
        por_punto[x].append((y, z)); por_punto[y].append((x, z)); por_punto[z].append((x, y))
    for fam, o in familias(n, rng, tope_azar):
        if pila_dom(n, por_punto, vec, alto, o):
            return fam, o
    if exhaustiva:
        for o in itertools.permutations(range(n)):
            if pila_dom(n, por_punto, vec, alto, list(o)):
                return 5, list(o)
    return 6, None

def tarea(args):
    n, primero, tope_azar, exhaustiva = args
    T = list(itertools.combinations(range(n), 3))
    N = len(T)
    choca = [0] * N
    for i, S in enumerate(T):
        for j, U in enumerate(T):
            if i != j and len(set(S) & set(U)) >= 2:
                choca[i] |= 1 << j
    vec, alto = prepara(n)
    rng = random.Random(1000 * n + primero + 1)
    cuenta = [0] * 7
    raros = []
    elegidas = []
    def visita():
        tr = [T[i] for i in elegidas]
        fam, o = resuelve(n, tr, vec, alto, rng, tope_azar, exhaustiva)
        cuenta[fam] += 1
        if fam >= 2:
            raros.append((fam, tr, o))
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
        visita()                      # el sistema vacío
    else:
        elegidas.append(primero)
        mayores = ((1 << N) - 1) & ~((1 << (primero + 1)) - 1)
        rec(mayores & ~choca[primero])  # sistemas cuya menor terna es la número `primero`
    return primero, cuenta, raros

if __name__ == "__main__":
    n, procesos = int(sys.argv[1]), int(sys.argv[2])
    tope_azar = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    exhaustiva = n <= 8
    t0 = time.time()
    N = len(list(itertools.combinations(range(n), 3)))
    trabajos = [(n, p, tope_azar, exhaustiva) for p in range(-1, N)]
    total = [0] * 7
    todos_raros = []
    with Pool(procesos) as pool:
        for hechos, (primero, cuenta, raros) in enumerate(pool.imap_unordered(tarea, trabajos), 1):
            total = [u + v for u, v in zip(total, cuenta)]
            todos_raros += raros
            if hechos % 10 == 0 or hechos == len(trabajos):
                print("  tareas %d de %d, sistemas %d, seg %.0f" % (hechos, len(trabajos), sum(total), time.time() - t0), flush=True)
    print("n = %d. Sistemas de ternas rotulados: %d." % (n, sum(total)))
    for nombre, c in zip(NOMBRES, total):
        print("   %s: %d" % (nombre, c))
    for fam, tr, o in sorted(todos_raros)[:40]:
        print("   caso", NOMBRES[fam], tr, o)
    print("Segundos: %.0f" % (time.time() - t0))
