# Revisión del Teorema H y del Corolario H.1: instancias propias en PG(2,q).
# Modos:
#   arco   X en AG(2,q) con a lo sumo mu colineales (voraz al azar), L0 = recta del infinito.
#   curva  X = puntos de y = x^2 o y = x^3, más algunos puntos al azar sin romper mu.
#   azar   X al azar fuera de una recta L0 larga.
#   borde  como arco, con a0 recortado hasta el límite de (H1).
# Para cada instancia: hipótesis, Algoritmo H, controles de los Lemas H1, H2, H3, pila del Teorema P y h.
import sys, json, random
from collections import Counter
from geo import pg, restringir, vector_h, verificar_pve
from pistas_rev import datos, hipotesis, algoritmo_H, control_sistema, pila_P, Falla

_cache = {}
def plano(q):
    if q not in _cache:
        P, lines = pg(q)
        de = {i: [j for j, L in enumerate(lines) if i in L] for i in range(len(P))}
        _cache[q] = (P, lines, de)
    return _cache[q]

def arco(q, mu, meta, rng, base=()):
    P, lines, de = plano(q)
    af = [i for i, p in enumerate(P) if p[0] == 1]
    cnt = Counter(); X = []
    for p in base:
        X.append(p)
        for j in de[p]:
            cnt[j] += 1
    rng.shuffle(af)
    for p in af:
        if len(X) >= meta:
            break
        if p in X:
            continue
        if all(cnt[j] < mu for j in de[p]):
            X.append(p)
            for j in de[p]:
                cnt[j] += 1
    return X

