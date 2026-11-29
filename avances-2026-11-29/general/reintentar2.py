"""Reintenta las palabras indecisas de los registros con el buscador tipado y reinicios."""
import ast
import re
import sys
import time
import geom_local  # noqa: F401
import geom
from exp23 import correr_t
from trop_run import verificar

if __name__ == "__main__":
    tot = res = 0
    vistos = set()
    for nombre in sys.argv[1:]:
        for linea in open(nombre):
            if not (linea.startswith("?") or linea.startswith("INDECISO") or linea.startswith("no ")):
                continue
            partes = re.findall(r"(\(\(.*?\)\)|\(\)|\[.*?\])", linea)
            try:
                big = list(ast.literal_eval(partes[0]))
                a = ast.literal_eval(partes[1])
                w = ast.literal_eval(partes[2])
            except Exception:
                print("no pude leer:", linea.strip()[:80])
                continue
            if tuple(w) in vistos:
                continue
            vistos.add(tuple(w))
            m = len(a)
            tot += 1
            t0 = time.time()
            est = "?"
            for modo in (2, 0):
                for s in range(1, 31):
                    e, nod, T = correr_t(m, big, w, limite=30000, semilla=s, modo=modo, tiempo=20)
                    if e == "si":
                        assert verificar(m, big, w, T)
                        est = "si (modo %d, semilla %d, nodos %d)" % (modo, s, nod)
                        break
                if est != "?":
                    break
            if est != "?":
                res += 1
            print(nombre, big, a, "->", est, "seg", round(time.time() - t0, 1), flush=True)
    print("indecisas", tot, "resueltas", res, flush=True)
