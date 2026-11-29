# Corre el Algoritmo V con otra recta terminal en los perfiles donde falla con la recta de masa máxima.
# Verifica cada pila contra h. Escribe prueba_terminal.log.
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
from base import *
from alg_v import resolver_v
from nucleo import target_from_hist

if __name__ == "__main__":
    P = [json.loads(l) for l in open(os.path.join(AQUI, "exp_v_0_3391_neg.log")) if l.startswith('{"n"')]
    out = open(os.path.join(AQUI, "prueba_terminal.log"), "w")
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        h = target_from_hist(n, list(sec) + [K])
        r = {"n": n, "K": K, "sec": sec, "terminales": []}
        for K2 in sorted(set(sec), reverse=True):
            sec2 = list(sec); sec2.remove(K2); sec2.append(K); sec2.sort(reverse=True)
            try: pisos, info = resolver_v(n, K2, sec2)
            except Exception as e: pisos, info = None, [repr(e)[:80]]
            if pisos is None:
                r["terminales"].append({"K2": K2, "res": "falla", "info": info}); continue
            ok = check_ideal(stack_ideal(pisos), h)[0]
            r["terminales"].append({"K2": K2, "res": "ok" if ok else "MAL", "f": info[0], "recorte": list(info[1]),
                                    "taus": [t for t, _ in pisos], "finos": [c for t, c in pisos if t == 1]})
        print(json.dumps(r)); print(json.dumps(r), file=out)
