"""Confirma la falla de R1 con rectas de 4 puntos por dos programas distintos.

Programa 1: pilas.py (via nucleo.buscar_r1). Programa 2: heavyfirst.py de la carpeta base.
Reduce los pesos con el programa 1 y confirma con el programa 2.
Busca una pila de clase A (orden de borrado libre) y verifica su ideal contra h.
"""
import json
import os
import sys

from nucleo import AQUI, Buscador, Geo, anidada, buscar_r1, verificar_pila

sys.path.insert(0, os.path.join(AQUI, "..", ".."))
from heavyfirst import feasible_seq, heavy_sequence  # noqa: E402

m = 10
R = [(1, 2, 8, 9), (3, 6, 7, 9), (4, 5, 7, 8)]
a = [1229, 1178, 1065, 1069, 1198, 1225, 1144, 1120, 1012, 1237]
todas = [tuple(sorted(L)) for L in Geo(m, R, a).lines]  # heavyfirst pide tambien las rectas de 2 puntos


def programa2(b):
    res = [feasible_seq(m, todas, b, heavy_sequence(m, b, f), limit=3 * 10**6) for f in range(m)]
    return "limite" if any(x is None for x in res) else ("si" if any(res) else "no")


out = {"m": m, "rectas": R, "pesos": a}
out["r1_programa1"] = buscar_r1(m, R, a, limite=3 * 10**6)[0]
print("R1 programa 1:", out["r1_programa1"], flush=True)
out["r1_programa2"] = programa2(a)
print("R1 programa 2:", out["r1_programa2"], flush=True)
rango = sorted(range(m), key=lambda x: a[x])
mejor = None
for base in range(2, 80):
    b = [0] * m
    for r, x in enumerate(rango):
        b[x] = base + r
    if buscar_r1(m, R, b, limite=3 * 10**6)[0] == "no":
        mejor = b
        break
out["pesos_reducidos"] = mejor
print("pesos reducidos:", mejor, "masa", sum(mejor) if mejor else None, flush=True)
if mejor:
    out["r1_reducidos_programa2"] = programa2(mejor)
    print("R1 programa 2 con pesos reducidos:", out["r1_reducidos_programa2"], flush=True)
    g = Geo(m, R, mejor)
    B = Buscador(g, rc="any", rg="any", rf="any", limite=3 * 10**6)
    try:
        pila = B.resolver()
        out["clase_A_reducidos"] = "si" if pila else "no"
        if pila:
            assert anidada(pila, mejor)
            out["pila_A_reducidos"] = [[j, list(c)] for j, c in pila]
            if sum(mejor) <= 400:
                out["ideal_A_reducidos"] = verificar_pila(m, R, mejor, pila)
    except TimeoutError:
        out["clase_A_reducidos"] = "limite"
    print("clase A con pesos reducidos:", out.get("clase_A_reducidos"), out.get("ideal_A_reducidos"),
          out.get("pila_A_reducidos"), flush=True)
json.dump(out, open(os.path.join(AQUI, "registros", "falla_cuatro.json"), "w"), indent=1)
