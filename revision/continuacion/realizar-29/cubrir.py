"""Tarea 2: realiza con busqueda propia los h de M_n (n=5..9) sin arreglo guardado."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buscar import climb
from lib import check_cert

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    M = json.load(open(os.path.join(HERE, "M_n.json")))
    R = json.load(open(os.path.join(HERE, "hs_realizados.json")))
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    out = open(os.path.join(HERE, "cubrir.jsonl"), "w")
    found = falt = 0
    t0 = time.time()
    for n in "56789":
        faltan = sorted(set(map(tuple, M[n])) - set(map(tuple, R.get(n, []))))
        for h in faltan:
            arr, ev = climb(list(h), int(n), budget, seed=hash(h) % 1000)
            if arr is None and len(h) > 1 and h[1] <= 3:
                # triangulo: 3 rectas en posicion general con los pesos
                pass
            ok = arr is not None and check_cert(arr, list(h))[0]
            found += ok
            falt += not ok
            out.write(json.dumps({"n": int(n), "h": list(h), "arreglo": arr, "evaluados": ev, "ok": ok}) + "\n")
            out.flush()
    print("hallados", found, "no hallados", falt, "segundos", round(time.time() - t0))


if __name__ == "__main__":
    main()
