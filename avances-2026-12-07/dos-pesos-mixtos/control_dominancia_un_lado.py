#!/usr/bin/env python3
"""Control de DOMINANCIA_DE_UN_LADO.md. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_dominancia_un_lado.py [procesos] [fallas7] [fallas8] [fallas9]

Los archivos de fallas son optativos. Los escribe el control previo:
    python3 -B control_dominancia_ternas.py n 6 2000 archivo
Cada línea trae un número y las ternas de un sistema rotulado. El rótulo es el rango de peso.

Partes:
0. Dos formas de calcular el orden de dominancia.
1. Lema 1. Transiciones al azar con orden de inserción libre y rectas de hasta 4 puntos.
   Si la transición es de dominancia de un lado, es compatible con pesos N + e enteros.
2. Criterio de parejas: es la pila D de la nota del 28 de noviembre y el criterio casi igual
   de CRITERIO_SIN_PESOS. Transiciones al azar en el orden por peso, con rectas de hasta 3 puntos.
   El criterio equivale a la compatibilidad con todos los pesos de prueba.
   Toda transición de un lado cumple el criterio.
3. Plano de Fano: los 30 rotulados, en tres modos. Ejemplo sin pila de punta.
3b. Todos los sistemas rotulados de 3 a 7 puntos.
4. Listas de fallas del control previo: último punto libre, punto aislado, primer prefijo malo.
5. Dos planos de Fano malos apilados, con 14 y 15 puntos.

La búsqueda de pilas prueba varios órdenes de los bloques, con topes crecientes.
El último intento no tiene tope. Una respuesta es siempre exacta.
"""
import itertools
import random
import sys
import time
from multiprocessing import Pool

sys.setrecursionlimit(100000)

FANO = [(0, 1, 3), (0, 2, 4), (0, 5, 6), (1, 2, 5), (1, 4, 6), (2, 3, 6), (3, 4, 5)]


# ---------- palabras y disposiciones ----------

def bloques(orden, rectas, i):
    """Bloques de la palabra del centro orden[i]. Cada recta por el centro da sus puntos anteriores."""
    c = orden[i]
    previos = set(orden[:i])
    usados = set()
    res = []
    for r in rectas:
        if c in r:
            b = tuple(sorted((x for x in r if x != c and x in previos), reverse=True))
            if b:
                res.append(b)
                usados.update(b)
    # las sueltas van de liviana a pesada: la búsqueda prueba primero ese orden y termina antes
    res += [(x,) for x in sorted(previos - usados)]
    return res


def prefijos(disposicion):
    """Prefijos de una disposición, sin el vacío. Cada prefijo es una tupla decreciente."""
    res = []
    actual = ()
    for b in disposicion:
        actual = tuple(sorted(actual + tuple(b), reverse=True))
        res.append(actual)
    return res


# ---------- los tres órdenes entre conjuntos ----------

def menor(x, y):
    """x ⪯ y: para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y.

    x, y son tuplas decrecientes. Equivale a: len(x) <= len(y) y x[k] <= y[k] para todo k."""
    return len(x) <= len(y) and all(a <= b for a, b in zip(x, y))


def menor_lento(x, y):
    """La definición literal, para controlar a 'menor'."""
    for umbral in set(x) | set(y):
        if sum(1 for a in x if a >= umbral) > sum(1 for a in y if a >= umbral):
            return False
    return True


def sirve(p, v, g, modo):
    """¿El prefijo nuevo v sirve al prefijo viejo p? g es el centro anterior."""
    if modo == "dos":       # dominancia de PEGADOS_Y_DOMINANCIA, §6
        return menor(p, v) and menor(v, tuple(sorted(p + (g,), reverse=True)))
    if len(v) == len(p):    # dominancia de un lado, condición (i)
        return menor(p, v)
    if len(v) == len(p) + 1:  # condición (ii)
        return menor(v, tuple(sorted(p + (g,), reverse=True)))
    return False


def transicion(viejos, nuevos, g, modo):
    """viejos, nuevos: listas de prefijos. Cada prefijo viejo necesita un prefijo nuevo que lo sirva."""
    return all(any(sirve(p, v, g, modo) for v in nuevos) for p in viejos)


