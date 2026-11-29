# Algoritmo numérico para M↑: pisos finos de arena abajo y D' bicolor arriba.
# Entrada: perfil (n, K, masas secundarias >= 3). No usa la geometría.
# Patrón M↑: sin pisos finos si H es par y sigma = 0; uno si H es impar; dos si H es par y sigma > 0.
# Un piso fino de arena sólo tiene partes 1, 2 y 3. Un dos fino reemplaza un uno grueso.
# Un tres fino cambia un dos grueso por un uno grueso. Los unos finos son libres.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import check_ideal, stack_ideal, target_from_hist
from perfiles import sigma as sigma_area

def sigma(n, K, sec):
    """sigma geométrica. Con H impar, la fórmula de área de DG da sigma - K."""
    return sigma_area(n, K, sec) + (K if (n - K) % 2 else 0)
from haz import anidan
from arena import pila_arena
from bicolor import sistema_bicolor, ESTRATEGIAS


def finos_de_arena(n, K, sec):
    """Devuelve la lista de opciones (pisos finos, bO', bE'). Cada piso fino es una composición."""
    H = n - K; sg = sigma(n, K, sec)
    bO = sum(1 for w in sec if w % 2 == 1 and w >= 3); bE = sum(1 for w in sec if w % 2 == 0 and w >= 4)
    if H % 2 == 0 and sg == 0: return [([], bO, bE)]
    out = []
    if H % 2 == 1:
        if (n - 1 - sg) % 2 or sg > n - 1: return []
        tau = (n - 1 - sg) // 2
        for x3 in range(min(bE, sg, tau), -1, -1):
            x2 = tau - x3; x1 = sg - x3
            if x2 <= bO + x3 and x1 >= 0:
                out.append(([[3] * x3 + [2] * x2 + [1] * x1], bO - x2 + x3, bE - x3))
    else:
        if sg % 2: return []
        l4 = sum(1 for w in sec if w == 4)
        for d in range(0, l4 + 1):
            # d rectas de masa 4 dan dos pasos finos: un tres abajo y un dos encima. Entre los doses va un uno.
            fill = d - 1 if d >= 1 else 0
            tau = n - 2 - 2 * d - sg // 2
            for x3 in range(min(bE - d, sg + 1, tau), -1, -1):
                X2 = tau - x3
                if X2 < 0 or X2 > bO + x3: continue
                capB = n - 2 - 2 * d - fill - 3 * x3; capA = n - 1 - 3 * d
                if capA < 0 or capB < 0: continue
                x2B = min(X2, capB // 2); x2A = X2 - x2B
                if 2 * x2A > capA: continue
                x1A = capA - 2 * x2A; x1B = capB - 2 * x2B
                if d + x1A + fill + x1B + x3 != sg + 1: continue
                A = [3] * d + [2] * x2A + [1] * x1A
                B = ([2, 1] * d)[:2 * d - 1] if d >= 1 else []
                B = B + [3] * x3 + [2] * x2B + [1] * x1B
                out.append(([A, B], bO - X2 + x3, bE - d - x3))
    return out


def pila_marriba(n, K, sec, estrategias=ESTRATEGIAS, verificar=True):
    H = n - K; opciones = finos_de_arena(n, K, sec)
    if not opciones: return None, "sin pisos finos de arena"
    imp = [(w - 1) // 2 for w in sec if w % 2 == 1 and w >= 3]
    par = [w // 2 - 1 for w in sec if w % 2 == 0 and w >= 4]
    h = target_from_hist(n, list(sec) + [K]) if verificar else None
    motivos = []
    for finos, bO, bE in opciones:
        f = len(finos); x = (H - f) // 2
        if x < 1:
            motivos.append("sin pisos gruesos"); continue
        for e in estrategias:
            sis, why = sistema_bicolor(x, K, imp, par, e)
            if sis is None: motivos.append(why); continue
            co, ce = sis
            marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
            gruesos, why = pila_arena(n - f, K, x, co + ce, marca, bO, bE)
            if gruesos is None: motivos.append(why); continue
            pisos = [(1, c) for c in finos] + gruesos
            ok = all(anidan(a[1], b[1], b[0]) for a, b in zip(pisos, pisos[1:])) and all(len(c) >= 2 for _, c in pisos)
            if not ok: motivos.append("no anida"); continue
            if verificar and not check_ideal(stack_ideal(pisos), h)[0]: motivos.append("verificador"); continue
            return pisos, e
    return None, motivos

if __name__ == "__main__":
    from collections import Counter
    P = [o for o in json.load(open("../dprima-grueso/perfiles_9.json")) if o["bp"] < 0]
    P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
    a, b = int(sys.argv[1]), int(sys.argv[2]); st = Counter(); fallas = []
    for o in P[a:b]:
        n, K, sec = o["n"], o["K"], o["sec"]; H = n - K; sg = sigma(n, K, sec)
        clase = "H impar" if H % 2 else ("H par sigma=0" if sg == 0 else "H par sigma>0")
        pisos, info = pila_marriba(n, K, sec)
        st[clase] += 1; st[clase + " ok"] += pisos is not None
        if pisos is None:
            c = Counter(x[:24] for x in info) if isinstance(info, list) else Counter([info])
            for k in c: st["motivo %s: %s" % (clase, k)] += 1
            if len(fallas) < 15: fallas.append((n, K, sec, sg, dict(c)))
    print(json.dumps(st)); out = open("marriba_%d_%d.log" % (a, b), "w"); print(json.dumps(st), file=out)
    for f in fallas: print("falla", f); print("falla", f, file=out)
