"""Reintenta, con varias semillas, las palabras que quedaron indecisas en los registros.

Lee las lineas que empiezan con "?" o "INDECISO" en los registros dados.
Cada linea trae: rectas grandes, pesos y palabra.
"""
import ast
import re
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar

def reinicios(m, big, w, semillas=range(1, 13), tiempo=25, limite=3000000):
    for s in semillas:
        est, nod, T = correr(m, big, w, limite=limite, semilla=s, tiempo=tiempo)
        if est == "si":
            assert verificar(m, big, w, T)
            return "si", s, nod
        if est == "no":
            return "no", s, nod
    return "?", None, -1

if __name__ == "__main__":
    tot = res = 0
    for nombre in sys.argv[1:]:
        for linea in open(nombre):
            if not (linea.startswith("?") or linea.startswith("INDECISO") or linea.startswith("no ")):
                continue
            partes = re.findall(r"(\(.*?\)\)|\(\)|\[.*?\])", linea)
            try:
                big = list(ast.literal_eval(partes[0]))
                a = ast.literal_eval(partes[1])
                w = ast.literal_eval(partes[2])
            except Exception:
                print("no pude leer:", linea.strip()[:80])
                continue
            m = len(a)
            tot += 1
            t0 = time.time()
            est, s, nod = reinicios(m, big, w)
            if est == "si":
                res += 1
            print(nombre, "pesos", a, "->", est, "semilla", s, "nodos", nod, "seg", round(time.time() - t0, 1), flush=True)
    print("indecisas", tot, "resueltas", res, flush=True)
