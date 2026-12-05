# Igual que insertable.py, pero con busqueda en profundidad (sirve con muchas posiciones, por ejemplo 26).
# Estado: conjunto S de posiciones ya puestas y, por transicion s, el vector de coeficientes de D_s(S).
import itertools, sys, json, os, time
from insertable import CLASES, posiciones, automorfismos

def prefijos_ok(v):
    """v_1 x_1 + ... >= 0 en la camara x_1 >= x_2 >= ... >= 0 (indices desde 1; v[0] debe ser 0)."""
    if v[0] != 0: return False
    acc = 0
    for c in v[1:]:
        acc += c
        if acc < 0: return False
    return True

def fila_dfs(k, posidx, nh, sg, con_na=True, limite=2000000):
    P = lambda x, y: posidx[(min(x, y), max(x, y))]
    T = k - 1
    delta = [[[0] * k for _ in range(nh)] for _ in range(T)]     # delta[s][x] = vector
    anclas = [[] for _ in range(nh)]                               # x -> lista de (s, t)
    for s in range(T):
        for t in range(s + 1, k): delta[s][P(sg[s], sg[t])][t] += 1
        for t in range(s + 2, k): delta[s][P(sg[s + 1], sg[t])][t] -= 1
        if con_na:
            for t in range(s + 2, k): anclas[P(sg[s], sg[t])].append((s, t))
    toca = [[s for s in range(T) if any(delta[s][x])] for x in range(nh)]
    C = [[0] * k for _ in range(T)]
    muertos = set()
    nodos = [0]
    orden = []
    def bueno_despues(x):
        for s in toca[x]:
            v = [C[s][i] + delta[s][x][i] for i in range(k)]
            if not prefijos_ok(v): return False
            u = [-c for c in v]; u[s + 1] += 1
            if not prefijos_ok(u): return False
        return True
    def na_antes(x):
        for (s, t) in anclas[x]:
            u = [-c for c in C[s]]; u[s + 1] += 1; u[t] -= 1
            if not prefijos_ok(u): return False
        return True
    def rec(S):
        if len(orden) == nh: return True
        if S in muertos: return False
        nodos[0] += 1
        if nodos[0] > limite: raise TimeoutError
        for x in range(nh):
            if (S >> x) & 1: continue
            if not na_antes(x) or not bueno_despues(x): continue
            for s in toca[x]:
                for i in range(k): C[s][i] += delta[s][x][i]
            orden.append(x)
            if rec(S | (1 << x)): return True
            orden.pop()
            for s in toca[x]:
                for i in range(k): C[s][i] -= delta[s][x][i]
        muertos.add(S)
        return False
    try:
        ok = rec(0)
    except TimeoutError:
        return "limite"
    return list(orden) if ok else None

CLASES["d8"] = (8, [((0, 1), (2, 3)), ((4, 5), (6, 7))])

def correr(nombre, con_na=True, log=print, max_ordenes=None):
    k, fus = CLASES[nombre]
    posidx, nh, lista = posiciones(k, fus)
    G = automorfismos(k, fus)
    vistos = set(); filas = []; sin = []; lim = 0
    t0 = time.time(); n = 0
    for orden in itertools.permutations(range(k)):
        if orden in vistos: continue
        for g in G: vistos.add(tuple(g[x] for x in orden))
        n += 1
        hallada = None; hubo_limite = False
        for r1 in orden:
            sg = [r1] + [x for x in orden if x != r1]
            om = fila_dfs(k, posidx, nh, sg, con_na)
            if om == "limite": hubo_limite = True; continue
            if om is not None:
                hallada = (sg, om); break
        if hallada: filas.append({"orden": list(orden), "sigma": hallada[0], "omega": [list(lista[i]) for i in hallada[1]]})
        elif hubo_limite: lim += 1; sin.append(list(orden))
        else: sin.append(list(orden))
        if n % 20 == 0: log("... %s: %d ordenes, %d filas, %d sin fila (%d por limite), %.0f s" % (nombre, n, len(filas), len(sin), lim, time.time() - t0))
        if max_ordenes and n >= max_ordenes: break
    log("%s DFS (con_NA=%s): k %d posiciones %d automorfismos %d ordenes representantes %d filas %d SIN FILA %d (por limite %d)  (%.0f s)" % (nombre, con_na, k, nh, len(G), n, len(filas), len(sin), lim, time.time() - t0))
    for o in sin[:8]: log("   sin fila: orden %s" % o)
    return {"clase": nombre, "k": k, "fusiones": [[list(l) for l in g] for g in fus], "con_NA": con_na, "filas": filas, "sin": sin}

if __name__ == "__main__":
    nombres = sys.argv[1].split(",")
    con_na = (sys.argv[2] != "0") if len(sys.argv) > 2 else True
    mx = int(sys.argv[3]) if len(sys.argv) > 3 else None
    AQUI = os.path.dirname(os.path.abspath(__file__))
    for nm in nombres:
        r = correr(nm, con_na, max_ordenes=mx)
        if mx is None: json.dump(r, open(os.path.join(AQUI, "filas_%s_%s_dfs.json" % (nm.replace("+", "mas"), "na" if con_na else "f")), "w"))
