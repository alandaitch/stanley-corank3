#!/usr/bin/env python3
"""Control de TRES_PASOS_DOS_PAREJAS.md.
Ningún humano revisó este archivo. Comprueba casos. Las pruebas a mano están en la nota.

Uso: python3 -B control_tres_pasos_ventana.py [c_directo] [semilla]
     c_directo: tope de la parte 4 (por defecto 11). semilla: por defecto 20261221.
     python3 -B control_tres_pasos_ventana.py cuatro c1 c2 ...   (parte optativa, lenta)

Modelo: orden por peso puro y pila de un lado. Palabras abstractas: no pide compatibilidad.
W_m tiene las letras 0..m-1. Una palabra es un emparejamiento parcial de sus letras.
U_j es la lista de las letras 0..c-4 en orden creciente con la letra c-3 en el lugar j.
Un caso es un par de palabras (W_{c-1}, W_c). W_{c-2} no tiene parejas.
Un caso es irreducible si toda letra 0..c-4 está en alguna pareja de W_{c-1} o de W_c.

Parte 1 (base del Teorema T). Casos irreducibles con a lo sumo dos parejas en cada palabra,
   c de 3 a 12. Busca una cadena U_0 -> B -> E y la revisa con la definición literal.
Parte 2 (Lema H y su recíproca). Inserta una letra suelta por un hilo y revisa la transición.
   Borra una letra suelta puesta por un hilo y revisa la transición.
Parte 3 (reducción completa). Reduce cada caso a uno irreducible, toma su cadena,
   reinserta las letras por hilos y revisa la cadena final. Debe arrancar en U_0.
Parte 4 (búsqueda directa, sin reducción). Todos los casos con a lo sumo dos parejas.
Parte 5 (límites). Casos sin cadena desde ninguna lista universal. Borrado sin hilo.
Parte 6 (base del Teorema T′). Casos irreducibles con a lo sumo una pareja en W_{c-1}
   y exactamente tres en W_c. Busca una cadena desde alguna U_j.
Parte optativa «cuatro»: lo mismo con cuatro parejas en W_c, para los c dados.
"""
import itertools
import random
import sys
import time

try:
    import control_dominancia_un_lado as puente
except ImportError:  # el control corre igual sin el cruce
    puente = None


# ---------- definiciones literales ----------

def gale(x, y):
    """x ⪯ y: para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y."""
    return all(sum(1 for a in x if a >= t) <= sum(1 for a in y if a >= t) for t in x)


def prefijos(disp):
    """Prefijos de una disposición (lista de bloques), con el total y sin el vacío."""
    res = []
    acc = frozenset()
    for b in disp:
        acc = acc | frozenset(b)
        res.append(acc)
    return res


def sirve(p, v, g):
    """¿El prefijo nuevo v sirve al prefijo viejo p? g es la letra nueva."""
    if len(v) == len(p):
        return gale(p, v)
    if len(v) == len(p) + 1:
        return gale(v, p | {g})
    return False


def transicion(vieja, nueva, g):
    """Definición literal: cada prefijo de la vieja tiene un servidor en la nueva."""
    pn = prefijos(nueva)
    return all(any(sirve(p, v, g) for v in pn) for p in prefijos(vieja))


def transicion_puente(vieja, nueva, g):
    """La misma transición con las funciones del control del puente, si están."""
    if puente is None:
        return True
    return puente.transicion(puente.prefijos(vieja), puente.prefijos(nueva), g, "uno")


def revisa(vieja, nueva, g):
    return transicion(vieja, nueva, g) and transicion_puente(vieja, nueva, g)


# ---------- palabras ----------

def emparejamientos(letras, k):
    """Emparejamientos con exactamente k parejas sobre las letras dadas."""
    letras = list(letras)
    if k == 0:
        yield ()
        return
    if len(letras) < 2 * k:
        return
    a, resto = letras[0], letras[1:]
    yield from emparejamientos(resto, k)
    for i, b in enumerate(resto):
        for r in emparejamientos(resto[:i] + resto[i + 1:], k - 1):
            yield ((a, b),) + r


