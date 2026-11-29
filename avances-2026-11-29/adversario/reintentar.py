"""Reintenta con más plazo las palabras sin decidir de los registros trop_*.jsonl.

Uso: python3 reintentar.py <segundos por palabra> <segundos totales>
Escribe registros/trop_reintento.jsonl. Salta las palabras ya reintentadas.
"""
import glob
import json
import os
import sys
import time

from trop import Buscador, Geometria, verificar_camino

AQUI = os.path.dirname(os.path.abspath(__file__))


def main():
    seg, total = float(sys.argv[1]), float(sys.argv[2])
    fin = time.time() + total
    ruta = os.path.join(AQUI, "registros", "trop_reintento.jsonl")
    hechas = set()
    if os.path.exists(ruta):
        for x in open(ruta):
            hechas.add(json.dumps(json.loads(x)["palabra"]))
    fo = open(ruta, "a")
    for f in sorted(glob.glob(os.path.join(AQUI, "registros", "trop_*.jsonl"))):
        if "reintento" in f or "exh" in f:
            continue
        for x in open(f):
            d = json.loads(x)
            if d.get("estado") != "limite" or json.dumps(d["palabra"]) in hechas:
                continue
            if time.time() + seg > fin:
                return
            g = Geometria(d["m"], d["R"])
            B = Buscador(g, segundos=seg)
            e, cam = B.buscar(d["palabra"])
            v = verificar_camino(g, d["palabra"], cam) if cam else None
            r = {"origen": os.path.basename(f), "caso": d["caso"], "m": d["m"], "R": d["R"], "a": d["a"],
                 "palabra": d["palabra"], "estado": e, "nodos": B.nodos, "segundos": seg, "verificacion": v}
            hechas.add(json.dumps(d["palabra"]))
            fo.write(json.dumps(r) + "\n")
            fo.flush()
            print(r["caso"], r["a"], e, B.nodos, v, flush=True)
            if e == "no":
                print("SIN PILA", json.dumps(r), flush=True)


if __name__ == "__main__":
    main()
