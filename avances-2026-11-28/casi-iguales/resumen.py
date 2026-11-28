"""Arma las tablas de RESULTADO.md desde los registros."""
import json
import os
import sys

from geometrias import AQUI, EST
sys.path.insert(0, EST)
from geom import Geo  # noqa: E402


def maximo(m, R, modo):
    """Holgura maxima posible: pares (L, centro fuera de L) en modo L, m en modo A.

    Con m >= 20 la holgura del modo L cuenta rectas (colinas.holgura_azar).
    """
    if modo == "A":
        return m
    g = Geo(m, R, [1] * m)
    if m >= 20:
        return len(set(g.lmask))
    return sum(m - bin(L).count("1") for L in set(g.lmask))

REG = os.path.join(AQUI, "registros")
ORDEN = ["cat7", "cat8", "cat9", "cat10", "ag23", "pg23", "ag24", "s2425", "pg24"]


def main():
    print("| Blanco | Geometrias | Modo | Instancias | Con pila | Sin pila (completa) | Sin decidir | Halladas sin completitud |")
    print("|---|---:|---|---:|---:|---:|---:|---:|")
    for b in ORDEN:
        p = os.path.join(REG, "casi_%s_1.json" % b)
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        for modo in ("L", "A"):
            tot = {"instancias": 0, "si": 0, "no": 0, "limite": 0}
            for k, r in d["resumen"].items():
                if k.startswith(modo + "/"):
                    for c in tot:
                        tot[c] += r[c]
            print("| %s | %d | %s | %d | %d | %d | %d | |" % (b, d["geometrias"], modo,
                  tot["instancias"], tot["si"], tot["no"], tot["limite"]))
        print("|  |  | (U) | chequeadas %d, validas %d, invalidas %d |" % (
            d["genericos"]["si"] + d["genericos"]["no"], d["genericos"]["si"], d["genericos"]["no"]))
    print()
    print("| Blanco | Modo | Arranques | Evaluaciones | Holgura minima | Fraccion minima del maximo | Arranques en el maximo | Ceros | Sin decidir |")
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for modo in ("L", "A"):
        for b in ORDEN:
            p = os.path.join(REG, "colinas_%s_%s_1.json" % (b, modo))
            if not os.path.exists(p):
                continue
            d = json.load(open(p))
            fr = [x["holgura"] / maximo(x["m"], x["R"], modo) for x in d["minimos"]]
            print("| %s | %s | %d | %d | %s | %.2f | %d | %d | %d |" % (b, modo, d["geometrias"],
                  d["evaluaciones"], d["holgura_minima"], min(fr) if fr else -1,
                  sum(f == 1 for f in fr), len(d["ceros"]), d["sin_decidir"]))


if __name__ == "__main__":
    main()
