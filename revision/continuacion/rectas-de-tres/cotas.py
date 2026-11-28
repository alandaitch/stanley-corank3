"""¿Son ajustadas las hipótesis del Teorema B y de los Corolarios B1 y B2?

(a) Fano con pesos del autor: un punto en tres rectas de 3 puntos. ¿Falla R1 para algún primer centro?
(b) B2 con holgura 2 en lugar de 1: ¿existe primer centro p_1 sin pila R1?
(c) (H) con H1 falsa y H2 cierta: órdenes R1 sin órdenes de bloques anidados.
(d) (H) con H1 cierta y H2 falsa (rectas largas): órdenes R1 sin órdenes de bloques anidados.
Uso: python3 cotas.py N semilla
"""
import json
import random
import sys
from comun import Geo, pisos, todos_r1, buscar_ordenes, ordenes_r1, h_vector, gamma, verificar_ideal
from teo_b import cumple_H, geo_tres, geo_largas, pesos, pesos_b2, STS


def r1_existe(geo, a, orden):
    P = pisos(geo, orden)
    masas = [[sum(a[x] for x in B) for B in Bs] for Bs in P]
    taus = [a[c] for c in orden]
    return buscar_ordenes(masas, taus)


def main(N, sem):
    rng = random.Random(sem)
    out = {}
    # (a)
    fano = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    g = Geo(7, fano)
    a = [202, 219, 245, 239, 237, 247, 225]
    fa = {}
    for p in range(7):
        rs = []
        for o in todos_r1(g, a, p):
            P = pisos(g, o)
            rs.append((r1_existe(g, a, o) is not None, cumple_H(g, a, o, P)[1] or "H"))
        fa[p] = rs
    out["a_fano"] = fa
    print("(a)", fa, flush=True)
    # (b) (c) (d)
    ej = {"b": [], "c": [], "d": []}
    cuenta = {"b": 0, "c": 0, "d": 0}
    for it in range(N):
        t = rng.choice("bcd")
        if t == "b":
            if rng.random() < .3:
                m = 7
                largas = STS(7)
            else:
                m = rng.randint(6, 9)
                largas = geo_tres(m, rng)
            geo = Geo(m, largas)
            p1 = rng.randrange(m)
            b = pesos_b2(m, rng, holgura=2)
            if all(b[i + 2] + b[i + 3] <= b[i] + 1 for i in range(m - 4)):
                continue
            otros = [x for x in range(m) if x != p1]
            rng.shuffle(otros)
            a = [0] * m
            a[p1] = rng.randint(1, 30)
            for x, w in zip(otros, b):
                a[x] = w
            cuenta["b"] += 1
            if not any(r1_existe(geo, a, o) for o in todos_r1(geo, a, p1)):
                ej["b"].append({"m": m, "rectas": largas, "a": a, "p1": p1})
        else:
            m = rng.randint(6, 9)
            largas = (geo_tres if t == "c" else geo_largas)(m, rng)
            geo = Geo(m, largas)
            if geo.colineal(range(m)):
                continue
            a = pesos(m, rng.choice(["unif", "ancho", "geo", "pocos", "casi"]), rng)
            o = ordenes_r1(geo, a, rng.randrange(m), rng)
            P = pisos(geo, o)
            okH, mot = cumple_H(geo, a, o, P)
            if t == "c" and mot != "H1":
                continue
            if t == "d" and mot != "H2":
                continue
            # en (d) exigir H1 en todos los pisos
            if t == "d":
                k = len(o)
                if any(sum(1 for B in P[s] if sum(a[x] for x in B) >= a[o[s + 1]] + 2) > 2 for s in range(k - 1)):
                    continue
            if max(len(x) for x in P) > 7:
                continue
            cuenta[t] += 1
            if r1_existe(geo, a, o) is None:
                ej[t].append({"m": m, "rectas": largas, "a": a, "orden": o})
    out["cuenta"] = cuenta
    out["sin_pila"] = {k: len(v) for k, v in ej.items()}
    out["ejemplos"] = {k: v[:5] for k, v in ej.items()}
    print(json.dumps({"cuenta": cuenta, "sin_pila": out["sin_pila"]}), flush=True)
    for k in ej:
        for e in ej[k][:2]:
            print(k, e)
    json.dump(out, open(f"cotas_{sem}.json", "w"), indent=1)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
