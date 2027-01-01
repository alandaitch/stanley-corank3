# Fichas con pelado W2: certificados que no usan los pesos de L.
# N = L ∪ R, R en posicion general, |R| = k. Se pelan hasta dos puntos de fusion de L (p_2 por el eje x, p_1 por el eje z).
# N'' = N sin esos puntos: sus rectas quedan como fantasmas separados. Gamma'' es una pila de fichas (sigma, omega) de N''.
# Condiciones, todas en toda la camara de pesos de R (orden total de los k pesos):
#   (F)    para N'' (Lema de fichas);
#   (W2-x) para cada etapa s hay una suma prefija M del orden de rayos de p_2 con C_s <= M <= C_s + f_s;
#   (W2-z) lo mismo para p_1 con u_s.
# f_s (u_s) es la masa de la primera (ultima) clase viva de la etapa s. Se acota por abajo con una ficha designada.
# Uso: python3 w2fichas.py <clase> [max_pelados=2]
import itertools, sys, json, os, time
import numpy as np

def bits(n, _c={}):
    if n not in _c:
        m = np.arange(1 << n)
        B = ((m[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
        pc = B.sum(axis=1)
        _c[n] = (B, [np.nonzero(pc == l)[0] for l in range(n + 1)])
    return _c[n]

CLASES = {
    "gp5_0": (5, []),
    "gp5_1": (5, [((0, 1), (2, 3))]),
    "gp5_2": (5, [((0, 1), (2, 3)), ((0, 2), (1, 3))]),
    "gp5_3": (5, [((0, 1), (2, 3)), ((0, 2), (1, 4))]),
    "gp5_4": (5, [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]),
    "gp5_5": (5, [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 4))]),
    "gp5_6": (5, [((0, 1), (2, 3)), ((0, 2), (1, 4)), ((0, 3), (2, 4))]),
    "gp5_7": (5, [((0, 1), (2, 3)), ((0, 2), (1, 4)), ((1, 3), (2, 4))]),
    "gp5_8": (5, [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 4)), ((0, 4), (1, 2))]),
    "gp5_9": (5, [((0, 1), (2, 3)), ((0, 2), (1, 4)), ((0, 3), (2, 4)), ((0, 4), (1, 3))]),
    "gp5_10": (5, [((0, 1), (2, 3)), ((0, 2), (1, 4)), ((0, 3), (2, 4)), ((0, 4), (1, 3)), ((1, 2), (3, 4))]),
    "fano4": (4, [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]),
}

def estructura(k, fus, pelados):
    """Posiciones de N''. tipo: 'fus' (punto de fusion que queda), 'par' (recta sola, punto de L incierto), 'fan' (fantasma)."""
    resto = [g for i, g in enumerate(fus) if i not in pelados]
    rep = {}; tipo_linea = {}
    for g in resto:
        for l in g: rep[tuple(sorted(l))] = tuple(sorted(g[0])); tipo_linea[tuple(sorted(l))] = "fus"
    for i in pelados:
        for l in fus[i]: tipo_linea[tuple(sorted(l))] = "fan"
    posidx = {}; lista = []; tipo = []
    for p in itertools.combinations(range(k), 2):
        r = rep.get(p, p)
        if r not in lista: lista.append(r); tipo.append(tipo_linea.get(p, "par"))
        posidx[p] = lista.index(r)
    return posidx, len(lista), lista, tipo

def ok_camara(F, orden):
    """F: matriz (m x k) de formas enteras. Devuelve mascara: forma >= 0 en la camara a(orden[0]) >= ... >= a(orden[-1]) >= 0."""
    return (np.cumsum(F[:, orden], axis=1) >= 0).all(axis=1)

def mascara_F(k, posidx, nh, sg, orden):
    B, _ = bits(nh)
    good = np.ones(1 << nh, dtype=bool)
    P = lambda x, y: posidx[(min(x, y), max(x, y))]
    for s in range(k - 1):
        delta = np.zeros((nh, k), dtype=np.int64)
        for t in range(s + 1, k): delta[P(sg[s], sg[t]), sg[t]] += 1
        for t in range(s + 2, k): delta[P(sg[s + 1], sg[t]), sg[t]] -= 1
        C = B @ delta
        good &= ok_camara(C, orden)
        U = -C; U[:, sg[s + 1]] += 1
        good &= ok_camara(U, orden)
        if not good[(1 << nh) - 1] or not good.any(): return None
    return good

def dp(nh, good, pred):
    _, levels = bits(nh)
    reach = np.zeros(1 << nh, dtype=bool); reach[0] = True
    full = (1 << nh) - 1
    for l in range(1, nh + 1):
        ml = levels[l]
        r = np.zeros(len(ml), dtype=bool)
        for x in range(nh):
            has = ((ml >> x) & 1) == 1
            prev = ml ^ (1 << x)
            r |= has & reach[prev] & ((prev & pred[x]) == pred[x])
        reach[ml] = good[ml] & r
        if not reach[ml].any(): return None
    if not reach[full]: return None
    order = []; cur = full
    while cur:
        for x in range(nh):
            prev = cur ^ (1 << x)
            if (cur >> x) & 1 and reach[prev] and (prev & pred[x]) == pred[x]:
                order.append(x); cur = prev; break
    return order[::-1]

def rayos(k, g):
    rs = [tuple(sorted(l)) for l in g]
    cub = set(x for l in rs for x in l)
    return rs + [(x,) for x in range(k) if x not in cub]

