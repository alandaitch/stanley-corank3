"""Compara las palabras que trop.py dejó sin decidir con construir.py del autor (solo comparación).

Uso: python3 indecisas_autor.py <segundos totales>
"""
import json
import os
import random
import signal
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "general"))
import construir  # noqa: E402


class Corte(Exception):
    pass


def main():
    total = float(sys.argv[1])
    fin = time.time() + total
    ult = {}
    for x in open(os.path.join(AQUI, "registros", "trop_reintento.jsonl")):
        d = json.loads(x)
        ult[json.dumps(d["palabra"])] = d
    pend = [d for d in ult.values() if d["estado"] == "limite"]
    fo = open(os.path.join(AQUI, "registros", "indecisas_autor.jsonl"), "w")

    def alarma(*_):
        raise Corte
    signal.signal(signal.SIGALRM, alarma)
    for d in pend:
        resto = int(fin - time.time())
        if resto < 5:
            break
        signal.alarm(min(40, resto))
        c = construir.Constructor(d["m"], [tuple(L) for L in d["R"]], limite=20000, rng=random.Random(1))
        try:
            T = c.construir(list(d["palabra"]))
            r = "si" if T is not None else ("limite" if c.nodos > c.limite else "no")
        except Corte:
            r = "tiempo"
        signal.alarm(0)
        reg = {"caso": d["caso"], "a": d["a"], "palabra": d["palabra"], "autor": r, "nodos_autor": c.nodos}
        fo.write(json.dumps(reg) + "\n")
        fo.flush()
        print(d["caso"], d["a"], r, c.nodos, flush=True)


if __name__ == "__main__":
    main()