def criterio_parejas(vieja, nueva):
    """Criterio de parejas. Orden por peso y rectas de hasta 3 puntos. vieja, nueva: listas de bloques."""
    pv = prefijos(vieja)
    cortes = {len(p): p for p in pv}
    letras = pv[-1]
    m = len(letras)
    total = prefijos(nueva)[-1]
    antes = ()
    for b in nueva:
        ahora = tuple(sorted(antes + tuple(b), reverse=True))
        if len(b) == 2:
            j = len(antes) + 1                      # la pareja ocupa los lugares j y j+1
            if j - 1 >= 1 and j - 1 in cortes:      # condición (L)
                if not menor(cortes[j - 1], antes):
                    return False
            if j in cortes and j < m:               # condición (R)
                suf_nuevo = tuple(x for x in total if x not in set(ahora))
                suf_viejo = tuple(x for x in letras if x not in set(cortes[j]))
                if not menor(suf_viejo, suf_nuevo):
                    return False
        antes = ahora
    return True


# ---------- pesos reales ----------

def compatible_real(vieja, nueva, g, a):
    """Cada corte viejo c tiene un corte nuevo en [c, c + a_g]."""
    def cortes(d):
        s = 0
        res = [0]
        for b in d:
            s += sum(a[x] for x in b)
            res.append(s)
        return res
    cn = cortes(nueva)
    return all(any(c <= d <= c + a[g] for d in cn) for c in cortes(vieja))


def pesos_de_prueba(puntos, rng, estricto):
    """Vectores e débilmente crecientes en el rótulo, con N >= suma de e (o N > suma si estricto)."""
    pts = sorted(puntos)
    listas = [[0] * len(pts)]
    for corte in range(1, len(pts)):
        listas.append([0] * corte + [1] * (len(pts) - corte))
    for _ in range(4):
        listas.append(sorted(rng.randrange(0, 50) for _ in pts))
    listas.append(sorted(rng.sample(range(1, 10 ** 6), len(pts))))
    res = []
    for e in listas:
        base = sum(e) + (1 if estricto else 0)
        for n_grande in (base, base + rng.randrange(1, 1000)):
            if n_grande >= 1:
                res.append({x: n_grande + e[k] for k, x in enumerate(pts)})
    return res


# ---------- búsqueda de pilas ----------

def extensiones(viejos, bl, g, modo):
    """Disposiciones nuevas (como listas de prefijos) que siguen a los prefijos viejos."""
    m = len(bl)
    usado = [False] * m
    pref = [()]

    def rec(pend, puestos):
        if puestos == m:
            if pend == len(viejos):
                yield tuple(pref[1:])
            return
        for j in range(m):
            if usado[j]:
                continue
            v = tuple(sorted(pref[-1] + bl[j], reverse=True))
            s = len(v)
            q = pend
            bien = True
            while q < len(viejos) and len(viejos[q]) < s:
                if len(viejos[q]) == s - 1 and sirve(viejos[q], v, g, modo):
                    q += 1
                else:
                    bien = False
                    break
            if not bien:
                continue
            if q < len(viejos) and len(viejos[q]) == s and sirve(viejos[q], v, g, modo):
                q += 1
            usado[j] = True
            pref.append(v)
            yield from rec(q, puestos + 1)
            pref.pop()
            usado[j] = False

    yield from rec(0, 0)


def extensiones_parejas(vieja_prefijos, bl):
    """Disposiciones nuevas que cumplen el criterio de parejas."""
    vieja = []
    antes = set()
    for p in vieja_prefijos:
        vieja.append(tuple(x for x in p if x not in antes))
        antes = set(p)
    for perm in itertools.permutations(bl):
        if criterio_parejas(vieja, list(perm)):
            yield tuple(prefijos(perm))


class Tope(Exception):
    """La búsqueda pasó su tope de estados sin decidir."""


