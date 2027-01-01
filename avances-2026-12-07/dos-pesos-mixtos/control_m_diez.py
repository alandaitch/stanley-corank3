"""Control de la Proposición 3 de DOMINANCIA_DE_UN_LADO.md, §8. Ningún humano revisó este archivo.

Recorre todos los sistemas de ternas rotulados de 10 puntos que salen de agregar un punto
a un sistema de 9 puntos sin pila de un lado en el orden por peso puro.

Sea T uno de esos sistemas de 9 puntos, con primer prefijo sin pila de k puntos (k = 7 o 9).
Las ternas nuevas pasan por el punto nuevo. Entonces forman un emparejamiento de pares libres de T.

- Parte A. El punto nuevo es el más pesado. El sistema S de 10 puntos tiene el mismo primer prefijo sin pila.
  Estos S son todos los sistemas de 10 puntos con un primer prefijo sin pila de menos de 10 puntos.
  Se comprueba la Conjetura M: los últimos puntos con pila de un lado son exactamente 0, ..., k - 1.
- Parte B. El punto nuevo tiene rango f < k. Se comprueba la consecuencia 3 de la Conjetura M:
  el orden por peso puro de S admite pila de un lado.

No recorre los sistemas de 10 puntos cuyo primer prefijo sin pila es todo el sistema.

Uso: python3 -B control_m_diez.py procesos fallas9
La lista se regenera con control_dominancia_ternas.py, como en control_dominancia_un_lado.py.
"""
import itertools
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado

MODO = "uno"
N = 9


def primer_prefijo_malo(rectas, n):
    for k in range(3, n + 1):
        if not un_lado.admite(list(range(k)), [r for r in rectas if max(r) < k], MODO):
            return k
    return None


def emparejamientos(libres):
    """Todos los conjuntos de pares libres disjuntos dos a dos, incluido el vacío."""
    libres = sorted(libres)

    def rec(i, usados):
        if i == len(libres):
            yield ()
            return
        yield from rec(i + 1, usados)
        a, b = libres[i]
        if a not in usados and b not in usados:
            for m in rec(i + 1, usados | {a, b}):
                yield (libres[i],) + m

    return rec(0, frozenset())


def con_punto(rectas, f, pares):
    """Sistema de 10 puntos: el punto nuevo toma el rango f. Los rótulos desde f suben en 1."""
    sube = lambda x: x + 1 if x >= f else x
    res = [tuple(sorted(sube(x) for x in r)) for r in rectas]
    res += [tuple(sorted((sube(a), sube(b), f))) for a, b in pares]
    return sorted(res)


def tarea(rectas):
    k = primer_prefijo_malo(rectas, N)
    if k is None:
        return None
    cubiertos = set()
    for r in rectas:
        cubiertos |= set(itertools.combinations(r, 2))
    libres = [p for p in itertools.combinations(range(N), 2) if p not in cubiertos]
    a_total = a_bien = b_total = b_bien = b_cero = 0
    fallas = []
    for pares in emparejamientos(libres):
        # Parte A: punto nuevo más pesado
        s = con_punto(rectas, N, pares)
        a_total += 1
        if un_lado.ultimos_buenos(s, N + 1, MODO) == list(range(k)):
            a_bien += 1
        else:
            fallas.append(("A", un_lado.texto(s)))
        # Parte B: punto nuevo de rango f < k
        for f in range(k):
            s = con_punto(rectas, f, pares)
            b_total += 1
            b_cero += f == 0
            if un_lado.admite(list(range(N + 1)), s, MODO):
                b_bien += 1
            else:
                fallas.append(("B", f, un_lado.texto(s)))
    return k, a_total, a_bien, b_total, b_bien, b_cero, fallas


if __name__ == "__main__":
    procesos = int(sys.argv[1])
    t0 = time.time()
    print("Control de la Proposición 3. Ningún humano revisó este archivo.")
    lista = un_lado.lee(sys.argv[2])
    cuenta = {}
    todas = []
    with Pool(procesos) as p:
        for hechos, r in enumerate(p.imap_unordered(tarea, lista, chunksize=4), 1):
            if r is None:
                continue
            k, a_total, a_bien, b_total, b_bien, b_cero, fallas = r
            v = cuenta.setdefault(k, [0, 0, 0, 0, 0, 0])
            v[0] += 1
            for j, x in enumerate((a_total, a_bien, b_total, b_bien, b_cero), 1):
                v[j] += x
            todas += fallas
    print(f"Sistemas de 9 puntos en la lista: {len(lista)}. Sin pila de un lado en el orden puro: {sum(v[0] for v in cuenta.values())}.")
    for k in sorted(cuenta):
        v = cuenta[k]
        print(f"   Primer prefijo sin pila de {k} puntos: {v[0]} sistemas de 9 puntos.")
        print(f"      Parte A. Sistemas de 10 puntos con el punto nuevo más pesado: {v[1]}. Cumplen la Conjetura M: {v[2]}.")
        print(f"      Parte B. Sistemas de 10 puntos con el punto nuevo de rango menor que {k}: {v[3]}. Con pila en el orden puro: {v[4]}.")
        print(f"      De la parte B, con el punto nuevo más liviano que todos: {v[5]}.")
    a = sum(v[1] for v in cuenta.values())
    b = sum(v[3] for v in cuenta.values())
    print(f"Totales. Parte A: {a}. Parte B: {b}. Fallas: {len(todas)}.")
    for f in todas[:20]:
        print("   FALLA:", f)
    print(f"Tiempo: {time.time() - t0:.0f} s")
    bien = not todas and all(v[1] == v[2] and v[3] == v[4] for v in cuenta.values())
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "HAY FALLAS."))
