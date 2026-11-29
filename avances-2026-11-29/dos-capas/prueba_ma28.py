# Reglas de `MA` (pila fina y resolver de control_final.py, sin geometría) en los 28 perfiles
# que siguen sin pila en prueba_terminal2.log. Verifica contra h. Escribe prueba_ma28.log.
import sys, os, json
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(AQUI))
MA = os.path.join(BASE, "avances-2026-11-28", "m-arriba")
for d in ("pesos-uno-y-dos", "dprima-grueso", "m-arriba"):
    sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", d))
sys.path.insert(0, BASE)
os.chdir(MA)
from nucleo import check_ideal, stack_ideal, target_from_hist
from control_final import resolver
from control_todo import pila_fina

if __name__ == "__main__":
    P = [json.loads(l) for l in open(os.path.join(AQUI, "prueba_terminal2.log")) if l.startswith('{"n"')]
    P = [o for o in P if o["otra_terminal"] is None]
    out = open(os.path.join(AQUI, "prueba_ma28.log"), "w"); C = Counter()
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]; h = target_from_hist(n, list(sec) + [K])
        metodo, pisos = None, None
        try:
            pisos = pila_fina(n, K, sec)
            if pisos is not None and check_ideal(stack_ideal(pisos), h)[0]: metodo = "fina"
        except Exception: pisos = None
        if metodo is None:
            try: metodo, pisos = resolver(n, K, sec, None)
            except Exception: metodo, pisos = None, None
            if pisos is not None and not check_ideal(stack_ideal(pisos), h)[0]: metodo = None
        C[metodo or "falla"] += 1
        print(json.dumps({"n": n, "K": K, "sec": sec, "metodo": metodo, "pisos": pisos if metodo else None}), file=out)
    print(json.dumps(C, sort_keys=True), file=out); print(json.dumps(C, sort_keys=True))