def busca_pila(orden, rectas, modo, todas=False, tope=None, semilla=None):
    """Búsqueda en profundidad con memoria de estados muertos.

    Con semilla, baraja los bloques de cada palabra: cambia el orden de prueba y no la respuesta.
    Con tope, lanza Tope si visita más estados. Una respuesta sin Tope es exacta."""
    n = len(orden)
    bls = [None] + [bloques(orden, rectas, i) for i in range(1, n)]
    if semilla is not None:
        rng = random.Random(semilla)
        for b in bls[1:]:
            rng.shuffle(b)
    muertos = set()
    pilas = []
    pila = [((orden[0],),)]
    visitas = [0]

    def sigue(i, viejos):
        if modo == "parejas":
            return extensiones_parejas(viejos, bls[i])
        return extensiones(viejos, bls[i], orden[i - 1], modo)

    def busca(i, viejos):
        if i == n:
            if todas:
                pilas.append(list(pila))
                return False
            return True
        clave = (i, viejos)
        if clave in muertos:
            return False
        visitas[0] += 1
        if tope is not None and visitas[0] > tope:
            raise Tope()
        for nuevos in sigue(i, viejos):
            pila.append(nuevos)
            r = busca(i + 1, nuevos)
            pila.pop()
            if r:
                return True
        if not todas:
            muertos.add(clave)
        return False

    r = busca(2, ((orden[0],),)) if n >= 2 else True
    return pilas if todas else r


def admite(orden, rectas, modo, todas=False):
    """Decide si el orden admite pila. modo: 'dos', 'uno' o 'parejas'. Con todas=True lista las pilas.

    Prueba varios órdenes de los bloques, con topes crecientes. El último intento no tiene tope."""
    if todas:
        return busca_pila(orden, rectas, modo, todas=True)
    for intento in range(30):
        try:
            return busca_pila(orden, rectas, modo, tope=3000 * (intento + 1), semilla=intento)
        except Tope:
            pass
    return busca_pila(orden, rectas, modo)


def con_ultimo(n, f):
    """Orden por peso con el punto f al final."""
    return [x for x in range(n) if x != f] + [f]


def ultimos_buenos(rectas, n, modo="uno"):
    return [f for f in range(n) if admite(con_ultimo(n, f), rectas, modo)]


# ---------- parte 0 ----------

def parte_0(rng, casos):
    for _ in range(casos):
        x = tuple(sorted(rng.sample(range(10), rng.randrange(0, 6)), reverse=True))
        y = tuple(sorted(rng.sample(range(10), rng.randrange(0, 6)), reverse=True))
        assert menor(x, y) == menor_lento(x, y), (x, y)
    return casos


def todos_los_sistemas(n):
    """Todos los sistemas de ternas rotulados de n puntos."""
    ternas = list(itertools.combinations(range(n), 3))

    def sigue(k, elegidas, pares):
        if k == len(ternas):
            yield tuple(elegidas)
            return
        yield from sigue(k + 1, elegidas, pares)
        nuevos = set(itertools.combinations(ternas[k], 2))
        if not (nuevos & pares):
            yield from sigue(k + 1, elegidas + [ternas[k]], pares | nuevos)

    yield from sigue(0, [], set())


def tarea_chicos(args):
    rectas, n = args
    if admite(list(range(n)), rectas, "uno"):
        return n, True, n, rectas
    return n, False, len(ultimos_buenos(rectas, n)), rectas


def parte_chicos(procesos):
    """Sistemas de 3 a 7 puntos: orden puro y, si falla, último punto libre."""
    res = {}
    malos = []
    with Pool(procesos) as p:
        trabajos = [(s, n) for n in range(3, 8) for s in todos_los_sistemas(n)]
        for n, puro, nb, rectas in p.imap_unordered(tarea_chicos, trabajos, chunksize=200):
            d = res.setdefault(n, [0, 0, 99])
            d[0] += 1
            d[1] += (not puro)
            if not puro:
                d[2] = min(d[2], nb)
                malos.append(tuple(sorted(rectas)))
    return res, sorted(malos)


# ---------- parte 1 ----------

def espacio_azar(n, rng, largo):
    """Rectas de 3 a 'largo' puntos, sin dos puntos comunes."""
    pares = set()
    rectas = []
    cand = [c for k in range(3, largo + 1) for c in itertools.combinations(range(n), k)]
    rng.shuffle(cand)
    for c in cand:
        ps = list(itertools.combinations(c, 2))
        if any(p in pares for p in ps) or rng.random() < 0.3:
            continue
        rectas.append(c)
        pares.update(ps)
    return rectas


