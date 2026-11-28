"""Lema P y conjetura de la pared (I1) con buscador propio.

Uso: python3 t1_lemaP.py catalogo MMAX
     python3 t1_lemaP.py azar SEMILLA CANTIDAD   (11 a 14 puntos, >=3 rayos con g>=3)
Para cada perfil busca una pila fina de Q cuyo primer piso cabe en E(pi) con ventana 1.
Construye Gamma_a del lema P y lo verifica contra h(N(a)^*) por definición.
"""
import json
import os
import pickle
import random
import sys
import time
import rev_base as B

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
PESOS = (1, 2, 3, 5, 8)


def perfil(m, R, p):
    rayos, ext = B.datos(m, R, p)
    return (tuple(sorted((len(r) for r in rayos), reverse=True)),
            tuple(sorted((len(L) for L in ext if len(L) >= 3), reverse=True)))


def buscar_I1(m, R, p, limite=400_000, max_ordenes=24):
    W, RQ = B.rectas_Q(m, R, p)
    rayos, _ = B.datos(m, R, p)
    gs = sorted((len(r) for r in rayos), reverse=True)
    ords = [tuple(gs)] + [o for o in B.ordenes(gs, max_ordenes) if o != tuple(gs)]
    agotado = False
    for orden in ords:
        for Wk in range(2, W):
            obj = B.objetivo_Q(W, RQ, Wk)
            if obj is None:
                continue
            try:
                pila = B.buscar_pila(W, B.cortes(list(orden)), obj, Wk, limite)
            except RuntimeError:
                agotado = True
                continue
            if pila is not None:
                return list(orden), Wk, pila, agotado
    return None, None, None, agotado


def verificar_P(m, R, p, orden, pila, pesos=PESOS):
    malos = []
    for a in pesos:
        w = [1] * m
        w[p] = a
        h = B.h_N(m, R, w)
        I = B.ideal_lema_P(orden, pila, a)
        ok, mot = B.verificar(I, h)
        if not ok:
            malos.append((a, mot))
    return malos


def espacios_catalogo(mmax):
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    for m in range(4, mmax + 1):
        for big in d[m]:
            if any(len(L) == m for L in big):
                continue
            yield "cat%d" % m, m, B.completar(m, big)


def espacios_azar(seed, cant):
    rng = random.Random(seed)
    planos = {q: B.plano_proyectivo(q) for q in (4, 5, 7)}
    hechos = 0
    while hechos < cant:
        modo = rng.random()
        if modo < 0.5:
            q = rng.choice((4, 5, 7))
            n, R = planos[q]
            p = rng.randrange(n)
            # elegimos tres o cuatro rectas por p y ponemos puntos en ellas
            porp = [L for L in R if p in L]
            k = rng.choice((3, 3, 4))
            sel = rng.sample(porp, k)
            pts = {p}
            for L in sel:
                pts |= set(rng.sample(sorted(L - {p}), min(q, rng.randint(3, 4))))
            objetivo = rng.randint(11, 14)
            resto = [v for v in range(n) if v not in pts]
            while len(pts) < objetivo:
                pts.add(rng.choice(resto))
            if len(pts) > 14:
                continue
            sub = sorted(pts)
            m, RR = B.restringir(R, sub)
            pp = sub.index(p)
            nombre = "PG%d" % q
        else:
            t = rng.randint(3, 6)
            W = rng.randint(10, 13)
            gs = [3, 3, 3] + [1] * (t - 3)
            while sum(gs) < W:
                gs[rng.randrange(t)] += 1
            if sum(gs) > W:
                continue
            m, RR = B.espacio_rayos_al_azar(rng, gs, rng.randint(4, 30))
            pp = 0
            nombre = "azar"
        if not B.es_espacio_lineal(m, RR):
            continue
        rayos, _ = B.datos(m, RR, pp)
        if sum(1 for r in rayos if len(r) >= 3) < 3:
            continue
        W, RQ = B.rectas_Q(m, RR, pp)
        if len(RQ) <= 1:
            continue
        hechos += 1
        yield nombre, m, RR, pp


def main():
    modo = sys.argv[1]
    if modo == "catalogo":
        mmax = int(sys.argv[2])
        casos = []
        for nombre, m, R in espacios_catalogo(mmax):
            for p in range(m):
                W, RQ = B.rectas_Q(m, R, p)
                if len(RQ) <= 1:
                    continue
                casos.append((nombre, m, R, p))
        salida = "t1_catalogo_%d.json" % mmax
    else:
        seed, cant = int(sys.argv[2]), int(sys.argv[3])
        casos = list(espacios_azar(seed, cant))
        salida = "t1_azar_%d.json" % seed
    vistos = {}
    res = {"casos": 0, "perfiles": 0, "sin_I1": [], "agotados": [], "ideales": 0,
           "ideales_malos": [], "orden_decreciente": 0, "Wk": {}}
    t0 = time.time()
    for nombre, m, R, p in casos:
        res["casos"] += 1
        pf = perfil(m, R, p)
        if pf in vistos:
            continue
        vistos[pf] = True
        res["perfiles"] += 1
        orden, Wk, pila, agot = buscar_I1(m, R, p)
        if pila is None:
            (res["agotados"] if agot else res["sin_I1"]).append([nombre, m, p, pf, [sorted(L) for L in R if len(L) >= 3]])
            print("SIN PILA" if not agot else "AGOTADO", nombre, m, pf, flush=True)
            continue
        if list(orden) == sorted(orden, reverse=True):
            res["orden_decreciente"] += 1
        res["Wk"][str(Wk)] = res["Wk"].get(str(Wk), 0) + 1
        malos = verificar_P(m, R, p, orden, pila)
        res["ideales"] += len(PESOS)
        if malos:
            res["ideales_malos"].append([nombre, m, p, pf, malos])
            print("IDEAL MALO", nombre, pf, malos, flush=True)
    res["segundos"] = round(time.time() - t0, 1)
    json.dump(res, open(os.path.join(AQUI, salida), "w"), indent=1)
    print({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()})


if __name__ == "__main__":
    main()
