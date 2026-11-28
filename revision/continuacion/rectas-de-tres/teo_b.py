"""Ataque propio al Teorema B y a los Corolarios B1 y B2.

Para cada instancia: orden R1 con desempate al azar, control de (H), receta de la prueba
(bloques pesados en las puntas, casos de E_1 y E_2 tal como los escribe la prueba),
control de anidamiento y, si la masa es chica, del ideal contra h.
Uso: python3 teo_b.py N semilla
"""
import json
import random
import sys
from comun import Geo, h_vector, gamma, verificar_ideal, anidada, pisos, ordenes_r1, lineas_aleatorias


def masa(a, B):
    return sum(a[x] for x in B)


def cumple_H(geo, a, orden, P):
    k = len(orden)
    for s in range(k - 1):
        q = orden[s + 1]
        t = a[q]
        pes = [B for B in P[s] if masa(a, B) >= t + 2]
        if len(pes) > 2:
            return False, "H1"
        for B in pes:
            if any(masa(a, B) - t > a[z] for z in B if z != q):
                return False, "H2"
    return True, ""


class Falla(Exception):
    pass


def receta(geo, a, orden, P, rng):
    """Devuelve la lista de órdenes de bloques por piso según la prueba del Teorema B."""
    k = len(orden)

    def pesados(s):
        if s >= k - 1:
            return []
        t = a[orden[s + 1]]
        return [B for B in P[s] if masa(a, B) >= t + 2]

    H = pesados(0)
    resto = [B for B in P[0] if B not in H]
    rng.shuffle(resto)
    if len(H) == 0:
        o = resto
    elif len(H) == 1:
        o = [H[0]] + resto if rng.random() < .5 else resto + [H[0]]
    else:
        o = [H[0]] + resto + [H[1]]
    ords = [o]
    for s in range(k - 1):
        q = orden[s + 1]
        t = a[q]
        o = ords[s]
        Pp = [o[0], o[-1]]
        f = [max(masa(a, B) - t, 0) for B in Pp]
        act = [fi >= 2 for fi in f]
        U = list(P[s + 1])
        Hs = pesados(s + 1)
        if len(Hs) > 2:
            raise Falla("H1 superior")

        def toca(B):
            return [C for C in U if C & (B - {q})]

        def libre(excl):
            c = [C for C in U if C not in excl]
            return rng.choice(c)
        E = [None, None]
        if len(Hs) == 2:
            E = list(Hs)
            rng.shuffle(E)
        elif len(Hs) == 1:
            Hh = Hs[0]
            if not act[0] or not act[1]:
                i = 0 if not act[0] else 1
                if act[0] == act[1] and rng.random() < .5:
                    i = 1
                E[i] = libre([Hh])
                E[1 - i] = Hh
            else:
                cand = [i for i in (0, 1) if q not in Pp[i]]
                i = rng.choice(cand)
                tt = [C for C in toca(Pp[i]) if C != Hh]
                if not tt:
                    raise Falla("F2 no da E")
                E[i] = rng.choice(tt)
                E[1 - i] = Hh
        else:
            if not act[0] and not act[1]:
                E[0] = libre([])
                E[1] = libre([E[0]])
            elif act[0] != act[1]:
                i = 0 if act[0] else 1
                tt = toca(Pp[i])
                if not tt:
                    raise Falla("F2 vacío")
                E[i] = rng.choice(tt)
                E[1 - i] = libre([E[i]])
            else:
                cand = [i for i in (0, 1) if q not in Pp[i]]
                i = rng.choice(cand)
                j = 1 - i
                tj = toca(Pp[j])
                if not tj:
                    raise Falla("F2 vacío j")
                E[j] = rng.choice(tj)
                ti = [C for C in toca(Pp[i]) if C != E[j]]
                if not ti:
                    raise Falla("F2 no da E_i")
                E[i] = rng.choice(ti)
        medio = [C for C in U if C not in E]
        rng.shuffle(medio)
        ords.append([E[0]] + medio + [E[1]])
    return ords


# ---------- generadores ----------

def geo_b1(m, rng):
    """Rectas de 3 puntos; cada punto en a lo sumo dos de ellas."""
    grado = [0] * m
    largas = []
    usados = set()
    for _ in range(4 * m):
        L = rng.sample(range(m), 3)
        if any(grado[x] >= 2 for x in L):
            continue
        pares = {(min(x, y), max(x, y)) for x in L for y in L if x < y}
        if pares & usados:
            continue
        usados |= pares
        largas.append(tuple(sorted(L)))
        for x in L:
            grado[x] += 1
    return largas


def geo_tres(m, rng):
    return lineas_aleatorias(m, [3], 6 * m, rng)


def geo_largas(m, rng):
    return lineas_aleatorias(m, [3, 4, 4, 5], 3 * m, rng)