def todos_los_emparejamientos(letras):
    letras = list(letras)
    for k in range(len(letras) // 2 + 1):
        yield from emparejamientos(letras, k)


def bloques(n, parejas):
    """Bloques de la palabra con letras 0..n-1 y esas parejas: parejas primero, sueltas después."""
    en = {z for p in parejas for z in p}
    return [tuple(p) for p in parejas] + [(z,) for z in range(n) if z not in en]


def universal(c, j):
    base = list(range(c - 3))
    return [(z,) for z in base[:j] + [c - 3] + base[j:]]


def irreducible(c, m1, m2):
    en = {z for p in m1 for z in p} | {z for p in m2 for z in p}
    return all(z in en for z in range(c - 3))


# ---------- búsqueda con máscaras de bits ----------

def unos(x):
    return bin(x).count("1")


def masc(b):
    m = 0
    for z in b:
        m |= 1 << z
    return m


def menor_bits(x, y, n):
    for t in range(n):
        if unos(x >> t) > unos(y >> t):
            return False
    return True


def extensiones(vieja, bl, g, n):
    """Disposiciones de los bloques bl que siguen a la disposición vieja. n: cantidad de letras."""
    viejos = []
    acc = 0
    for b in vieja[:-1]:
        acc |= masc(b)
        viejos.append(acc)
    tv = [unos(p) for p in viejos]
    nv = len(viejos)
    mb = [masc(b) for b in bl]
    tam = [len(b) for b in bl]
    nb = len(bl)
    usado = [False] * nb
    orden = []
    gm = 1 << g

    def rec(acc, s, q, puestos):
        if puestos == nb:
            if q == nv:
                yield [bl[j] for j in orden]
            return
        for j in range(nb):
            if usado[j]:
                continue
            v = acc | mb[j]
            s2 = s + tam[j]
            q2 = q
            bien = True
            while q2 < nv and tv[q2] < s2:
                if tv[q2] == s2 - 1 and menor_bits(v, viejos[q2] | gm, n):
                    q2 += 1
                else:
                    bien = False
                    break
            if not bien:
                continue
            if q2 < nv and tv[q2] == s2 and menor_bits(viejos[q2], v, n):
                q2 += 1
            usado[j] = True
            orden.append(j)
            yield from rec(v, s2, q2, puestos + 1)
            orden.pop()
            usado[j] = False

    yield from rec(0, 0, 0, 0)


def cadena(c, lista, m1, m2):
    """Primera cadena lista -> B -> E, o None. B es de W_{c-1} y E de W_c."""
    b1 = bloques(c - 1, m1)
    b2 = bloques(c, m2)
    for B in extensiones(lista, b1, c - 2, c):
        for E in extensiones(B, b2, c - 1, c):
            return B, E
    return None


def cadena_con_tope(c, lista, m1, m2, tope_b=6, ordenes=8):
    """Como cadena, con otro orden de búsqueda. Evita casos raros muy lentos de la búsqueda en un solo orden.
    Prueba varios órdenes fijos de los bloques de W_{c-1}. En cada uno mira a lo sumo tope_b disposiciones B.
    Si ningún orden da una cadena, hace la búsqueda completa. El resultado «no hay cadena» sale siempre de ahí."""
    b1 = bloques(c - 1, m1)
    b2 = bloques(c, m2)
    for s in range(ordenes):
        bb = list(b1)
        if s:
            random.Random(s).shuffle(bb)
        for B in itertools.islice(extensiones(lista, bb, c - 2, c), tope_b):
            for E in extensiones(B, b2, c - 1, c):
                return B, E
    return cadena(c, lista, m1, m2)


def cadena_bruta(c, lista, m1, m2):
    """Lo mismo por fuerza bruta, con la definición literal. Solo para casos chicos."""
    b1 = bloques(c - 1, m1)
    b2 = bloques(c, m2)
    for B in itertools.permutations(b1):
        if not transicion(lista, B, c - 2):
            continue
        for E in itertools.permutations(b2):
            if transicion(B, E, c - 1):
                return list(B), list(E)
    return None


# ---------- hilos ----------

def sube(b, r):
    """Corre un lugar hacia arriba las letras mayores o iguales que r."""
    return tuple(x + 1 if x >= r else x for x in b)


def baja(b, r):
    """Corre un lugar hacia abajo las letras mayores que r. El bloque no contiene a r."""
    return tuple(x - 1 if x > r else x for x in b)


def pone(disp, r, lugar):
    """Disposición con la letra nueva de rango r puesta después de los primeros «lugar» bloques."""
    d = [sube(b, r) for b in disp]
    return d[:lugar] + [(r,)] + d[lugar:]


def saca(disp, r):
    return [baja(b, r) for b in disp if b != (r,)]


def servidores(disp_vieja, lugar, disp_nueva, g):
    """Lugares de la disposición nueva cuyo prefijo sirve al prefijo viejo de ese lugar.
    El prefijo vacío sirve al vacío."""
    pv = [frozenset()] + prefijos(disp_vieja)
    pn = [frozenset()] + prefijos(disp_nueva)
    return [i for i, v in enumerate(pn) if sirve(pv[lugar], v, g)]


def lugar_de(disp, r):
    return disp.index((r,))


# ---------- partes ----------

def parte_1():
    print("Parte 1. Base del Teorema T: casos irreducibles con a lo sumo dos parejas por palabra.")
    total = fallas = 0
    for c in range(3, 13):
        linea = []
        for t in range(3):
            for k in range(3):
                n = 0
                for m1 in emparejamientos(range(c - 1), t):
                    for m2 in emparejamientos(range(c), k):
                        if not irreducible(c, m1, m2):
                            continue
                        n += 1
                        U0 = universal(c, 0)
                        r = cadena(c, U0, m1, m2)
                        if r is None or not (revisa(U0, r[0], c - 2) and revisa(r[0], r[1], c - 1)):
                            fallas += 1
                            print("   FALLA c=%d W_{c-1}=%s W_c=%s" % (c, m1, m2))
                if n:
                    linea.append("(%d,%d): %d" % (t, k, n))
                total += n
        print("   c=%d: %s" % (c, "; ".join(linea) if linea else "ningún caso irreducible"))
    print("   casos irreducibles: %d. Sin cadena desde U_0: %d." % (total, fallas))
    return fallas


def casos_hilo(m, rng, cuantos):
    """Transiciones válidas con m letras viejas. Todas si cuantos es None; si no, una muestra."""
    viejas = list(todos_los_emparejamientos(range(m)))
    nuevas = list(todos_los_emparejamientos(range(m + 1)))
    if cuantos is None:
        for mv in viejas:
            for D in itertools.permutations(bloques(m, mv)):
                for mn in nuevas:
                    for E in itertools.permutations(bloques(m + 1, mn)):
                        if transicion(D, E, m):
                            yield list(D), list(E)
        return
    hechos = 0
    while hechos < cuantos:
        mv = rng.choice(viejas)
        mn = rng.choice(nuevas)
        D = bloques(m, mv)
        rng.shuffle(D)
        sigue = list(itertools.islice(extensiones(D, bloques(m + 1, mn), m, m + 1), 40))
        if not sigue:
            continue
        hechos += 1
        yield D, rng.choice(sigue)


def parte_2(rng):
    print("Parte 2. Lema H (inserción por hilo) y su recíproca (borrado por hilo).")
    fallas = 0
    for m, cuantos in ((1, None), (2, None), (3, None), (4, 3000), (5, 3000), (6, 2000), (7, 1000)):
        trans = ins = bor = 0
        for D, E in casos_hilo(m, rng, cuantos):
            trans += 1
            g = m
            for r in range(m + 1):                 # rango de la letra nueva: 0..m, menor que g+1
                for lq in range(len(D) + 1):       # prefijo Q de D: los primeros lq bloques
                    for le in servidores(D, lq, E, g):
                        D2 = pone(D, r, lq)
                        E2 = pone(E, r, le)
                        ins += 1
                        if not revisa(D2, E2, g + 1):
                            fallas += 1
                            print("   FALLA de inserción", D, E, r, lq, le)
            # recíproca: una letra suelta que ya estaba y cuyo prefijo anterior en E
            # sirve a su prefijo anterior en D. Borrarla debe dejar una transición.
            for z in range(m):
                if (z,) in D and (z,) in E:
                    lq = lugar_de(D, z)
                    le = lugar_de(E, z)
                    D0 = saca(D, z)
                    E0 = saca(E, z)
                    if le in servidores(D0, lq, E0, g - 1):
                        bor += 1
                        if not revisa(D0, E0, g - 1):
                            fallas += 1
                            print("   FALLA de borrado por hilo", D, E, z)
        modo = "todas" if cuantos is None else "muestra"
        print("   m=%d (%s): %d transiciones, %d inserciones por hilo, %d borrados por hilo" % (m, modo, trans, ins, bor))
    print("   fallas: %d." % fallas)
    return fallas


def reduce_caso(c, m1, m2):
    """Quita letras genéricas, de a una, hasta un caso irreducible. Devuelve el caso y las letras quitadas."""
    quitadas = []
    while True:
        en = {z for p in m1 for z in p} | {z for p in m2 for z in p}
        gen = [z for z in range(c - 3) if z not in en]
        if not gen:
            return c, m1, m2, quitadas
        z = gen[0]
        m1 = tuple(baja(p, z) for p in m1)
        m2 = tuple(baja(p, z) for p in m2)
        c -= 1
        quitadas.append(z)


def levanta(c, U, B, E, z):
    """Reinserta la letra z por un hilo que arranca en el prefijo de U anterior a su lugar ordenado.
    Entra el caso de c-1 letras de arriba; sale el de c."""
    lu = 1 + z                      # U_0 de c-1: la letra c-4, después 0..z-1: son 1+z bloques
    lb = servidores(U, lu, B, c - 3)[0]
    le = servidores(B, lb, E, c - 2)[0]
    return pone(U, z, lu), pone(B, z, lb), pone(E, z, le)


def prueba_reduccion(c, m1, m2, base):
    c0, a1, a2, quitadas = reduce_caso(c, m1, m2)
    clave = (c0, a1, a2)
    if clave not in base:
        base[clave] = cadena(c0, universal(c0, 0), a1, a2)
    if base[clave] is None:
        return False
    U = universal(c0, 0)
    B, E = base[clave]
    cc = c0
    for z in reversed(quitadas):
        cc += 1
        U, B, E = levanta(cc, U, B, E, z)
    if cc != c or U != universal(c, 0):
        return False
    if sorted(B) != sorted(bloques(c - 1, m1)) or sorted(E) != sorted(bloques(c, m2)):
        return False
    return revisa(U, B, c - 2) and revisa(B, E, c - 1)


def parte_3(rng):
    print("Parte 3. Reducción completa: caso irreducible, cadena, reinserción por hilos, revisión.")
    base = {}
    fallas = 0
    for c in range(3, 8):
        n = 0
        for t in range(3):
            for k in range(3):
                for m1 in emparejamientos(range(c - 1), t):
                    for m2 in emparejamientos(range(c), k):
                        n += 1
                        if not prueba_reduccion(c, m1, m2, base):
                            fallas += 1
                            print("   FALLA c=%d %s %s" % (c, m1, m2))
        print("   c=%d: %d casos, todos" % (c, n))
    for c in range(8, 17):
        n = 0
        for _ in range(1500):
            t = rng.randint(0, 2)
            k = rng.randint(0, 2)
            l1 = rng.sample(range(c - 1), 2 * t)
            l2 = rng.sample(range(c), 2 * k)
            m1 = tuple(tuple(sorted(l1[2 * i:2 * i + 2])) for i in range(t))
            m2 = tuple(tuple(sorted(l2[2 * i:2 * i + 2])) for i in range(k))
            n += 1
            if not prueba_reduccion(c, m1, m2, base):
                fallas += 1
                print("   FALLA c=%d %s %s" % (c, m1, m2))
        print("   c=%d: %d casos al azar" % (c, n))
    print("   casos irreducibles usados: %d. Fallas: %d." % (len(base), fallas))
    return fallas


def parte_4(tope):
    print("Parte 4. Búsqueda directa de la cadena U_0 -> B -> E, sin reducción. Revisa cada cadena con la definición literal.")
    fallas = 0
    for c in range(3, tope + 1):
        n = 0
        t0 = time.time()
        U0 = universal(c, 0)
        for t in range(3):
            for k in range(3):
                for m1 in emparejamientos(range(c - 1), t):
                    for m2 in emparejamientos(range(c), k):
                        n += 1
                        r = cadena_con_tope(c, U0, m1, m2)
                        if r is None or not (transicion(U0, r[0], c - 2) and transicion(r[0], r[1], c - 1)):
                            fallas += 1
                            print("   FALLA c=%d %s %s" % (c, m1, m2))
        print("   c=%d: %d casos, %.0f s" % (c, n, time.time() - t0))
        sys.stdout.flush()
    print("   fallas: %d." % fallas)
    return fallas


def compatibles(m1, m2, c):
    """Condición del Lema de capas entre W_{c-1} y W_c."""
    viejas = {frozenset(p) for p in m1}
    en = {z for p in m1 for z in p}
    for p in m2:
        if frozenset(p) in viejas:
            return False
        if c - 1 in p and (p[0] in en or p[1] in en):
            return False
    return True


def sin_universal(c, m1, m2):
    return all(cadena(c, universal(c, j), m1, m2) is None for j in range(c - 2))


def parte_5():
    print("Parte 5. Límites (datos).")
    fallas = 0
    # (a) tres parejas en W_7 y dos en W_8
    n = malos = muertas = 0
    for m1 in emparejamientos(range(7), 3):
        b1 = bloques(7, m1)
        sin_b = all(next(extensiones(universal(8, j), b1, 6, 8), None) is None for j in range(6))
        for m2 in emparejamientos(range(8), 2):
            if not compatibles(m1, m2, 8):
                continue
            n += 1
            if sin_universal(8, m1, m2):
                malos += 1
                if sin_b:
                    muertas += 1
    print("   (a) c=8, tres parejas en W_7 y dos en W_8, compatibles: %d casos, %d sin cadena desde ninguna U_j" % (n, malos))
    print("       de esos, con todas las listas universales sin continuación en W_7: %d" % muertas)
    m1 = ((0, 3), (1, 4), (2, 5))
    m2 = ((4, 5), (6, 7))
    bruta = [cadena_bruta(8, universal(8, j), m1, m2) for j in range(6)]
    print("       ejemplo %s %s por fuerza bruta: %s" % (m1, m2, "sin cadena" if not any(bruta) else "CON cadena"))
    print("       dato del revisor de ONCE_PUNTOS_POR_CAPAS, §7: 360. %s" % ("Coincide." if malos == 360 else "NO coincide."))
    if any(bruta):
        fallas += 1
    # (b) dos parejas en W_5 y tres en W_6
    n = malos = 0
    lista = []
    for m1 in emparejamientos(range(5), 2):
        for m2 in emparejamientos(range(6), 3):
            n += 1
            if sin_universal(6, m1, m2):
                malos += 1
                lista.append((m1, m2, compatibles(m1, m2, 6)))
                if any(cadena_bruta(6, universal(6, j), m1, m2) for j in range(4)):
                    fallas += 1
    print("   (b) c=6, dos parejas en W_5 y tres en W_6: %d casos, %d sin cadena desde ninguna U_j" % (n, malos))
    for m1, m2, comp in lista:
        print("       %s %s %s" % (m1, m2, "compatibles" if comp else "no compatibles"))
    # (c) borrar una letra suelta sin hilo no conserva la vida
    for m in (3, 4, 5):
        casos = muertas = 0
        ej = None
        for mv in todos_los_emparejamientos(range(m)):
            env = {x for p in mv for x in p}
            for mn in todos_los_emparejamientos(range(m + 1)):
                enn = {x for p in mn for x in p}
                gen = [z for z in range(m) if z not in env and z not in enn]
                if not gen:
                    continue
                bn = bloques(m + 1, mn)
                for C in itertools.permutations(bloques(m, mv)):
                    C = list(C)
                    if next(extensiones(C, bn, m, m + 1), None) is None:
                        continue
                    for z in gen:
                        casos += 1
                        C2 = saca(C, z)
                        bn2 = saca(bn, z)
                        if next(extensiones(C2, bn2, m - 1, m), None) is None:
                            muertas += 1
                            ej = ej or (C, mn, z)
        print(("   (c) m=%d: %d casos (C viva, z suelta en las dos palabras); C sin z muerta en %d %s" % (m, casos, muertas, ej or "")).rstrip())
    C = [(0,), (2,), (1,), (3,)]
    mn = ((0, 1), (2, 4))
    viva = any(transicion(C, E, 4) for E in itertools.permutations(bloques(5, mn)))
    muerta = not any(transicion(saca(C, 3), E, 3) for E in itertools.permutations(saca(bloques(5, mn), 3)))
    print("       ejemplo C=0 2 1 3, parejas {0,1},{2,4}, z=3, por fuerza bruta: C %s, C sin z %s" % ("viva" if viva else "muerta", "muerta" if muerta else "viva"))
    if not (viva and muerta):
        fallas += 1
    print("   fallas: %d." % fallas)
    return fallas


def base_universal(t_max, k, cs):
    """Casos irreducibles con a lo sumo t_max parejas en W_{c-1} y exactamente k en W_c."""
    total = fallas = sin0 = 0
    for c in cs:
        n = n0 = 0
        t0 = time.time()
        for t in range(t_max + 1):
            for m1 in emparejamientos(range(c - 1), t):
                for m2 in emparejamientos(range(c), k):
                    if not irreducible(c, m1, m2):
                        continue
                    n += 1
                    hallada = False
                    for j in range(c - 2):
                        U = universal(c, j)
                        r = cadena(c, U, m1, m2)
                        if r is not None:
                            hallada = revisa(U, r[0], c - 2) and revisa(r[0], r[1], c - 1)
                            if j > 0:
                                n0 += 1
                            break
                    if not hallada:
                        fallas += 1
                        print("   FALLA c=%d %s %s" % (c, m1, m2))
        print("   c=%d: %d casos irreducibles, %d sin cadena desde U_0, %.0f s" % (c, n, n0, time.time() - t0))
        sys.stdout.flush()
        total += n
        sin0 += n0
    print("   casos irreducibles: %d. Sin cadena desde U_0: %d. Sin cadena desde ninguna U_j: %d." % (total, sin0, fallas))
    return fallas


def parte_6():
    print("Parte 6. Base del Teorema T′: a lo sumo una pareja en W_{c-1} y exactamente tres en W_c.")
    return base_universal(1, 3, range(6, 13))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "cuatro":
        print("Parte optativa. A lo sumo una pareja en W_{c-1} y exactamente cuatro en W_c.")
        f = base_universal(1, 4, [int(x) for x in sys.argv[2:]])
        print("RESULTADO: %s" % ("sin fallas" if f == 0 else "%d FALLAS" % f))
        sys.exit(1 if f else 0)
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 20261221
    rng = random.Random(semilla)
    print("Control de TRES_PASOS_DOS_PAREJAS.md. Semilla %d. Cruce con el control del puente: %s." % (semilla, "sí" if puente else "no"))
    t0 = time.time()
    f = 0
    for parte in (parte_1, lambda: parte_2(rng), lambda: parte_3(rng), lambda: parte_4(tope), parte_5, parte_6):
        f += parte()
        sys.stdout.flush()
    print("Tiempo total: %.0f s." % (time.time() - t0))
    print("RESULTADO: %s" % ("sin fallas" if f == 0 else "%d FALLAS" % f))
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