def instancia(modo, rng):
    if modo in ("arco", "borde", "curva"):
        q = rng.choice([7, 11, 13, 17] if modo != "curva" else [13, 17, 19])
        P, lines, de = plano(q)
        inf = [i for i, p in enumerate(P) if p[0] == 0]
        if modo == "curva":
            e = rng.choice([2, 3])
            idx = {p: i for i, p in enumerate(P)}
            base = [idx[(1, t, pow(t, e, q))] for t in range(q)]
            mu = e if rng.random() < 0.5 else e + 1
            X = arco(q, mu, len(base) + rng.randint(0, 8), rng, base)
        else:
            mu = rng.choice([2, 3, 3, 4])
            X = arco(q, mu, rng.randint(6, 40), rng)
        u0 = rng.choice([1, 1, 2, 2, 3])
        rng.shuffle(inf)
        U = inf[:u0]
        resto = inf[u0:]
        if modo == "borde":
            k = rng.randint(0, len(resto))
            resto = resto[:k]
        L0pts = U + resto
    elif modo == "nomax":
        # una unidad con una recta larga por ella; pocos dobles en L0
        q = rng.choice([11, 13, 17])
        P, lines, de = plano(q)
        idx = {p: i for i, p in enumerate(P)}
        inf = [i for i, p in enumerate(P) if p[0] == 0]
        u = idx[(0, 1, 0)]  # dirección de las rectas y = cte
        t = rng.randint(q // 2, q)
        b0 = rng.randrange(q)
        base = [idx[(1, a, b0)] for a in rng.sample(range(q), t)]
        X = arco(q, 2, t + rng.randint(4, 30), rng, base)
        X = [p for p in X]
        otros = [i for i in inf if i != u]; rng.shuffle(otros)
        U = [u]; L0pts = U + otros[:rng.randint(2, 8)]
    elif modo == "concentrado":
        # X sobre pocas rectas paralelas a la dirección de una unidad: etiquetas de haz grandes
        q = rng.choice([7, 11, 13])
        P, lines, de = plano(q)
        idx = {p: i for i, p in enumerate(P)}
        inf = [i for i, p in enumerate(P) if p[0] == 0]
        k = rng.randint(2, 3)
        bs = rng.sample(range(q), k)
        X = [idx[(1, a, b)] for b in bs for a in range(q) if rng.random() < 0.8]
        u0 = rng.choice([2, 3])
        rest = [i for i in inf if i != idx[(0, 1, 0)]]; rng.shuffle(rest)
        U = [idx[(0, 1, 0)]] + rest[:u0 - 1]
        L0pts = U + rest[u0 - 1:]
    else:
        q = rng.choice([7, 11, 13])
        P, lines, de = plano(q)
        L = lines[rng.randrange(len(lines))]
        Lp = sorted(L); rng.shuffle(Lp)
        L0pts = Lp[:rng.randint(max(2, len(Lp) - 4), len(Lp))]
        u0 = rng.randint(1, min(3, len(L0pts) - 1))
        U = L0pts[:u0]
        fuera = [i for i in range(len(P)) if i not in L]
        X = rng.sample(fuera, rng.randint(4, min(40, len(fuera))))
    pts = L0pts + X
    if len(L0pts) < 2 or len(X) < 1:
        return None
    Ls = restringir(pts, lines)
    w = {p: 2 for p in pts}
    for u in U:
        w[u] = 1
    L0 = [L for L in Ls if set(L0pts) <= L]
    if not L0:
        return None
    return q, pts, Ls, w, L0[0]

def main():
    modo, seed, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    solo_hip = len(sys.argv) > 4 and sys.argv[4] == "hip"
    rng = random.Random(seed)
    st = Counter(); ejemplos = []
    c0 = 0; intentos = 0
    while c0 < N and intentos < 50 * N:
        intentos += 1
        r = instancia(modo, rng)
        if r is None:
            continue
        q, pts, Ls, w, L0 = r
        D = datos(pts, Ls, w, L0)
        H = hipotesis(D)
        hyp = H["H1"] and H["H2"] and H["H3"]
        if solo_hip and not hyp:
            continue
        c0 += 1
        clave = "".join(k for k in ("H1", "H2", "H3") if not H[k]) or "todas"
        tr = {}
        try:
            pistas, normales = algoritmo_H(D, traza=tr)
            ok, msg = control_sistema(D, pistas, normales)
            if ok:
                pisos = pila_P(D, pistas, normales, rng)
                ok, msg = verificar_pve(pisos, vector_h(pts, Ls, w), D["n"])
        except Falla as e:
            ok, msg = False, "algoritmo: " + str(e)
        st["instancias"] += 1
        st["faltan %s: %s" % (clave, "ok" if ok else "falla")] += 1
        if hyp:
            K = D["K"]
            maxsec = max(sum(w[p] for p in L) for L in Ls if L != L0)
            st["con H: masa sec max >= 7"] += maxsec >= 7
            st["con H: L0 no maxima"] += maxsec > K
            st["con H: Corolario H.1"] += H["C1"]
            st["con H: u0=%d" % D["u0"]] += 1
            st["con H: holgura H1 = 0"] += D["a0"] == H["JE"] + 1 + H["delta"]
            st["con H: holgura H2 <= 3"] += H["nE"] - (D["x"] // 2 + H["Z"] * (H["Z"] - 1) // 2 + H["Z"]) <= 3
            st["con H: delta > 0"] += H["delta"] > 0
            if tr.get("completas_fase1", 0) > H["delta"]:
                st["Lema H1 roto: completas usadas"] += 1
            if "completas_libres_tras_fase1" in tr and tr["completas_libres_tras_fase1"] < H["JE"] + 1:
                st["Lema H1 roto: completas libres"] += 1
            if H["JE"] > 0 and tr.get("primera_ronda_todo_x") is False:
                st["Lema H2 roto"] += 1
            if tr.get("descenso_roto"):
                st["Lema H3 roto"] += 1
            if not ok:
                st["CON HIPOTESIS Y FALLA"] += 1
                ejemplos.append(dict(q=q, pts=pts, U=[p for p in pts if w[p] == 1], motivo=msg))
        elif not ok and len(sys.argv) > 4 and sys.argv[4] == "clase:" + clave:
            ejemplos.append(dict(q=q, faltan=clave, pts=pts, U=[p for p in pts if w[p] == 1],
                                 L0=sorted(L0), H=H, motivo=msg))
        elif not ok and len(ejemplos) < 30 and not (len(sys.argv) > 4 and sys.argv[4].startswith("clase:")):
            ejemplos.append(dict(q=q, faltan=clave, u0=D["u0"], a0=D["a0"], x=D["x"], JE=H["JE"],
                                 Z=H["Z"], delta=H["delta"], nE=H["nE"], motivo=msg))
    print(json.dumps(dict(modo=modo, semilla=seed, **st), sort_keys=True))
    for e in ejemplos[:30]:
        print(json.dumps(e))

if __name__ == "__main__":
    main()
