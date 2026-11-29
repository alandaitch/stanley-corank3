"""Tarea 5: reintento de los no hallados de muestra_N.jsonl. Uso: python3 reintento.py N SEG"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buscar import climb
HERE = os.path.dirname(os.path.abspath(__file__))
n, seg = int(sys.argv[1]), float(sys.argv[2])
f = open(os.path.join(HERE, "reintento_%d.jsonl" % n), "w")
for l in open(os.path.join(HERE, "muestra_%d.jsonl" % n)):
    r = json.loads(l)
    if r["arreglo"]:
        continue
    t0 = time.time()
    arr, ev = climb(r["h"], n, seg, seed=99, G=6)
    r2 = {"h": r["h"], "w": r["w"], "big": r["big"], "arreglo": arr, "evaluados": ev, "segundos": round(time.time() - t0, 1)}
    print(json.dumps(r2)[:200], flush=True)
    f.write(json.dumps(r2) + "\n"); f.flush()
