"""Existencia de alguna pila de lider (primer centro libre) en geometrias grandes.

Usa el buscador rapido con limite de nodos y reinicios. Verifica cada pila con un chequeo independiente.
Uso: python3 exp_lider_libre.py familia pruebas semilla
Familias: sts13, sts15, sts19, sts21, sub (restricciones de STS de 9 a 18 puntos), azar (8 a 20 puntos).
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, azar_triples, pesos, rango3, restringir, sts13, sts15, verificar_pila
from exp_lider_grande import pila_de_sigma
from lider import Lider
from lider_rapido import buscar_reinicios
from nucleo import ciclico, sts19


def sts21():
    return ciclico(21, ([0, 1, 3], [0, 4, 12], [0, 5, 11], [0, 7, 14]))


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    t0 = time.time()
    cnt = {"si": 0, "limite": 0, "no_parcial": 0}
    por_modo = {}
    malos = []
    for i in range(pruebas):
        if familia in ("sts13", "sts15", "sts19", "sts21"):
            m, R = {"sts13": sts13, "sts15": sts15, "sts19": sts19, "sts21": sts21}[familia]()
        elif familia == "sub":
            while True:
                m0, R0 = rng.choice([sts13(), sts15(), sts19()])
                k = rng.randint(9, m0 - 1)
                m, R = restringir(m0, R0, rng.sample(range(m0), k))
                if rango3(m, R):
                    break
        else:
            while True:
                m = rng.randint(8, 20)
                m, R = azar_triples(m, rng, densidad=rng.choice([0.3, 0.6, 1.0]))
                if rango3(m, R):
                    break
        modo = rng.choice(MODOS)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        e, s = buscar_reinicios(L, primero=None, limite=40000, reinicios=25, semilla=rng.random())
        cnt[e] += 1
        d = por_modo.setdefault(modo, {"si": 0, "limite": 0, "no_parcial": 0})
        d[e] += 1
        if e == "si":
            r = verificar_pila(m, R, a, pila_de_sigma(L, s), modo="A")
            assert r == "ok", (r, m, R, a, s)
        elif len(malos) < 10:
            malos.append({"m": m, "rectas": R, "a": a, "modo": modo, "estado": e})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "por_modo": por_modo,
           "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "lider_libre_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k not in ("malos", "por_modo")})
    for x in malos[:3]:
        print("malo", x)


if __name__ == "__main__":
    main()
