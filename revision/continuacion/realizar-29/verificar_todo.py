"""Tarea 1: verifica todos los arreglos guardados en avances-2026-11-29/realizar/*.jsonl."""
import ast
import glob
import itertools
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import BASE, check_cert, hvec, FANO, AG23, CQ

RDIR = os.path.join(BASE, "avances-2026-11-29", "realizar")


def targets(nombre):
    """Lista de h posibles para el objetivo nombrado (varias si el orden de pesos es ambiguo)."""
    m = re.search(r"cat(\d+)_\d+ (\[.*?\])(?: w=(\[.*?\]))?$", nombre)
    if m:
        k = int(m.group(1))
        big = ast.literal_eval(m.group(2))
        w = ast.literal_eval(m.group(3)) if m.group(3) else [1] * k
        return [hvec(k, big, w)]
    if nombre.startswith("Fano") or nombre.startswith("no-Fano"):
        L = FANO if nombre.startswith("Fano") else FANO[:-1]
        w = {"w=1": [1] * 7, "w=(2,1^6)": [2] + [1] * 6, "w=(2,2,1^5)": [2, 2] + [1] * 5}[nombre.split()[-1]]
        return [hvec(7, L, list(p)) for p in set(itertools.permutations(w))]
    if nombre.startswith("AG(2,3)"):
        return [hvec(9, AG23, [1] * 9)]
    if nombre.startswith("cuadrilatero"):
        w = [1] * 6 if nombre.endswith("w=1") else ast.literal_eval(nombre.split("w=")[1])
        return [hvec(6, CQ, list(p)) for p in set(itertools.permutations(w))]
    m = re.match(r"U3(\d)$", nombre)
    if m:
        return [hvec(int(m.group(1)), [], [1] * int(m.group(1)))]
    if nombre == "U35 pesos 2,1,1,1,1":
        return [hvec(5, [], [2, 1, 1, 1, 1])]
    m = re.match(r"recta(\d)\+(\d)$", nombre)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return [hvec(a + b, [tuple(range(a))], [1] * (a + b))]
    return None


def main():
    res = {"total": 0, "ok": 0, "fallan": [], "sin_arreglo": 0, "h_json_distinto": [], "sin_parse": []}
    hs_realizados = {}
    for f in sorted(glob.glob(os.path.join(RDIR, "*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            if r.get("mejor_dist", 0) != 0 or not r.get("arreglo"):
                res["sin_arreglo"] += 1
                continue
            res["total"] += 1
            arr = [tuple(x) for x in r["arreglo"]]
            ok, info = check_cert(arr, r["h"])
            T = targets(r["nombre"])
            if T is None:
                res["sin_parse"].append(r["nombre"])
            elif list(r["h"]) not in T:
                res["h_json_distinto"].append((os.path.basename(f), r["nombre"], r["h"], T[:2]))
            if ok:
                res["ok"] += 1
                n = sum(a for _, _, a in arr)
                hs_realizados.setdefault(n, set()).add(tuple(info["h"]))
            else:
                res["fallan"].append((os.path.basename(f), r["nombre"], info))
    print("arreglos con hallazgo:", res["total"], "verificados ok:", res["ok"])
    print("registros sin arreglo (mejor_dist>0):", res["sin_arreglo"])
    print("fallan:", len(res["fallan"]))
    for x in res["fallan"][:20]:
        print("  ", x)
    print("h del json distinto del h recalculado del objetivo:", len(res["h_json_distinto"]))
    for x in res["h_json_distinto"][:20]:
        print("  ", x)
    print("nombres sin interpretar:", res["sin_parse"])
    out = {str(n): sorted(list(v)) for n, v in hs_realizados.items()}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hs_realizados.json"), "w"))
    print({n: len(v) for n, v in sorted(hs_realizados.items())})


if __name__ == "__main__":
    main()
