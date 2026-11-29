# Busqueda literal: arreglo con Hilb = h(Fano, a), rectas libres.
# Usa busqueda.py y nucleo.py de ../realizar (sin cambios).
# Uso: python3 literal.py SEGUNDOS SEMILLA a0 a1 ... a6
import os, sys, random, time, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "realizar"))
sys.path.insert(0, AQUI)
from busqueda import local
from nucleo import hilbert
from cono import h_fano

seg = float(sys.argv[1]); sem = int(sys.argv[2])
a = [int(x) for x in sys.argv[3:10]]
h = h_fano(a)
n = sum(a)
rng = random.Random(sem)
t0 = time.time()
arr, ev, mejor = local(h, n, rng, t0 + seg, B=max(6, n // 2))
res = {"a": a, "n": n, "h": h, "evaluados": ev, "mejor_dist": 0 if arr else mejor,
       "arreglo": arr, "segundos": round(time.time() - t0, 1)}
if arr:
    hil, _, _ = hilbert(arr)
    res["control"] = (list(hil) == list(h)) or str(hil)
print(json.dumps(res), flush=True)
