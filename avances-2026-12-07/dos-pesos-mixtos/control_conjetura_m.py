"""Control de la Conjetura M de DOMINANCIA_DE_UN_LADO.md, §8. Ningún humano revisó este archivo.

Conjetura M. Sea un sistema de ternas rotulado sin pila de un lado en el orden por peso puro.
Sea k el tamaño de su primer prefijo sin pila. Entonces el orden por peso con último punto f
tiene pila de un lado exactamente para f < k, salvo f = k - 1 cuando el prefijo es todo el sistema.

El control muestrea sistemas de 10 a 12 puntos. No es un recorrido completo.
Parte de los sistemas sin pila de 7 y de 9 puntos de las listas del control previo.

- ext: agrega puntos más pesados que todos, con ternas al azar.
- ins: agrega puntos en rangos al azar, con ternas al azar.
- azar: sistemas al azar, sin base.

Uso: python3 -B control_conjetura_m.py procesos casos fallas7 fallas9
Las listas se regeneran con control_dominancia_ternas.py, como en control_dominancia_un_lado.py.
"""
import itertools
import random
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado

MODO = "uno"


def primer_prefijo_malo(rectas, n):
    for k in range(3, n + 1):
        if not un_lado.admite(list(range(k)), [r for r in rectas if max(r) < k], MODO):
            return k
    return None


def agrega_ternas(rectas, n, nuevos, rng, densidad):
    """Agrega ternas al azar que pasan por algún punto nuevo. Dos ternas comparten a lo sumo un punto."""
    pares = set()
    for r in rectas:
        pares |= set(itertools.combinations(r, 2))
    candidatas = [t for t in itertools.combinations(range(n), 3) if any(x in nuevos for x in t)]
    rng.shuffle(candidatas)
    res = list(rectas)
    for t in candidatas:
        ps = set(itertools.combinations(t, 2))
        if not (ps & pares) and rng.random() < densidad:
            res.append(t)
            pares |= ps
    return sorted(res)


def extiende(base, n0, n, rng, densidad):
    return agrega_ternas(base, n, set(range(n0, n)), rng, densidad)


def inserta(base, n0, n, rng, densidad):
    lugares = sorted(rng.sample(range(n), n0))
    movida = [tuple(sorted(lugares[x] for x in r)) for r in base]
    return agrega_ternas(movida, n, set(range(n)) - set(lugares), rng, densidad)


def puro_malo(args):
    rectas, n = args
    return not un_lado.admite(list(range(n)), rectas, MODO)


def tarea(args):
    clase, rectas, n = args
    k = primer_prefijo_malo(rectas, n)
    if k is None:
        return clase, n, None, None, rectas
    buenos = un_lado.ultimos_buenos(rectas, n, MODO)
    return clase, n, k, buenos == list(range(min(k, n - 1))), rectas


def cima_llena(rectas, k):
    """En el prefijo de k puntos: el punto más pesado está en una terna con cada uno de los demás."""
    sub = [r for r in rectas if max(r) < k]
    return all(len(b) == 2 for b in un_lado.bloques(list(range(k)), sub, k - 1))


def casos_de(cantidad, semilla, malos7, malos9):
    rng = random.Random(semilla)
    for _ in range(cantidad):
        n = rng.choice([10, 11, 12])
        u = rng.random()
        densidad = rng.choice([0.3, 0.6, 0.9, 1.0])
        if u < 0.15:
            yield ("ext7", extiende(rng.choice(malos7), 7, n, rng, densidad), n)
        elif u < 0.35:
            yield ("ext9", extiende(rng.choice(malos9), 9, n, rng, densidad), n)
        elif u < 0.55:
            yield ("ins7", inserta(rng.choice(malos7), 7, n, rng, densidad), n)
        elif u < 0.9:
            yield ("ins9", inserta(rng.choice(malos9), 9, n, rng, densidad), n)
        else:
            yield ("azar", agrega_ternas([], n, set(range(n)), rng, densidad), n)


if __name__ == "__main__":
    procesos, cantidad = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    print("Control de la Conjetura M. Ningún humano revisó este archivo.")
    cuenta, minimos, fallas = {}, {}, 0
    prefijos_grandes = llenas = 0
    with Pool(procesos) as p:
        l7, l9 = un_lado.lee(sys.argv[3]), un_lado.lee(sys.argv[4])
        malos7 = [s for s, m in zip(l7, p.map(puro_malo, [(s, 7) for s in l7])) if m]
        malos9 = [s for s, m in zip(l9, p.map(puro_malo, [(s, 9) for s in l9], chunksize=100)) if m]
        print(f"Bases sin pila de un lado en el orden puro: {len(malos7)} de 7 puntos y {len(malos9)} de 9.")
        for clase, n, k, cumple, rectas in p.imap(tarea, casos_de(cantidad, 20261218, malos7, malos9), chunksize=8):
            v = cuenta.setdefault((n, k), [0, 0])
            v[0] += 1
            if k is not None:
                v[1] += cumple
                if not cumple:
                    fallas += 1
                    print(f"NO CUMPLE: clase {clase}, n = {n}, k = {k}, rectas {un_lado.texto(rectas)}")
                if k == n:
                    minimos.setdefault(n, un_lado.texto(rectas))
                if k >= 10:
                    prefijos_grandes += 1
                    llenas += cima_llena(rectas, k)
    print(f"Sistemas sorteados: {cantidad}. Puntos, tamaño k del primer prefijo sin pila -> sistemas, cumplen la Conjetura M.")
    for n, k in sorted(cuenta, key=lambda x: (x[0], x[1] or 0)):
        v = cuenta[(n, k)]
        if k is None:
            print(f"   {n} puntos, orden puro con pila: {v[0]}.")
        else:
            print(f"   {n} puntos, k = {k}: {v[0]} sistemas, cumplen {v[1]}.")
    for n in sorted(minimos):
        print(f"   Ejemplo con k = n = {n}: {minimos[n]}.")
    print(f"Primeros prefijos sin pila de 10 puntos o más: {prefijos_grandes}. Con cima llena, o sea con su punto más pesado en una terna con cada uno de los demás: {llenas}.")
    print(f"No cumplen: {fallas}.")
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("ningún sistema sorteado contradice la Conjetura M." if fallas == 0 else "HAY CONTRAEJEMPLOS."))
