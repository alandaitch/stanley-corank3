"""Pila explícita para la configuración 175. Ningún humano revisó este texto."""
import gzip
import json
from pathlib import Path
import sys

ORIGEN = Path(__file__).resolve().parents[2] / "avances-2026-12-05" / "un-eje"


def pila():
    # El dígito i denota r_i. La clase de L va al final cuando existe.
    rayos = ("04 1 2 3", "0 14 2 3", "0 1 24 3", "0 1 2 34",
             "01 23 4", "02 13 4", "12 03 4")
    pivotes = ["u" + i for i in "3456012"]
    filas = []
    for i, fila in enumerate(rayos):
        clases = [frozenset("r" + j for j in par) for par in fila.split()]
        if i + 1 < len(pivotes):
            clases.append(frozenset(pivotes[i + 1:]))
        filas.append(clases)
    final = ["r" + i for i in "12304"]
    for i in range(3):
        filas.append([frozenset([r]) for r in final[i + 1:]])
    return pivotes + final[:3], filas


def hipotesis(a):
    x = [a["r" + str(i)] for i in range(5)]
    y = [a["u" + str(i)] for i in range(7)]
    return [x[0] >= x[1], x[1] >= x[2], x[2] >= x[3],
            y[1] >= x[1] - x[2], y[2] >= x[0] - x[1],
            *(y[i] >= x[4] for i in (0, 4, 5, 6))]


def comprobar():
    import signal
    import z3
    signal.alarm(30)
    sys.path.insert(0, str(ORIGEN))
    import verificar as control
    import uneje_lib as U

    g, pos, _ = U.geo(175)
    geo = control.Geo(5, pos, 0)
    etapas = list(zip(*pila()))
    assert control.check_stack_classes(geo, etapas) == (True, "")
    v = {p: z3.Real(p) for p in g.points}
    s = z3.SolverFor("QF_LRA")
    s.set(timeout=10000)
    s.add(*(z > 0 for z in v.values()), *hipotesis(v))
    s.add(z3.Not(control.region(pila(), v)))
    estado = s.check()
    print("Violación del Lema 4 bajo las hipótesis:", estado)
    assert estado == z3.unsat
    with gzip.open(ORIGEN / "largo" / "c175_01243.json.gz") as f:
        lote = json.load(f)["construcciones"]
    puntos = [c["muestra"] for c in lote if c["familia"] == "P1"]
    for a in puntos:
        assert all(hipotesis(a))
        assert control.check_1axis(geo, a, etapas) == (True, "")
    print("Muestras P1 del parcial que pasan la prueba:", len(puntos), "de", len(puntos))
    for t in range(1, 5):
        a = dict(zip(g.R, [4, 3, 2, 1, t]))
        a.update(dict(zip(g.L, [t, 1, 1, 1, t, t, t])))
        assert all(hipotesis(a))
        assert control.full_check_1axis(geo, a, etapas) == (True, "")
    print("Ideales completos en la frontera: 4 de 4")


if __name__ == "__main__":
    comprobar()
