#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: forma de las fallas de dos pasos y lema de tres pasos.
Ningún humano revisó este archivo. Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_tres_pasos.py archivos_de_fallas [c_máximo] [c_máximo_de_la_parte_2] [procesos] [todas]
   Varios archivos van separados por comas. La parte 2 tarda: con c = 9 pide 5 minutos de un proceso.
   Corrida del registro: python3 -B control_tres_pasos.py dos_pasos_fallas.txt,dos_pasos_fallas_c10.txt 10 9 3
   Con c = 10 la parte 2 es lenta en Python: pide más de 20 minutos por terna de palabras, y esa corrida no se completó.
   El control control_tres_pasos_fino.cpp hace la parte 2 en C++, con c = 10 incluido.

Entrada: las fallas de dos pasos con dos parejas en la palabra de arriba, con c = 7, 8, 9 y 10.
Cada línea sale de control_dos_pasos.cpp:
    ./control_dos_pasos g hilos 1 2000 | grep "parejas_arriba=2 "       (g = c - 1)
con el comienzo «EJEMPLO parejas_arriba=2» cambiado por «c=...». Un prefijo es una máscara hexadecimal.
También lee las líneas «FALLA c=...» de control_dos_pasos_fino.cpp. Una pareja se escribe con sus dos
letras pegadas, o separadas por una coma si alguna tiene dos cifras.

Parte 1. Con c = 7, 8 y 9 las fallas son exactamente la familia F. Con c = 10 la familia F está contenida
   y hay 144 fallas más, en dos ternas de palabras que no son de F. La familia F:
   W_{c-2} sin parejas; W_{c-1} con las parejas {0, c-3}, {1, c-2} o {0, c-2}, {1, c-3};
   W_c con la pareja {0, 1} y otra pareja de letras entre 2 y c-4;
   C = las letras 0 y 1, después las letras 2, ..., c-4 en cualquier orden, después c-3; o esos tres tramos al revés.
   Son 8 * C(c-5, 2) * (c-5)! casos.
Parte 2. Lema de tres pasos con dos parejas. Sea C0 una disposición de W_{c-3} con alguna continuación C
   que a su vez tiene continuación en W_{c-1} (C «viva»). C0 falla en tres pasos si todas sus continuaciones
   vivas son fallas de dos pasos. Solo puede pasar en las ternas de palabras con fallas de dos pasos.
   El control recorre, para cada una, todo emparejamiento compatible de W_{c-3} y toda disposición C0.
   Con c >= 10 recorre solo las ternas de palabras que no son de F, salvo que el quinto argumento sea «todas».
   En las ternas de palabras de F, cuyas fallas son las de F, vale la reducción a mano de la nota.
Parte 3. Cada falla de fuera de F es una falla de dos pasos: C es viva y ninguna continuación B de C
   tiene continuación E. Es una segunda comprobación, con otro programa, de las fallas nuevas de c = 10.

