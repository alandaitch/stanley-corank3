#!/usr/bin/env python3
"""Control de la Proposición 5 de DOMINANCIA_DE_UN_LADO.md, §6. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Proposición 5: caso de la Pregunta G1 en que z es el punto siguiente a b, el punto a va antes
y la palabra de b no tiene parejas. Es el espejo de la Proposición 4.

Recorre todos los sistemas rotulados de 5 a 8 puntos con un punto z de grado 1.
En cada orden por peso con último punto libre que cumple la hipótesis, toma una pila del sistema sin z,
arma la pila como dice la prueba y revisa cada palabra y cada transición.
Usa la pila de un lado y la de dominancia.

Uso: python3 -B control_prop_cinco.py [procesos]
"""
import random
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado
from control_hilos import revisa, servidores, sigue_hilo
from control_punto_aislado import bloques_de, sube, una_pila

ESPERADO = {5: 90, 6: 900, 7: 13930, 8: 390744}


def tarea(args):
    n, rectas = args
    casos = fallas = 0
    rng = random.Random(len(rectas) * 1000 + n)
    for z in range(n):
        suyas = [t for t in rectas if z in t]
        if len(suyas) != 1:
            continue
        sin_z = sorted(tuple(x if x < z else x - 1 for x in t) for t in rectas if z not in t)
        for modo in ("uno", "dos"):
            for f in range(n - 1):
                orden = un_lado.con_ultimo(n - 1, f)
                o2 = [sube(x, z) for x in orden]
                j = sum(1 for x in o2[:n - 2] if x < z)     # lugar de z en el orden por peso
                if j < 2 or j > n - 2:
                    continue
                o3 = o2[:j] + [z] + o2[j:]
                b = o3[j - 1]
                if b not in suyas[0]:
                    continue
                a = [x for x in suyas[0] if x not in (z, b)][0]
                if o3.index(a) > j - 1:
                    continue
                if any(len(bloque) > 1 for bloque in un_lado.bloques(o3, rectas, j - 1)):
                    continue                                # la palabra de b tiene parejas
                pila = una_pila(orden, sin_z, modo)
                if pila is None:
                    continue
                p2 = [None] + [tuple(tuple(sorted((sube(x, z) for x in p), reverse=True)) for p in d) for d in pila]
                nueva = [p2[i] for i in range(1, j)]        # centros anteriores a z, con b
                bl = [tuple(sorted((a, b), reverse=True)) if blq == (a,) else blq for blq in bloques_de(p2[j - 1])]
                nueva.append(tuple(un_lado.prefijos(bl)))   # disposición de z: la pareja [a b] en el lugar de a
                con_a = [p for p in p2[j - 1] if a in p][0]
                q = rng.choice(servidores(con_a, p2[j], b, modo))
                sigue_hilo(o2, p2, j, q, z, modo, rng, nueva)
                casos += 1
                if not revisa(o3, rectas, nueva, modo):
                    fallas += 1
    return casos, fallas


if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    t0 = time.time()
    print("Control de la Proposición 5. Ningún humano revisó este archivo.")
    cuenta = {}
    bien = True
    with Pool(procesos) as pool:
        for n in (5, 6, 7, 8):
            sistemas = [list(s) for s in un_lado.todos_los_sistemas(n)]
            casos = fallas = 0
            for c, f in pool.imap_unordered(tarea, [(n, s) for s in sistemas], chunksize=64):
                casos += c
                fallas += f
            cuenta[n] = casos
            print(f"Sistemas de {n} puntos. Casos con la hipótesis: {casos}. Con alguna palabra o transición mala: {fallas}.", flush=True)
            bien = bien and fallas == 0 and casos > 0
    bien = bien and cuenta == ESPERADO
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
