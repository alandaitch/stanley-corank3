"""Teorema R (baldosas) en el par de 43 puntos: busqueda de grillas por bloque, con limite de tiempo.

Uso: python3 union_baldosas_43.py SEGUNDOS
"""
import json
import signal
import sys

import baldosas as BA
import base as B


def main():
    tope = int(sys.argv[1])
    d = json.load(open("registros/triangulo_q8.json"))[0]
    m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
    rayos, ext = B.perfil_completo(m, R, p)
    for nombre, orden in (("creciente", tuple(sorted(rayos))), ("decreciente", tuple(sorted(rayos, reverse=True)))):
        signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TimeoutError()))
        signal.alarm(tope)
        try:
            res = BA.buscar_grillas(orden, list(ext))
            print("orden %s: grillas por bloque: %s" % (nombre, "hay embaldosado" if res is not None else "no hay"), flush=True)
        except TimeoutError:
            print("orden %s: sin decidir en %d s" % (nombre, tope), flush=True)
        finally:
            signal.alarm(0)


if __name__ == "__main__":
    main()