Usa las transiciones de control_dominancia_un_lado.py, con la pila de un lado.
"""
import collections
import itertools
import math
import sys
import time

import control_dominancia_un_lado as un_lado


def emparejamientos(letras):
    letras = list(letras)
    if not letras:
        yield ()
        return
    x, resto = letras[0], letras[1:]
    for m in emparejamientos(resto):
        yield m
    for i, y in enumerate(resto):
        for m in emparejamientos(resto[:i] + resto[i + 1:]):
            yield ((x, y),) + m


def bloques(letras, pares):
    usadas = set()
    res = []
    for p in pares:
        res.append(tuple(sorted(p, reverse=True)))
        usadas.update(p)
    return res + [(x,) for x in letras if x not in usadas]


def compatibles(ternas):
    return all(len(set(a) & set(b)) <= 1 for a, b in itertools.combinations(ternas, 2))


def lee_emp(texto):
    return tuple(sorted(tuple(sorted(int(ch) for ch in (p.split(",") if "," in p else p))) for p in texto.split()))


def mascaras(cadena):
    return tuple(sum(1 << x for x in p) for p in cadena)


def familia(c):
    """La familia F, con cada C como tupla de máscaras de prefijos."""
    res = set()
    medio = list(range(2, c - 3))
    for m2 in (((0, c - 3), (1, c - 2)), ((0, c - 2), (1, c - 3))):
        for ab in itertools.combinations(medio, 2):
            m3 = tuple(sorted([(0, 1), ab]))
            for x in itertools.permutations((0, 1)):
                for y in itertools.permutations(medio):
                    for orden in (x + y + (c - 3,), (c - 3,) + y + x):
                        cadena = un_lado.prefijos([(l,) for l in orden])
                        res.add(((), tuple(sorted(m2)), m3, mascaras(cadena)))
    return res


# Valores esperados por c: (fallas en total, fallas de la familia F, fallas fuera de F, ternas de palabras fuera de F).
ESPERADO = {7: (16, 16, 0, 0), 8: (144, 144, 0, 0), 9: (1152, 1152, 0, 0), 10: (9744, 9600, 144, 2)}


def parte_2_grupo(tarea):
    """Lema de tres pasos en una terna de palabras. Devuelve (casos, fallas, líneas)."""
    c, m1, m2, m3, malas = tarea
    g = c - 1
    t1 = [(a, b, g - 1) for a, b in m1]
    t2 = [(a, b, g) for a, b in m2]
    t3 = [(a, b, g + 1) for a, b in m3]
    b1 = bloques(range(g - 1), m1)
    b2 = bloques(range(g), m2)
    viva = {}
    casos = fallas3 = 0
    lineas = []
    for m0 in emparejamientos(range(g - 2)):
        t0_ = [(a, b, g - 2) for a, b in m0]
        if not compatibles(t0_ + t1 + t2 + t3):
            continue
        b0 = bloques(range(g - 2), m0)
        for perm in itertools.permutations(b0):
            c0 = tuple(un_lado.prefijos(perm))
            vivas = []
            for cc in un_lado.extensiones(c0, b1, g - 2, "uno"):
                if cc not in viva:
                    viva[cc] = any(True for _ in un_lado.extensiones(cc, b2, g - 1, "uno"))
                if viva[cc]:
                    vivas.append(mascaras(cc))
            if not vivas:
                continue
            casos += 1
            if all(v in malas for v in vivas):
                fallas3 += 1
                lineas.append("   FALLA de tres pasos: m0=%s m1=%s m2=%s m3=%s C0=%s" % (m0, m1, m2, m3, perm))
    return casos, fallas3, lineas


def parte_3_falla(tarea):
    """¿Es una falla de dos pasos? Devuelve (continuaciones B miradas, True si C es viva y ninguna B continúa)."""
    c, m2, m3, cadena = tarea
    g = c - 1
    viejos = tuple(tuple(x for x in range(g, -1, -1) if p >> x & 1) for p in cadena)
    b2 = bloques(range(g), m2)
    b3 = bloques(range(g + 1), m3)
    n = 0
    for bb in un_lado.extensiones(viejos, b2, g - 1, "uno"):
        n += 1
        if any(True for _ in un_lado.extensiones(bb, b3, g, "uno")):
            return n, False
    return n, n > 0


def main():
    t0 = time.time()
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    tope_2 = int(sys.argv[3]) if len(sys.argv) > 3 else 99
    procesos = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    todas = len(sys.argv) > 5 and sys.argv[5] == "todas"
    por_c = collections.defaultdict(set)
    lineas = [l for archivo in sys.argv[1].split(",") for l in open(archivo)]
    for linea in lineas:
        if linea.startswith("FALLA "):
            linea = linea[6:]
        if not linea.startswith("c=") or "m1:" not in linea:
            continue
        partes = linea.split("|")
        c = int(partes[0].split()[0][2:])
        m1 = lee_emp(partes[0].split("m1:")[1])
        m2 = lee_emp(partes[1].split("m2:")[1])
        m3 = lee_emp(partes[2].split("m3:")[1])
        cadena = tuple(int(x, 16) for x in partes[3].split(":")[1].split())
        por_c[c].add((m1, m2, m3, cadena))
    print("Control de la forma de las fallas de dos pasos y del lema de tres pasos. Ningún humano revisó este archivo.")
    fallas_control = 0
    for c in sorted(por_c):
        if c > tope:
            continue
        lista = por_c[c]
        f = familia(c)
        formula = 8 * math.comb(c - 5, 2) * math.factorial(c - 5)
        fuera = lista - f
        ternas_fuera = sorted({(m1, m2, m3) for m1, m2, m3, _ in fuera})
        ternas_f = {(m1, m2, m3) for m1, m2, m3, _ in f}
        visto = (len(lista), len(lista & f), len(fuera), len(ternas_fuera))
        bien = f <= lista and len(f) == formula and visto == ESPERADO.get(c)
        print("Parte 1. c = %d: %d fallas en el archivo; la familia F tiene %d (la fórmula da %d) y está contenida: %s; "
              "fallas fuera de F: %d, en %d ternas de palabras; coincide con lo esperado: %s."
              % (c, len(lista), len(f), formula, f <= lista, len(fuera), len(ternas_fuera), bien))
        for m1, m2, m3 in ternas_fuera:
            n = sum(1 for a, b, d, _ in fuera if (a, b, d) == (m1, m2, m3))
            print("   fuera de F: %d fallas con W_%d %s, W_%d %s, W_%d %s%s"
                  % (n, c - 2, m1 or "sin parejas", c - 1, m2, c, m3,
                     " (terna de palabras de F)" if (m1, m2, m3) in ternas_f else ""))
        fallas_control += not bien
        if fuera:
            salidas = [parte_3_falla((c, m2, m3, cadena)) for m1, m2, m3, cadena in sorted(fuera)]
            confirmadas = sum(1 for n, es in salidas if es)
            print("Parte 3. c = %d: %d fallas de fuera de F; confirmadas con las funciones del control del puente: %d; "
                  "continuaciones B miradas: %d." % (c, len(fuera), confirmadas, sum(n for n, es in salidas)))
            fallas_control += confirmadas != len(fuera)
        if c > tope_2:
            continue
        grupos = collections.defaultdict(set)
        for m1, m2, m3, cadena in lista:
            grupos[(m1, m2, m3)].add(cadena)
        solo_fuera = c >= 10 and not todas
        tareas = [(c, m1, m2, m3, malas) for (m1, m2, m3), malas in sorted(grupos.items())
                  if not solo_fuera or (m1, m2, m3) not in ternas_f]
        if solo_fuera and any((m1, m2, m3) in ternas_f for m1, m2, m3, _ in fuera):
            print("   OJO: hay fallas de fuera de F en una terna de palabras de F. La reducción a mano no la cubre.")
            fallas_control += 1
        if procesos > 1:
            import multiprocessing
            with multiprocessing.Pool(procesos) as pool:
                salidas = pool.map(parte_2_grupo, tareas, chunksize=1)
        else:
            salidas = [parte_2_grupo(x) for x in tareas]
        casos = sum(s[0] for s in salidas)
        fallas3 = sum(s[1] for s in salidas)
        for s in salidas:
            for linea in s[2]:
                print(linea)
        casos_fuera = sum(s[0] for s, x in zip(salidas, tareas) if (x[1], x[2], x[3]) not in ternas_f)
        print("Parte 2. c = %d: %d ternas de palabras con fallas de dos pasos, %d recorridas%s; %d casos (emparejamiento de W_%d, "
              "C0 con continuación viva), %d de ellos en ternas de palabras de fuera de F; fallas de tres pasos: %d."
              % (c, len(grupos), len(tareas), " (solo las de fuera de F)" if solo_fuera else "", casos, c - 3, casos_fuera, fallas3))
        fallas_control += fallas3
    print("Fallas: %d." % fallas_control)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