def parte_1(rng, casos):
    de_un_lado = 0
    pruebas = 0
    for _ in range(casos):
        n = rng.randrange(4, 9)
        rectas = espacio_azar(n, rng, 4)
        orden = list(range(n))
        rng.shuffle(orden)
        i = rng.randrange(2, n)
        vieja = bloques(orden, rectas, i - 1)
        nueva = bloques(orden, rectas, i)
        rng.shuffle(vieja)
        rng.shuffle(nueva)
        g = orden[i - 1]
        if not transicion(prefijos(vieja), prefijos(nueva), g, "uno"):
            continue
        de_un_lado += 1
        for a in pesos_de_prueba(orden[:i], rng, estricto=False):
            pruebas += 1
            assert compatible_real(vieja, nueva, g, a), ("Lema 1", rectas, orden, vieja, nueva, a)
    return de_un_lado, pruebas


# ---------- parte 2 ----------

def parte_2(rng, casos):
    con_criterio = sin_criterio = solo_parejas = 0
    for _ in range(casos):
        n = rng.randrange(4, 9)
        rectas = espacio_azar(n, rng, 3)
        f = rng.randrange(n)
        orden = con_ultimo(n, f)
        i = rng.randrange(2, n)
        vieja = bloques(orden, rectas, i - 1)
        nueva = bloques(orden, rectas, i)
        rng.shuffle(vieja)
        rng.shuffle(nueva)
        g = orden[i - 1]
        crit = criterio_parejas(vieja, nueva)
        reales = [compatible_real(vieja, nueva, g, a) for a in pesos_de_prueba(orden[:i], rng, estricto=True)]
        if crit:
            con_criterio += 1
            assert all(reales), ("criterio de parejas, suficiencia", rectas, orden, vieja, nueva)
        else:
            sin_criterio += 1
            assert not all(reales), ("criterio de parejas, necesidad", rectas, orden, vieja, nueva)
        if transicion(prefijos(vieja), prefijos(nueva), g, "uno"):
            assert crit, ("un lado implica parejas", rectas, orden, vieja, nueva)
        elif crit:
            solo_parejas += 1
    return con_criterio, sin_criterio, solo_parejas


# ---------- parte 3 ----------

def rotulados_fano():
    vistos = set()
    for p in itertools.permutations(range(7)):
        t = tuple(sorted(tuple(sorted(p[x] for x in r)) for r in FANO))
        vistos.add(t)
    return sorted(vistos)


def texto(rectas):
    return " ".join("".join("%x" % x for x in r) for r in rectas)


def parte_3():
    rot = rotulados_fano()
    orden = list(range(7))
    cuenta = {"dos": 0, "uno": 0, "parejas": 0}
    malos = []
    minimo = 7
    for t in rot:
        r = {modo: admite(orden, t, modo) for modo in cuenta}
        assert (not r["dos"] or r["uno"]) and (not r["uno"] or r["parejas"])
        for modo in cuenta:
            cuenta[modo] += r[modo]
        if not r["uno"]:
            malos.append(t)
        minimo = min(minimo, len(ultimos_buenos(t, 7)))
    # ejemplo sin pila de punta
    ejemplo = ((0, 1, 3), (0, 2, 5), (0, 4, 6), (1, 2, 4), (1, 5, 6), (2, 3, 6), (3, 4, 5))
    assert ejemplo in rot
    datos = {}
    for modo in ("uno", "parejas"):
        pilas = admite(orden, ejemplo, modo, todas=True)
        # disposición de la palabra del centro 5: es la quinta de la pila; el centro anterior es 4
        medio = 0
        for p in pilas:
            d5 = p[4]
            assert len(d5) == 3
            if 4 in d5[1] and 4 not in d5[0]:
                medio += 1
        datos[modo] = (len(pilas), medio)
    return len(rot), cuenta, malos, minimo, datos


# ---------- parte 4 ----------

def lee(archivo):
    res = []
    for linea in open(archivo):
        campos = linea.split()
        if campos:
            res.append(tuple(tuple(int(c) for c in t) for t in campos[1:]))
    return res


