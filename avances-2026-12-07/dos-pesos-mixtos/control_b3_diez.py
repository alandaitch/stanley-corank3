#!/usr/bin/env python3
"""Control de B3_DIEZ_PUNTOS.md. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_b3_diez.py ordenes procesos [residuo]

ordenes: b3_nueve_ordenes.txt o b3_diez_ordenes.txt. Cada línea trae un orden de inserción,
una barra y las ternas de un sistema rotulado. El orden va del primer punto insertado al último.
Las ternas van en hexadecimal. El rótulo es el rango de peso.
residuo: optativo. Es el archivo que escribe control_listas_malos. El control compara los dos
conjuntos de sistemas.

Para cada línea usa la búsqueda de control_dominancia_un_lado.py, con la dominancia de dos lados
de PEGADOS_Y_DOMINANCIA, §6. Comprueba cuatro cosas:
1. el orden dado es el orden por peso con un solo punto movido;
2. el orden dado admite pila de dominancia;
3. el orden por peso puro no admite pila de dominancia;
4. ningún orden por peso con un último punto admite pila de dominancia.

Antes comprueba el ejemplo del §5 de la nota: un punto de grado 1 cuya quita arregla el orden puro.
"""
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado


def lee_linea(linea):
    izq, der = linea.split("|")
    orden = [int(ch, 16) for ch in izq.strip()]
    rectas = tuple(sorted(tuple(sorted(int(ch, 16) for ch in t)) for t in der.split()))
    return orden, rectas


def un_punto_movido(orden):
    """¿Al quitar algún punto queda el orden creciente?"""
    for p in orden:
        resto = [x for x in orden if x != p]
        if resto == sorted(resto):
            return True
    return False


def es_sistema(rectas, n):
    pares = set()
    for t in rectas:
        if len(set(t)) != 3 or min(t) < 0 or max(t) >= n:
            return False
        for a, b in ((t[0], t[1]), (t[0], t[2]), (t[1], t[2])):
            if (a, b) in pares:
                return False
            pares.add((a, b))
    return True


def tarea(linea):
    orden, rectas = lee_linea(linea)
    n = len(orden)
    bien = sorted(orden) == list(range(n)) and es_sistema(rectas, n)
    movido = un_punto_movido(orden)
    con_pila = un_lado.admite(orden, rectas, "dos")
    puro = un_lado.admite(list(range(n)), rectas, "dos")
    ultimos = [f for f in range(n - 1) if un_lado.admite(un_lado.con_ultimo(n, f), rectas, "dos")]
    return bien, movido, con_pila, puro, len(ultimos), rectas


def ejemplo_g1():
    """S tiene 9 puntos. El punto 4 está en una sola terna. Devuelve tres respuestas."""
    s = ((0, 1, 7), (0, 3, 6), (0, 5, 8), (1, 6, 8), (2, 4, 8), (3, 7, 8), (5, 6, 7))
    sin4 = tuple(tuple(x - (x > 4) for x in t) for t in s if 4 not in t)
    return (un_lado.admite(list(range(9)), s, "dos"), un_lado.admite(list(range(8)), sin4, "dos"),
            un_lado.admite(list(range(9)), s, "uno"))


def main():
    a, b, c = ejemplo_g1()
    print("Ejemplo de G1 con dominancia. Orden puro de S: %s. Orden puro de S sin el punto 4: %s. Orden puro de S, de un lado: %s."
          % tuple("con pila" if x else "sin pila" for x in (a, b, c)))
    assert (a, b, c) == (False, True, True)
    archivo = sys.argv[1]
    procesos = int(sys.argv[2])
    lineas = [l for l in open(archivo) if "|" in l]
    t0 = time.time()
    with Pool(procesos) as p:
        res = p.map(tarea, lineas, chunksize=4)
    print("Control de B3_DIEZ_PUNTOS.md. Ningún humano revisó este archivo.")
    print("Archivo: %s. Líneas: %d. Sistemas distintos: %d." % (archivo, len(res), len(set(r[5] for r in res))))
    print("Líneas bien formadas: %d." % sum(1 for r in res if r[0]))
    print("El orden dado es el orden por peso con un punto movido: %d." % sum(1 for r in res if r[1]))
    print("El orden dado admite pila de dominancia: %d." % sum(1 for r in res if r[2]))
    print("El orden por peso puro admite pila de dominancia: %d." % sum(1 for r in res if r[3]))
    print("Algún orden con un último punto admite pila de dominancia: %d." % sum(1 for r in res if r[4] > 0))
    fallas = sum(1 for r in res if not (r[0] and r[1] and r[2]) or r[3] or r[4] > 0)
    if len(sys.argv) > 3:
        residuo = set()
        for l in open(sys.argv[3]):
            if l.split():
                residuo.add(tuple(sorted(tuple(sorted(int(ch, 16) for ch in t)) for t in l.split())))
        iguales = residuo == set(r[5] for r in res)
        print("Sistemas del residuo: %d. Coinciden con los del archivo de órdenes: %s." % (len(residuo), "sí" if iguales else "NO"))
        if not iguales:
            fallas += 1
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
