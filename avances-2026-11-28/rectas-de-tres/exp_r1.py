"""Experimento 1: busca contraejemplos a R1 con rectas cortas.

Uso: python3 exp_r1.py familia pruebas semilla [maxrecta] [limite]
Familias: cat (catalogos de 6 a 10 puntos), sts (Fano, AG(2,3), STS 13, 15, 19),
          sub (restricciones al azar de los STS), azar (espacios al azar de 8 a 20 puntos).
Escribe un registro JSON en registros/.
"""
import json
import os
import random
import sys
import time

from nucleo import (AQUI, MODOS, ag23, anidada, azar_triples, buscar_r1, catalogo, fano,
                    pesos, rango3, restringir, sts13, sts15, sts19, verificar_pila)


def casos(familia, rng, maxrecta):
    if familia == "cat":
        todas = []
        for m in range(5, 11):
            for big in catalogo(m):
                if all(len(L) <= maxrecta for L in big) and (maxrecta == 3 or any(len(L) == maxrecta for L in big)):
                    todas.append((m, [tuple(L) for L in big]))
        while True:
            yield rng.choice(todas)
    elif familia == "sts":
        base = [fano(), ag23(), sts13(), sts15(), sts19()]
        while True:
            yield rng.choice(base)
    elif familia == "sub":
        base = [ag23(), sts13(), sts15(), sts19()]
        while True:
            m, R = rng.choice(base)
            k = rng.randint(6, m - 1)
            m2, R2 = restringir(m, R, rng.sample(range(m), k))
            if rango3(m2, R2):
                yield m2, R2
    elif familia == "azar":
        while True:
            m = rng.randint(8, 20)
            m2, R2 = azar_triples(m, rng, densidad=rng.choice([0.3, 0.6, 1.0]), maxrecta=maxrecta)
            if rango3(m2, R2):
                yield m2, R2
    else:
        raise ValueError(familia)


def main():
    familia = sys.argv[1]
    pruebas = int(sys.argv[2])
    semilla = int(sys.argv[3])
    maxrecta = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    limite = int(sys.argv[5]) if len(sys.argv) > 5 else 400000
    rng = random.Random(semilla)
    gen = casos(familia, rng, maxrecta)
    cuenta = {"si": 0, "no": 0, "limite": 0}
    por_modo = {}
    fallas, limites = [], []
    verificadas = 0
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "r1_%s_%d_%d.json" % (familia, maxrecta, semilla))
    os.makedirs(os.path.dirname(nombre), exist_ok=True)

    def guardar(i):
        json.dump({"familia": familia, "maxrecta": maxrecta, "semilla": semilla, "hechas": i,
                   "cuenta": cuenta, "por_modo": por_modo, "verificadas_contra_h": verificadas,
                   "fallas": fallas, "limites": limites[:50], "seg": round(time.time() - t0, 1)},
                  open(nombre, "w"), indent=1)

    for i in range(pruebas):
        m, R = next(gen)
        modo = rng.choice(MODOS + ["uno"] if i % 25 == 0 else MODOS)
        a = pesos(m, rng, modo)
        e, pila = buscar_r1(m, R, a, limite=limite)
        cuenta[e] += 1
        d = por_modo.setdefault(modo, {"si": 0, "no": 0, "limite": 0})
        d[e] += 1
        if e == "si":
            assert anidada(pila, a)
            if sum(a) <= 150 and verificadas < 400:
                r = verificar_pila(m, R, a, pila)
                assert r == "ok", (r, m, R, a, pila)
                verificadas += 1
        elif e == "no":
            fallas.append({"m": m, "rectas": R, "pesos": a, "modo": modo})
            print("FALLA", m, R, a, flush=True)
        else:
            limites.append({"m": m, "rectas": R, "pesos": a, "modo": modo})
        if i % 50 == 49:
            guardar(i + 1)
    guardar(pruebas)
    print(familia, maxrecta, semilla, cuenta, "verificadas", verificadas, "seg %.1f" % (time.time() - t0))


if __name__ == "__main__":
    main()