def tarea_4(args):
    rectas, n = args
    buenos = ultimos_buenos(rectas, n)
    puro = (n - 1) in buenos
    aislado = None
    puro_parejas = True
    parejas_alguno = True
    if not puro:
        corridas = [tuple(x + 1 for x in r) for r in rectas]
        aislado = admite(list(range(n + 1)), corridas, "uno")
        puro_parejas = admite(list(range(n)), rectas, "parejas")
    if len(buenos) < n:
        # el criterio de parejas es más débil: cuenta los últimos puntos que solo sirven con él
        parejas_alguno = len(ultimos_buenos(rectas, n, "parejas"))
    else:
        parejas_alguno = n
    fallan = [] if puro else [f for f in range(n) if f not in buenos]
    # tamaño del primer prefijo sin pila de un lado, en el orden puro
    prefijo = None
    if not puro:
        prefijo = n
        for k in range(3, n):
            if not admite(list(range(k)), [r for r in rectas if max(r) < k], "uno"):
                prefijo = k
                break
    # en un sistema malo mínimo: ¿el punto más pesado está en una terna con cada uno de los demás?
    llena = prefijo == n and all(len(b) == 2 for b in bloques(list(range(n)), rectas, n - 1))
    return len(buenos), puro, aislado, puro_parejas, parejas_alguno, fallan, prefijo, llena


def parte_4(archivo, n, procesos):
    sistemas = lee(archivo)
    hist = {}
    hist_parejas = {}
    por_rotulo = {}
    prefijos = {}
    esperados = 0
    llenas = 0
    puros_malos = 0
    puros_malos_parejas = 0
    arreglados = 0
    with Pool(procesos) as p:
        for nb, puro, aislado, puro_parejas, nb_parejas, fallan, prefijo, llena in p.imap_unordered(tarea_4, [(s, n) for s in sistemas], chunksize=50):
            hist[nb] = hist.get(nb, 0) + 1
            hist_parejas[nb_parejas] = hist_parejas.get(nb_parejas, 0) + 1
            if not puro:
                puros_malos += 1
                arreglados += bool(aislado)
            puros_malos_parejas += not puro_parejas
            for f in fallan:
                por_rotulo[f] = por_rotulo.get(f, 0) + 1
            if not puro:
                prefijos[prefijo] = prefijos.get(prefijo, 0) + 1
                # fallan los puntos de fuera del primer prefijo malo; si el prefijo es todo, falla el más pesado
                esperados += fallan == list(range(min(prefijo, n - 1), n))
                llenas += llena
    return (len(sistemas), sorted(hist.items()), puros_malos, arreglados, puros_malos_parejas, sorted(hist_parejas.items()),
            sorted(por_rotulo.items()), sorted(prefijos.items()), esperados, llenas)


# ---------- parte 5 ----------

def parte_5(malos):
    res = []
    for a, b in itertools.product(range(len(malos)), repeat=2):
        dos = list(malos[a]) + [tuple(x + 7 for x in r) for r in malos[b]]
        buenos = ultimos_buenos(dos, 14)
        con_aislado = admite(list(range(15)), [tuple(x + 1 for x in r) for r in dos], "uno")
        res.append((a, b, buenos, con_aislado))
    return res


