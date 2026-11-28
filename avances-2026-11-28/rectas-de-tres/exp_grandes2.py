"""Experimento 12b: regla Pa en STS(25) y STS(27) con tope de tiempo.

Primero corre el buscador completo con un tope de 2 segundos.
Si no termina, corre la busqueda aleatoria con reinicios (azar_dfs.py).
"sin decidir" significa que ninguno de los dos metodos termino.
Uso: python3 exp_grandes2.py pruebas semilla
"""
import json
import os
import random
import signal
import sys
import time

from azar_dfs import buscar_azar
from bloques import orden_r1, pila_anidada, tabla_rectas
from exp_grandes import sts25, sts27
from nucleo import AQUI, MODOS, anidada, buscar_r1, pesos


class Tarde(Exception):
    pass


def alarma(*_):
    raise Tarde


signal.signal(signal.SIGALRM, alarma)


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    rng2 = random.Random(semilla + 1000)
    out = {}
    nombre = os.path.join(AQUI, "registros", "grandes2_%d.json" % semilla)
    for nom, (m, R) in (("sts25", sts25()), ("sts27", sts27())):
        otros = tabla_rectas(m, R)
        c = {"si completo": 0, "si aleatorio": 0, "no": 0, "sin decidir": 0}
        pend = []
        t0 = time.time()
        for i in range(pruebas):
            a = pesos(m, rng, rng.choice(MODOS))
            r = sorted(range(m), key=lambda x: (-a[x], x))
            p = otros[r[0]][r[1]][0]
            signal.alarm(2)
            try:
                e, pila = buscar_r1(m, R, a, limite=10**7, primero=p)
            except Tarde:
                e, pila = "tiempo", None
            finally:
                signal.alarm(0)
            if e == "si":
                assert anidada(pila, a)
                c["si completo"] += 1
            elif e == "no":
                c["no"] += 1
                pend.append({"pesos": a, "primero": p, "estado": "no"})
                print(nom, "FALLA de Pa", a, p, flush=True)
            else:
                pila, _ = buscar_azar(m, R, a, orden_r1(m, R, a, p), rng2, reinicios=300, presupuesto=4000)
                if pila is not None:
                    assert pila_anidada(a, pila)
                    c["si aleatorio"] += 1
                else:
                    c["sin decidir"] += 1
                    pend.append({"pesos": a, "primero": p, "estado": "sin decidir"})
            out[nom] = {"hechas": i + 1, "cuenta": c, "pendientes": pend, "seg": round(time.time() - t0, 1)}
            if i % 10 == 9:
                json.dump(out, open(nombre, "w"), indent=1)
        json.dump(out, open(nombre, "w"), indent=1)
        print(nom, c, "seg %.1f" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