def STS(v):
    if v == 7:
        return [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    if v == 9:
        pts = [(x, y) for x in range(3) for y in range(3)]
        idx = {p: i for i, p in enumerate(pts)}
        S = set()
        for i in range(9):
            for j in range(i + 1, 9):
                (x1, y1), (x2, y2) = pts[i], pts[j]
                x3, y3 = (-x1 - x2) % 3, (-y1 - y2) % 3
                S.add(tuple(sorted((i, j, idx[(x3, y3)]))))
        return sorted(S)
    if v == 13:
        base = [(0, 1, 4), (0, 2, 8)]
        return sorted({tuple(sorted(((x + t) % 13) for x in B)) for B in base for t in range(13)})
    raise ValueError


def pesos(m, modo, rng):
    if modo == "unif":
        return [rng.randint(1, 6) for _ in range(m)]
    if modo == "ancho":
        return [rng.randint(1, 30) for _ in range(m)]
    if modo == "geo":
        return [max(1, int(rng.choice([1, 2, 3, 5, 8, 13, 21, 34]) * rng.uniform(.8, 1.2))) for _ in range(m)]
    if modo == "pocos":
        a = [rng.randint(1, 3) for _ in range(m)]
        for x in rng.sample(range(m), 2):
            a[x] = rng.randint(5, 25)
        return a
    if modo == "casi":
        w = rng.randint(8, 15)
        return [w + rng.randint(-1, 1) for _ in range(m)]
    if modo == "uno":
        return [1] * m
    raise ValueError


def pesos_b2(m, rng, holgura=1):
    """b_1 >= ... >= b_(m-1) con b_(i+2) + b_(i+3) <= b_i + holgura; el primer centro tiene peso libre."""
    while True:
        b = [rng.randint(1, 3) for _ in range(3)]
        b.sort()
        # construir de chico a grande: b_i >= b_(i+2) + b_(i+3) - holgura
        while len(b) < m - 1:
            lo = max(b[-1], b[-2] + b[-3] - holgura)
            b.append(lo + rng.choice([0, 0, 0, 1, 2]))
        b = b[::-1]
        if all(b[i + 2] + b[i + 3] <= b[i] + holgura for i in range(m - 4)):
            return b


def correr(N, semilla):
    rng = random.Random(semilla)
    est = {}
    fallas = []
    for it in range(N):
        fam = rng.choice(["B1", "B2", "tres", "largas", "sts"])
        if fam == "sts":
            v = rng.choice([7, 9, 13])
            m = v
            largas = STS(v)
        else:
            m = rng.randint(6, 13 if fam != "largas" else 11)
            largas = {"B1": geo_b1, "B2": geo_tres, "tres": geo_tres, "largas": geo_largas}[fam](m, rng)
        geo = Geo(m, largas)
        if fam == "B2":
            p1 = rng.randrange(m)
            b = pesos_b2(m, rng)
            otros = [x for x in range(m) if x != p1]
            rng.shuffle(otros)
            a = [0] * m
            a[p1] = rng.randint(1, 20)
            for x, w in zip(otros, b):
                a[x] = w
        else:
            a = pesos(m, rng.choice(["unif", "ancho", "geo", "pocos", "casi", "uno"]), rng)
            p1 = rng.randrange(m)
        if geo.colineal(range(m)):
            continue
        orden = ordenes_r1(geo, a, p1, rng)
        P = pisos(geo, orden)
        okH, mot = cumple_H(geo, a, orden, P)
        clave = fam + ("_H" if okH else "_noH" + mot)
        est[clave] = est.get(clave, 0) + 1
        if fam in ("B1", "B2"):
            # los corolarios afirman (H) para todo orden R1
            if not okH:
                fallas.append({"tipo": "corolario sin (H)", "fam": fam, "m": m, "rectas": largas, "a": a, "orden": orden})
                continue
        if not okH:
            continue
        try:
            ords = receta(geo, a, orden, P, rng)
        except Falla as e:
            fallas.append({"tipo": str(e), "m": m, "rectas": largas, "a": a, "orden": orden})
            continue
        comps = [tuple(masa(a, B) for B in o) for o in ords]
        taus = [a[c] for c in orden]
        # control: cada piso es el conjunto de bloques reales
        for o, Bs in zip(ords, P):
            assert sorted(map(sorted, o)) == sorted(map(sorted, Bs))
        if not anidada(comps, taus):
            fallas.append({"tipo": "no anida", "m": m, "rectas": largas, "a": a, "orden": orden})
            continue
        n = sum(a)
        if n <= 90 and rng.random() < .25:
            ok = verificar_ideal(gamma(n, taus, comps), n, h_vector(geo, a))
            est["ideal_" + ok[1]] = est.get("ideal_" + ok[1], 0) + 1
            if not ok[0]:
                fallas.append({"tipo": "ideal " + ok[1], "m": m, "rectas": largas, "a": a, "orden": orden})
    return est, fallas


if __name__ == "__main__":
    N = int(sys.argv[1])
    sem = int(sys.argv[2])
    est, fallas = correr(N, sem)
    print(json.dumps(est, indent=1, sort_keys=True))
    print("fallas:", len(fallas))
    for f in fallas[:10]:
        print(f)
    json.dump({"est": est, "fallas": fallas}, open(f"teo_b_{sem}.json", "w"), indent=1)
