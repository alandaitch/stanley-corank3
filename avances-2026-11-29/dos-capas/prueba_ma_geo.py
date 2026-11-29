# Repite prueba_ma.py con la geometría de ejemplo de cada perfil. Así entra también la receta "haz" de `MA`.
# Verifica cada pila contra h. Escribe prueba_ma_geo.log.
import sys, os, json, pickle
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(AQUI))
MA = os.path.join(BASE, "avances-2026-11-28", "m-arriba")
for d in ("pesos-uno-y-dos", "dprima-grueso", "m-arriba"):
    sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", d))
sys.path.insert(0, BASE)
os.chdir(MA)
from nucleo import Geo, check_ideal, stack_ideal, target_from_hist
from perfiles import lineas
from control_final import resolver

if __name__ == "__main__":
    P = [json.loads(l) for l in open(os.path.join(AQUI, "exp_v_0_3391_neg.log")) if l.startswith('{"n"')]
    claves = {(o["n"], o["K"], tuple(o["sec"])) for o in P}
    cat = pickle.load(open(os.path.join(BASE, "catalog3_9.pkl"), "rb"))
    out = open(os.path.join(AQUI, "prueba_ma_geo.log"), "w")
    for o in json.load(open(os.path.join(BASE, "avances-2026-11-28", "dprima-grueso", "perfiles_9.json"))):
        n, K, sec = o["n"], o["K"], o["sec"]
        if (n, K, tuple(sec)) not in claves: continue
        m, gi, bits = o["ej"]; Ls = lineas(m, cat[m][gi])
        w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
        G = Geo(range(m), [set(x) for x in Ls], w)
        metodo, pisos = resolver(n, K, sec, G)
        r = {"n": n, "K": K, "sec": sec, "metodo": metodo}
        if pisos is not None:
            r["ok"] = bool(check_ideal(stack_ideal(pisos), target_from_hist(n, list(sec) + [K]))[0])
            r["taus"] = [t for t, _ in pisos]; r["finos"] = [c for t, c in pisos if t == 1]
        print(json.dumps(r)); print(json.dumps(r), file=out)
