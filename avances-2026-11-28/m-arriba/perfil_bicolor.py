# D' bicolor sobre un perfil numérico (n, K, masas secundarias >= 3) con sigma = 0 y H par.
# No usa la geometría. Sirve para los dos casos del Lema sigma0 con recta terminal de masa máxima.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import check_ideal, stack_ideal, target_from_hist
from haz import anidan
from arena import pila_arena
from bicolor import sistema_bicolor, ESTRATEGIAS

def pila_perfil(n, K, sec, estrategia):
    H = n - K
    if H % 2: return None, "H impar"
    x = H // 2
    imp = [(w - 1) // 2 for w in sec if w % 2 == 1 and w >= 3]
    par = [w // 2 - 1 for w in sec if w % 2 == 0 and w >= 4]
    sis, why = sistema_bicolor(x, K, imp, par, estrategia)
    if sis is None: return None, why
    co, ce = sis
    marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    pisos, why = pila_arena(n, K, x, co + ce, marca, len(imp), len(par))
    if pisos is None: return None, why
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    return pisos, "ok"

if __name__ == "__main__":
    from perfiles import sigma
    from collections import Counter
    P = json.load(open("../dprima-grueso/perfiles_9.json"))
    solo_neg = len(sys.argv) > 1 and sys.argv[1] == "neg"
    st = Counter(); fallas = []
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        if (n - K) % 2 or sigma(n, K, sec) != 0: continue
        if solo_neg and o["bp"] >= 0: continue
        st["perfiles sigma=0"] += 1; alguno = False
        h = target_from_hist(n, list(sec) + [K])
        for e in ESTRATEGIAS:
            pisos, why = pila_perfil(n, K, sec, e)
            ok = pisos is not None and check_ideal(stack_ideal(pisos), h)[0]
            st["ok " + e] += ok; alguno = alguno or ok
            if not ok: st["falla %s: %s" % (e, why[:24])] += 1
        st["ok alguna"] += alguno
        if not alguno and len(fallas) < 20: fallas.append((n, K, sec, o["bp"]))
    print(json.dumps(st)); out = open("perfil_bicolor%s.log" % ("_neg" if solo_neg else ""), "w"); print(json.dumps(st), file=out)
    for f in fallas: print("falla", f); print("falla", f, file=out)