def opciones_pared(k, g, sg, orden):
    """Para un punto pelado con rectas g: lista de (orden de rayos, designaciones {s: ficha}) validas en toda la camara."""
    out = []
    rs = rayos(k, g)
    Cs = np.zeros((k, k), dtype=np.int64)
    for s in range(k): Cs[s, sg[:s + 1]] = 1
    for ro in itertools.permutations(rs):
        M = np.zeros((len(ro), k), dtype=np.int64)
        acc = np.zeros(k, dtype=np.int64)
        for i, r in enumerate(ro):
            acc[list(r)] = 1; M[i] = acc
        por_etapa = []
        for s in range(k - 1):
            ops = []
            for i in range(len(ro)):
                gap = M[i] - Cs[s]
                if not ok_camara(gap[None, :], orden)[0]: continue
                if not gap.any(): ops = [None]; break
                for t in range(s + 1, k):
                    f = -gap.copy(); f[sg[t]] += 1
                    if ok_camara(f[None, :], orden)[0]: ops.append(sg[t])
            ops = list(dict.fromkeys(ops))
            if not ops: por_etapa = None; break
            por_etapa.append(ops)
        if por_etapa is None: continue
        for comb in itertools.product(*por_etapa):
            out.append((ro, {s: t for s, t in enumerate(comb) if t is not None}))
    # sin repetir designaciones iguales
    vistos = set(); res = []
    for ro, des in out:
        key = tuple(sorted(des.items()))
        if key in vistos: continue
        vistos.add(key); res.append((ro, des))
    return res

def buscar(k, fus, orden, max_pel=2, log=None):
    """Busca un certificado valido en toda la camara 'orden' (del mas pesado al mas liviano)."""
    orden = list(orden)
    elecciones = [((), None, None)]
    if max_pel >= 1: elecciones += [((i,), i, None) for i in range(len(fus))]
    if max_pel >= 2: elecciones += [((i, j), i, j) for i in range(len(fus)) for j in range(len(fus)) if i != j]
    for pel, i2, i1 in elecciones:          # i2: pelado por x (primeras clases); i1: pelado por z (ultimas clases)
        posidx, nh, lista, tipo = estructura(k, fus, pel)
        P = lambda x, y: posidx[(min(x, y), max(x, y))]
        Lpos = [i for i in range(nh) if tipo[i] != "fan"]
        for sg in itertools.permutations(range(k)):
            good = mascara_F(k, posidx, nh, sg, orden)
            if good is None: continue
            ops2 = opciones_pared(k, fus[i2], sg, orden) if i2 is not None else [(None, {})]
            if not ops2: continue
            ops1 = opciones_pared(k, fus[i1], sg, orden) if i1 is not None else [(None, {})]
            if not ops1: continue
            for ro2, des2 in ops2:
                for ro1, des1 in ops1:
                    pred = [0] * nh; malo = False
                    prim = set(); ult = set()
                    for s, t in des2.items():
                        x = P(sg[s], t); prim.add(x)
                        vivos = set(Lpos) | set(P(sg[s], sg[u]) for u in range(s + 1, k))
                        for y in vivos:
                            if y != x: pred[y] |= 1 << x
                    for s, t in des1.items():
                        x = P(sg[s], t); ult.add(x)
                        vivos = set(Lpos) | set(P(sg[s], sg[u]) for u in range(s + 1, k))
                        for y in vivos:
                            if y != x: pred[x] |= 1 << y
                    if prim & ult: continue
                    for x in prim:
                        for y in ult: pred[y] |= 1 << x
                    om = dp(nh, good, pred)
                    if om is None: continue
                    return {"orden": orden, "pelados_x_z": [i2, i1], "sigma": list(sg),
                            "omega": [list(lista[i]) for i in om], "tipos": [tipo[i] for i in om],
                            "rayos_x": [list(r) for r in ro2] if ro2 else None, "desig_x": {str(s + 1): t for s, t in des2.items()},
                            "rayos_z": [list(r) for r in ro1] if ro1 else None, "desig_z": {str(s + 1): t for s, t in des1.items()}}
    return None

def automorfismos(k, fus):
    F = set(frozenset(frozenset(l) for l in g) for g in fus)
    return [pm for pm in itertools.permutations(range(k))
            if set(frozenset(frozenset(pm[x] for x in l) for l in g) for g in fus) == F]

def correr(nombre, max_pel=2, log=print):
    k, fus = CLASES[nombre]
    G = automorfismos(k, fus)
    vistos = set(); filas = []; sin = []; cuenta = {0: 0, 1: 0, 2: 0}
    t0 = time.time()
    for orden in itertools.permutations(range(k)):
        if orden in vistos: continue
        orb = set(tuple(g[x] for x in orden) for g in G); vistos |= orb
        r = buscar(k, fus, orden, max_pel)
        if r is None: sin.append(list(orden)); log("  SIN certificado: orden %s (orbita %d)" % (list(orden), len(orb)))
        else:
            npel = sum(1 for x in r["pelados_x_z"] if x is not None)
            cuenta[npel] += len(orb); r["orbita"] = len(orb); filas.append(r)
    tot = sum(cuenta.values())
    log("%s: automorfismos %d, ordenes con certificado %d de %d (sin pelar %d, un pelado %d, dos pelados %d), representantes sin certificado %d  (%.0f s)" % (
        nombre, len(G), tot, len(vistos), cuenta[0], cuenta[1], cuenta[2], len(sin), time.time() - t0))
    return {"clase": nombre, "k": k, "fusiones": [[list(l) for l in g] for g in fus], "filas": filas, "sin": sin}

if __name__ == "__main__":
    AQUI = os.path.dirname(os.path.abspath(__file__))
    max_pel = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    for nm in sys.argv[1].split(","):
        r = correr(nm, max_pel)
        json.dump(r, open(os.path.join(AQUI, "cert_%s_p%d.json" % (nm, max_pel)), "w"))
