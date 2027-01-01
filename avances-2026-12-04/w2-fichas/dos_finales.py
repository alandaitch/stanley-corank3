# Pilas "dos finales" (DF): se borran k-2 puntos de R con un orden comun omega (fichas), despues todo L, y quedan y, z.
# Condiciones: (F) solo en las transiciones entre las primeras k-2 etapas, y las posiciones de y y de z en la ultima
# de esas etapas son la primera y la ultima de omega. No usa pesos de L.
# Aqui: busqueda en toda una camara (orden total de los pesos de R), para comparar con (F) completa.
# Uso: python3 dos_finales.py <clase>[,<clase>...]
import itertools, sys, json, os, time
import numpy as np
import w2fichas as W

def mascara_parcial(k, posidx, nh, sg, orden, p):
    """(F) en las transiciones s = 0..p-2 (entre las primeras p etapas), valida en toda la camara."""
    B, _ = W.bits(nh)
    good = np.ones(1 << nh, dtype=bool)
    P = lambda x, y: posidx[(min(x, y), max(x, y))]
    for s in range(p - 1):
        delta = np.zeros((nh, k), dtype=np.int64)
        for t in range(s + 1, k): delta[P(sg[s], sg[t]), sg[t]] += 1
        for t in range(s + 2, k): delta[P(sg[s + 1], sg[t]), sg[t]] -= 1
        C = B @ delta
        good &= W.ok_camara(C, orden)
        U = -C; U[:, sg[s + 1]] += 1
        good &= W.ok_camara(U, orden)
    return good

def buscar_df(k, fus, orden):
    posidx, nh, lista, tipo = W.estructura(k, fus, ())
    P = lambda x, y: posidx[(min(x, y), max(x, y))]
    p = k - 2
    full = (1 << nh) - 1
    for sg in itertools.permutations(range(k)):
        if sg[k - 2] > sg[k - 1]: continue            # y, z sin orden: una sola vez por par
        good = mascara_parcial(k, posidx, nh, sg, orden, p)
        if not good[full]: continue
        Y = P(sg[p - 1], sg[k - 2]); Z = P(sg[p - 1], sg[k - 1])
        pred = [0] * nh
        for x in range(nh):
            if x != Y: pred[x] |= 1 << Y
            if x != Z: pred[Z] |= 1 << x
        om = W.dp(nh, good, pred)
        if om is not None:
            return {"orden": list(orden), "sigma": list(sg), "omega": [list(lista[i]) for i in om]}
    return None

def correr(nombre, log=print):
    k, fus = W.CLASES[nombre]
    G = W.automorfismos(k, fus)
    vistos = set(); con = 0; conF = 0; solo_df = 0; filas = []; sin = []
    t0 = time.time()
    for orden in itertools.permutations(range(k)):
        if orden in vistos: continue
        orb = set(tuple(g[x] for x in orden) for g in G); vistos |= orb
        f = W.buscar(k, fus, orden, 0)
        d = buscar_df(k, fus, orden)
        if f is not None: conF += len(orb)
        if d is not None:
            con += len(orb); d["orbita"] = len(orb); d["tiene_F"] = f is not None; filas.append(d)
            if f is None: solo_df += len(orb)
        if f is None and d is None: sin.append(list(orden))
    log("%s: ordenes %d; con (F) completa %d; con DF %d; con DF y sin (F) %d; sin ninguna de las dos %d (representantes %d)  (%.0f s)" % (
        nombre, len(vistos), conF, con, solo_df, len(vistos) - conF - solo_df, len(sin), time.time() - t0))
    return {"clase": nombre, "filas": filas, "sin": sin}

if __name__ == "__main__":
    AQUI = os.path.dirname(os.path.abspath(__file__))
    for nm in sys.argv[1].split(","):
        r = correr(nm)
        json.dump(r, open(os.path.join(AQUI, "df_%s.json" % nm), "w"))
