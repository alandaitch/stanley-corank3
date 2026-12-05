# Filas insertables: para una configuracion (nucleo) y un orden sigma = (r_1; resto), busca omega tal que
#   (F)  valga en toda la camara a(r_2) >= ... >= a(r_k) >= 0 (a(r_1) libre), y
#   (NA) valga en todo hueco j: para cada ficha t > j, con S = posiciones a la izquierda del ancla pos_j(t),
#        D_j(S) + a(r_t) <= a(r_{j+1}) en toda la camara.
# Todo es exacto: cada condicion es una forma lineal entera y se prueba con sumas prefijas (Lema de camara).
# Uso: python3 insertable.py <clase> [con_NA=1]
import itertools, sys, json, os, time
import numpy as np

def bits(n, _c={}):
    if n not in _c:
        m = np.arange(1 << n)
        B = ((m[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
        pc = B.sum(axis=1)
        _c[n] = (B, [np.nonzero(pc == l)[0] for l in range(n + 1)])
    return _c[n]

def fila(k, posidx, nh, sg, con_na=True):
    """posidx[(i, j)] = indice de posicion de la recta {i, j}. Devuelve omega (lista de indices) o None."""
    B, levels = bits(nh)
    good = np.ones(1 << nh, dtype=bool)
    na = {}   # posicion x -> mascara booleana sobre conjuntos S (S = segmento antes de x)
    P = lambda x, y: posidx[(min(x, y), max(x, y))]
    for s in range(k - 1):
        delta = np.zeros((nh, k), dtype=np.int64)
        for t in range(s + 1, k):
            delta[P(sg[s], sg[t]), t] += 1
        for t in range(s + 2, k):
            delta[P(sg[s + 1], sg[t]), t] -= 1
        C = B @ delta
        good &= (C[:, 0] == 0) & (np.cumsum(C[:, 1:], axis=1) >= 0).all(axis=1)
        U = -C; U[:, s + 1] += 1
        good &= (np.cumsum(U[:, 1:], axis=1) >= 0).all(axis=1)
        if con_na:
            for t in range(s + 2, k):          # fichas vivas despues de r_{s+1}; la que muere no necesita condicion
                x = P(sg[s], sg[t])
                V = U.copy(); V[:, t] -= 1     # a(r_{s+1}) - D_s(S) - a(r_t) >= 0
                okx = (np.cumsum(V[:, 1:], axis=1) >= 0).all(axis=1)
                na[x] = na[x] & okx if x in na else okx
    reach = np.zeros(1 << nh, dtype=bool); reach[0] = True
    for l in range(1, nh + 1):
        ml = levels[l]
        r = np.zeros(len(ml), dtype=bool)
        for x in range(nh):
            has = ((ml >> x) & 1) == 1
            prev = ml ^ (1 << x)
            c = has & reach[prev]
            if x in na: c &= na[x][prev]
            r |= c
        reach[ml] = good[ml] & r
    full = (1 << nh) - 1
    if not reach[full]: return None
    order = []; cur = full
    while cur:
        for x in range(nh):
            if (cur >> x) & 1 and reach[cur ^ (1 << x)] and (x not in na or na[x][cur ^ (1 << x)]):
                order.append(x); cur ^= 1 << x; break
    return order[::-1]

CLASES = {
    # nombre: (k, fusiones como pares de rectas, puntos privados del nucleo)
    "una":        (4, [((0, 1), (2, 3))]),
    "paralelogramo": (4, [((0, 1), (2, 3)), ((0, 2), (1, 3))]),
    "paralelogramo+1": (5, [((0, 1), (2, 3)), ((0, 2), (1, 3))]),
    "n5":         (5, [((0, 1), (2, 3)), ((0, 2), (1, 4))]),
    "n6a":        (6, [((0, 1), (2, 3)), ((0, 2), (4, 5))]),
    "n6b":        (6, [((0, 1), (2, 3)), ((0, 4), (2, 5))]),
    "n7":         (7, [((0, 1), (2, 3)), ((0, 4), (5, 6))]),
    "triple":     (6, [((0, 1), (2, 3), (4, 5))]),
}

def posiciones(k, fus):
    ids = {}
    for g in fus:
        for l in g: ids[tuple(sorted(l))] = tuple(sorted(g[0]))
    posidx = {}; lista = []
    for p in itertools.combinations(range(k), 2):
        rep = ids.get(p, p)
        if rep not in lista: lista.append(rep)
        posidx[p] = lista.index(rep)
    return posidx, len(lista), lista

def automorfismos(k, fus):
    F = set(frozenset(frozenset(l) for l in g) for g in fus)
    out = []
    for pm in itertools.permutations(range(k)):
        if set(frozenset(frozenset(pm[x] for x in l) for l in g) for g in fus) == F: out.append(pm)
    return out

def correr(nombre, con_na=True, log=print):
    k, fus = CLASES[nombre]
    posidx, nh, lista = posiciones(k, fus)
    G = automorfismos(k, fus)
    vistos = set(); filas = []; sin = []
    t0 = time.time()
    for orden in itertools.permutations(range(k)):      # orden de pesos: del mas pesado al mas liviano
        if orden in vistos: continue
        for g in G: vistos.add(tuple(g[x] for x in orden))
        hallada = None
        for r1 in orden:
            sg = [r1] + [x for x in orden if x != r1]
            om = fila(k, posidx, nh, sg, con_na)
            if om is not None:
                hallada = (sg, om); break
        if hallada: filas.append({"orden": list(orden), "sigma": hallada[0], "omega": [list(lista[i]) for i in hallada[1]]})
        else: sin.append(list(orden))
    log("%s (con_NA=%s): k %d posiciones %d automorfismos %d ordenes representantes %d filas %d SIN FILA %d  (%.0f s)" % (nombre, con_na, k, nh, len(G), len(filas) + len(sin), len(filas), len(sin), time.time() - t0))
    for o in sin[:8]: log("   sin fila insertable: orden %s" % o)
    return {"clase": nombre, "k": k, "fusiones": [[list(l) for l in g] for g in fus], "con_NA": con_na, "filas": filas, "sin": sin}

if __name__ == "__main__":
    nombres = sys.argv[1].split(",") if len(sys.argv) > 1 else ["una", "paralelogramo", "paralelogramo+1", "n5"]
    con_na = (sys.argv[2] != "0") if len(sys.argv) > 2 else True
    AQUI = os.path.dirname(os.path.abspath(__file__))
    for nm in nombres:
        r = correr(nm, con_na)
        json.dump(r, open(os.path.join(AQUI, "filas_%s_%s.json" % (nm.replace("+", "mas"), "na" if con_na else "f")), "w"))