if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    archivos = sys.argv[2:5]
    t0 = time.time()
    rng = random.Random(20261218)
    print("Control de DOMINANCIA_DE_UN_LADO.md. Ningún humano revisó este archivo.")

    print(f"Parte 0. Las dos formas del orden coinciden en {parte_0(rng, 200000)} pares al azar.", flush=True)

    u, pruebas = parte_1(rng, 40000)
    print(f"Parte 1. Lema 1: {u} transiciones de un lado, con orden libre y rectas de hasta 4 puntos.")
    print(f"   Compatibles con pesos enteros en las {pruebas} pruebas. Fallas: 0.", flush=True)

    si, no, solo = parte_2(rng, 40000)
    print(f"Parte 2. Criterio de parejas: {si} transiciones con el criterio y {no} sin él.")
    print("   Con criterio: compatibles con todos los pesos de prueba. Sin criterio: falla algún peso de prueba.")
    print(f"   Con criterio y sin dominancia de un lado: {solo}.", flush=True)

    total, cuenta, malos, minimo, datos = parte_3()
    print(f"Parte 3. Plano de Fano: {total} rotulados. Con pila en el orden por peso puro:")
    print(f"   dominancia de dos lados {cuenta['dos']}, de un lado {cuenta['uno']}, criterio de parejas {cuenta['parejas']}.")
    for t in malos:
        print("   sin pila de un lado en el orden puro:", texto(t))
    print(f"   Mínimo de últimos puntos buenos, de un lado: {minimo} de 7.")
    print(f"   Ejemplo 013 025 046 124 156 236 345: pilas de un lado {datos['uno'][0]}, con el 4 en el bloque del medio de la palabra del 5: {datos['uno'][1]}.")
    print(f"   El mismo ejemplo con el criterio de parejas: pilas {datos['parejas'][0]}, con el 4 en el medio: {datos['parejas'][1]}.", flush=True)
    assert total == 30 and cuenta == {"dos": 22, "uno": 27, "parejas": 27} and len(malos) == 3
    assert datos["uno"][0] == datos["uno"][1] and datos["parejas"][0] == datos["parejas"][1]

    chicos, malos_chicos = parte_chicos(procesos)
    # los seis sistemas malos de 7 puntos: los tres planos malos y los mismos sin la recta contenida en {0, 1, 2, 3}
    esperados = [tuple(sorted(t)) for t in malos]
    esperados += [tuple(r for r in t if not set(r) <= {0, 1, 2, 3}) for t in esperados]
    assert malos_chicos == sorted(esperados) and all(len(t) in (6, 7) for t in malos_chicos)
    for n in sorted(chicos):
        cant, malos_puro, minimo_n = chicos[n]
        cola = f" Mínimo de últimos puntos buenos entre ellos: {minimo_n}." if malos_puro else ""
        print(f"Parte 3b. Todos los sistemas rotulados de {n} puntos: {cant}. Sin pila de un lado en el orden puro: {malos_puro}.{cola}", flush=True)
    print("   Los 6 sistemas malos de 7 puntos son los tres planos malos y los mismos sin la recta contenida en {0, 1, 2, 3}.")
    assert [chicos[n][0] for n in range(3, 8)] == [2, 5, 26, 271, 5596]
    assert all(chicos[n][1] == 0 or chicos[n][2] >= 1 for n in chicos)

    todo_bien = True
    for k, archivo in enumerate(archivos):
        n = 7 + k
        cant, hist, puros_malos, arreglados, puros_malos_parejas, hist_parejas, por_rotulo, prefijos, esperados, llenas = parte_4(archivo, n, procesos)
        print(f"Parte 4. Lista de {n} puntos: {cant} sistemas. Cantidad de últimos puntos buenos -> sistemas: {hist}.")
        print(f"   Lo mismo con el criterio de parejas: {hist_parejas}.")
        print(f"   Sin pila de un lado en el orden puro: {puros_malos}. Con un punto aislado más liviano agregado: {arreglados} con pila.")
        print(f"   Sin pila de parejas en el orden puro: {puros_malos_parejas}.")
        print(f"   En los sistemas sin pila de un lado en el orden puro, rótulo del último punto que falla -> sistemas: {por_rotulo}.")
        print(f"   Tamaño del primer prefijo sin pila en el orden puro -> sistemas: {prefijos}.")
        print(f"   Fallan exactamente los puntos de fuera de ese prefijo, o el más pesado si el prefijo es todo: {esperados} de {puros_malos}.")
        minimos = dict(prefijos).get(n, 0)
        print(f"   Sistemas malos mínimos, con prefijo de {n} puntos: {minimos}. Con cima llena, o sea con el punto más pesado en una terna con cada uno de los demás: {llenas}.")
        todo_bien = todo_bien and llenas == minimos
        todo_bien = todo_bien and all(f >= n - 2 for f, _ in por_rotulo) and esperados == puros_malos
        sys.stdout.flush()
        todo_bien = todo_bien and hist[0][0] >= 1 and arreglados == puros_malos
    if not archivos:
        print("Parte 4. Sin archivos de fallas. No se corre.")

    for a, b, buenos, con_aislado in parte_5(malos):
        print(f"Parte 5. Planos malos {a} y {b} apilados, 14 puntos: últimos puntos buenos {buenos}. Con punto aislado más liviano, orden puro: {con_aislado}.")
        sys.stdout.flush()
        todo_bien = todo_bien and buenos == list(range(7)) and con_aislado

    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: todo coincide con la nota." if todo_bien else "RESULTADO: HAY DIFERENCIAS.")
