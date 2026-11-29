"""Tarea 5, segunda ronda: objetivos de Fano con pesos sobre rectas. Uso: python3 ataque2.py GRUPO SEG"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, FANO
from buscar import climb
HERE = os.path.dirname(os.path.abspath(__file__))
G1 = [("Fano w=(2,2,2,1^4) recta", [2, 2, 2, 1, 1, 1, 1])]
G2 = [("Fano w=(1,1,1,2^4) complemento de recta", [1, 1, 1, 2, 2, 2, 2]),
      ("Fano w=(2,2,2,2,1,1,1) recta+punto", [2, 2, 2, 2, 1, 1, 1]),
      ("Fano w=(3,2,2,1^4) recta", [3, 2, 2, 1, 1, 1, 1]),
      ("no-Fano w=(2,2,2,1^4) recta (2,4,5) fuera", None)]
grupo, seg = sys.argv[1], float(sys.argv[2])
f = open(os.path.join(HERE, "ataque2_%s.jsonl" % grupo), "w")
if grupo == "1":
    name, w = G1[0]
    h = hvec(7, FANO, w)
    tot = 0
    for s, G in [(11, 4), (12, 6), (13, 10), (14, 8), (15, 5), (16, 12)]:
        t0 = time.time()
        arr, ev = climb(h, sum(w), seg, seed=s, G=G)
        tot += ev
        r = {"nombre": name, "h": h, "semilla": s, "G": G, "arreglo": arr, "evaluados": ev, "segundos": round(time.time() - t0, 1)}
        print(json.dumps(r), flush=True); f.write(json.dumps(r) + "\n"); f.flush()
        if arr:
            break
else:
    for name, w in G2:
        L = FANO
        if w is None:
            L, w = FANO[:-1], [2, 2, 2, 1, 1, 1, 1]
        h = hvec(7, L, w)
        t0 = time.time()
        arr, ev = climb(h, sum(w), seg, seed=3, G=8)
        r = {"nombre": name, "h": h, "arreglo": arr, "evaluados": ev, "segundos": round(time.time() - t0, 1)}
        print(json.dumps(r), flush=True); f.write(json.dumps(r) + "\n"); f.flush()
