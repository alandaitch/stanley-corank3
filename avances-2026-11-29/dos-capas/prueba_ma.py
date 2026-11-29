# Prueba las reglas de `MA` (D′ bicolor y pisos finos de arena) en los perfiles donde falla el Algoritmo V.
# Lee los perfiles de exp_v_0_3391_neg.log. Usa sólo métodos de perfil (sin geometría).
# Verifica cada pila contra h. Escribe prueba_ma.log.
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(AQUI))
MA = os.path.join(BASE, "avances-2026-11-28", "m-arriba")
for d in ("pesos-uno-y-dos", "dprima-grueso", "m-arriba"):
    sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", d))
sys.path.insert(0, BASE)
os.chdir(MA)
from nucleo import check_ideal, stack_ideal, target_from_hist
from control_final import resolver
from marriba import sigma

def cola_fina(pisos):
    # Cuenta los pisos finos de abajo y los pisos finos en total.
    taus = [t for t, _ in pisos]
    abajo = 0
    while abajo < len(taus) and taus[abajo] == 1: abajo += 1
    return abajo, taus.count(1)

if __name__ == "__main__":
    P = [json.loads(l) for l in open(os.path.join(AQUI, "exp_v_0_3391_neg.log")) if l.startswith('{"n"')]
    out = open(os.path.join(AQUI, "prueba_ma.log"), "w")
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        metodo, pisos = resolver(n, K, sec, None)
        r = {"n": n, "K": K, "sec": sec, "H": n - K, "sigma": sigma(n, K, sec), "metodo": metodo}
        if pisos is not None:
            ok = check_ideal(stack_ideal(pisos), target_from_hist(n, list(sec) + [K]))[0]
            ab, tot = cola_fina(pisos)
            r.update(ok=bool(ok), taus=[t for t, _ in pisos], finos_abajo=ab, finos=tot,
                     pisos_finos=[c for t, c in pisos if t == 1])
        print(json.dumps(r)); print(json.dumps(r), file=out)
