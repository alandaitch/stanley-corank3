"""Control del certificado de gp5 175 01243. Ningún humano revisó este texto."""
from collections import Counter
import gzip
import json
from pathlib import Path
import signal
import sys

import z3

from cadena import cadena
from rayos import ORIGEN, pila

sys.path.insert(0, str(ORIGEN))
import cubrir_ir as ir
import medir
import verificar as control


def leer(ruta):
    with gzip.open(ruta, "rt") as f:
        return json.load(f)


def verificar():
    previo = leer(ORIGEN / "largo" / "c175_01243.json.gz")
    actual = leer(Path(__file__).with_name("cert_gp5_175_01243.json.gz"))
    assert (actual["tipo"], actual["ci"], actual["orden"]) == ("gp5", 175, "01243")
    assert actual["restriccion"] == "tercero" and actual["extensible"]
    assert actual["regla"] == [list(r) for r in ir.REGLA]
    cons = actual["construcciones"]
    base = [c for c in previo["construcciones"] if ir.extensible(c) and c["familia"] != "P1"]
    assert len(base) == 216 and cons[:216] == base
    g, pos, libres = ir.U.geo(175)
    geo = control.Geo(5, pos, libres)
    assert control.expandir(geo, cons[216]) == [pila()]
    assert len(cons) == 297
    for c in cons[276:]:
        assert cadena(c["muestra"]) == c

    v = {p: z3.Real(p) for p in g.points}
    x = [v["r" + i] for i in "01243"]
    s = z3.SolverFor("QF_LRA")
    s.set(timeout=120000)
    s.add(*(w > 0 for w in v.values()), *(a >= b for a, b in zip(x, x[1:])))
    s.add(z3.Or([v[p] >= x[2] for p in g.L]))
    cantidad = 0
    for c in cons:
        pilas = control.expandir(geo, c)
        assert pilas and any(control.vale(p, c["muestra"]) for p in pilas)
        for o, filas in pilas:
            ok, causa = control.check_stack_classes(geo, list(zip(o, filas)))
            assert ok, causa
            assert o[0] in g.L or sorted(o) == g.R
        cantidad += len(pilas)
        datos = medir.reconstruir(g, c)
        s.add(z3.Not(ir.formula(g, datos, v, c["muestra"])))
    print(len(cons), "construcciones", Counter(c["familia"] for c in cons), flush=True)
    print(cantidad, "pilas explícitas. Las últimas 21 construcciones se regeneraron.", flush=True)
    respuesta = s.check()
    print("Punto sin pila en la cámara restringida:", respuesta)
    if respuesta == z3.unknown:
        raise RuntimeError(s.reason_unknown())
    assert respuesta == z3.unsat


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Ejecutar sin -O.")
    signal.alarm(180)
    verificar()
